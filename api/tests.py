from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from .models import Task

# Límites de throttling altísimos para que los tests nunca choquen con
# el rate-limit de login/registro (10/min) al correr la suite completa.
REST_FRAMEWORK_FAST = {
    **settings.REST_FRAMEWORK,
    'DEFAULT_THROTTLE_RATES': {'anon': '10000/hour', 'auth': '10000/min'},
}


@override_settings(REST_FRAMEWORK=REST_FRAMEWORK_FAST)
class NexusApiTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.alice = User.objects.create_user(username='alice', password='pass-alice-1')
        self.bob = User.objects.create_user(username='bob', password='pass-bob-2')

    def _auth_as(self, user):
        token, _ = Token.objects.get_or_create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

    def _create_project(self, title='Proyecto'):
        return self.client.post(
            '/api/projects/', {'title': title, 'description': ''}, format='json'
        )

    # ---------- Registro y login ----------

    def test_register_creates_user_and_token(self):
        res = self.client.post('/api/register/', {
            'username': 'carol',
            'email': 'carol@example.com',
            'password': 'secret-pass-1',
        }, format='json')
        self.assertEqual(res.status_code, 201)
        self.assertIn('token', res.data)
        self.assertEqual(res.data['username'], 'carol')
        self.assertTrue(User.objects.filter(username='carol').exists())

    def test_login_valid_credentials(self):
        res = self.client.post('/api/login/', {
            'username': 'alice',
            'password': 'pass-alice-1',
        }, format='json')
        self.assertEqual(res.status_code, 200)
        self.assertIn('token', res.data)

    def test_login_invalid_credentials(self):
        res = self.client.post('/api/login/', {
            'username': 'alice',
            'password': 'clave-incorrecta',
        }, format='json')
        self.assertEqual(res.status_code, 400)
        self.assertEqual(res.data['error'], 'Credenciales inválidas')

    # ---------- Autenticación ----------

    def test_unauthenticated_request_is_rejected(self):
        res = self.client.get('/api/projects/')
        self.assertEqual(res.status_code, 401)

    # ---------- Aislamiento entre usuarios ----------

    def test_user_only_sees_own_projects(self):
        self._auth_as(self.alice)
        created = self._create_project('Proyecto de Alice')
        self.assertEqual(created.status_code, 201)
        project_id = created.data['id']

        mine = self.client.get('/api/projects/')
        self.assertEqual(len(mine.data), 1)

        self._auth_as(self.bob)
        theirs = self.client.get('/api/projects/')
        self.assertEqual(theirs.status_code, 200)
        self.assertEqual(len(theirs.data), 0)

        detail = self.client.get(f'/api/projects/{project_id}/')
        self.assertEqual(detail.status_code, 404)

    def test_cannot_create_task_in_foreign_project(self):
        self._auth_as(self.alice)
        project_id = self._create_project('Solo de Alice').data['id']

        self._auth_as(self.bob)
        res = self.client.post('/api/tasks/', {
            'title': 'Tarea intrusa', 'project': project_id,
        }, format='json')
        self.assertEqual(res.status_code, 400)

    def test_cannot_delete_foreign_project(self):
        self._auth_as(self.alice)
        project_id = self._create_project('Solo de Alice').data['id']

        self._auth_as(self.bob)
        res = self.client.delete(f'/api/projects/{project_id}/')
        self.assertEqual(res.status_code, 404)

    def test_cannot_modify_foreign_task(self):
        self._auth_as(self.alice)
        project_id = self._create_project('Solo de Alice').data['id']
        task_id = self.client.post('/api/tasks/', {
            'title': 'Tarea de Alice', 'project': project_id,
        }, format='json').data['id']

        self._auth_as(self.bob)
        res = self.client.patch(
            f'/api/tasks/{task_id}/', {'status': 'completed'}, format='json'
        )
        self.assertEqual(res.status_code, 404)

    # ---------- Filtros ----------

    def test_task_filter_by_project(self):
        self._auth_as(self.alice)
        p1 = self._create_project('Proyecto 1').data['id']
        p2 = self._create_project('Proyecto 2').data['id']
        self.client.post('/api/tasks/', {'title': 'Tarea de P1', 'project': p1}, format='json')
        self.client.post('/api/tasks/', {'title': 'Tarea de P2', 'project': p2}, format='json')

        only_p1 = self.client.get(f'/api/tasks/?project={p1}')
        self.assertEqual(len(only_p1.data), 1)
        self.assertEqual(only_p1.data[0]['title'], 'Tarea de P1')

    # ---------- Flujo completo ----------

    def test_task_creation_belongs_to_creator_project(self):
        self._auth_as(self.alice)
        project_id = self._create_project('P de Alice').data['id']
        res = self.client.post('/api/tasks/', {
            'title': 'Tarea legítima', 'project': project_id,
        }, format='json')
        self.assertEqual(res.status_code, 201)
        self.assertEqual(Task.objects.get(pk=res.data['id']).project.owner, self.alice)

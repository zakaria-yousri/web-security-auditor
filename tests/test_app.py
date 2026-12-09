import unittest
from fastapi.testclient import TestClient
from app import app
class TestApp(unittest.TestCase):
    def test_workflow(self):
        with TestClient(app) as c:
            sample=c.get('/api/sample').json()
            r=c.post('/api/analyze',json={'records':sample})
            self.assertEqual(r.status_code,200)
            result=r.json(); self.assertTrue(result['rows'])
            self.assertEqual(c.get('/api/runs/'+str(result['id'])).json(),result)
            self.assertEqual(c.get('/api/export/'+str(result['id'])).status_code,200)
            self.assertEqual(c.post('/api/analyze',json={}).status_code,400)

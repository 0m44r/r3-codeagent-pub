import subprocess, sys, time, unittest, urllib.request

class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = subprocess.Popen([sys.executable, "server.py"]); time.sleep(1)
    @classmethod
    def tearDownClass(cls):
        cls.p.terminate(); cls.p.wait()
    def test_health(self):
        self.assertEqual(urllib.request.urlopen("http://localhost:3000/health").read(), b"ok")

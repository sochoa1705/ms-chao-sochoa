import unittest
from http.client import HTTPConnection
from http.server import HTTPServer
from threading import Thread

from main import ChaoHandler


class ChaoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), ChaoHandler)
        thread = Thread(target=cls.server.serve_forever)
        thread.start()
        cls.addClassCleanup(cls.server.server_close)
        cls.addClassCleanup(thread.join)
        cls.addClassCleanup(cls.server.shutdown)

    def get(self, path):
        connection = HTTPConnection(*self.server.server_address, timeout=3)
        self.addCleanup(connection.close)
        connection.request("GET", path)
        response = connection.getresponse()
        return response.status, response.read()

    def test_chao(self):
        self.assertEqual(self.get("/chao"), (200, b"chao"))

    def test_live(self):
        self.assertEqual(self.get("/live"), (200, b"ok"))

    def test_unknown_path(self):
        status, _ = self.get("/unknown")
        self.assertEqual(status, 404)

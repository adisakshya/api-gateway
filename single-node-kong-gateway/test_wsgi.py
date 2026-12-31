import subprocess
import sys
import unittest
from pathlib import Path


class WSGITest(unittest.TestCase):
    def test_both_services_export_their_flask_app(self):
        for service in ("app-service-a", "app-service-b"):
            with self.subTest(service=service):
                # Each service has its own modules called app and wsgi.
                subprocess.run(
                    [
                        sys.executable,
                        "-c",
                        (
                            "from app import app\n"
                            "from wsgi import application\n"
                            "assert application is app\n"
                            "assert application.test_client().get('/').status_code == 200"
                        ),
                    ],
                    cwd=Path(__file__).parent / service,
                    check=True,
                )

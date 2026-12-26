import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]


class BackendSmokeTests(unittest.TestCase):
    """Runs the C++ engine in a temporary folder so the demo data is never changed."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work_dir = Path(tmp.name)
        shutil.copytree(PROJECT_DIR / "output", self.work_dir / "output")
        self.binary_path = self.work_dir / "backend"
        subprocess.run(
            ["g++", "-std=c++17", "-O2", "-o", str(self.binary_path), str(PROJECT_DIR / "main.cpp")],
            check=True,
            capture_output=True,
            text=True,
        )

    def run_backend(self, *args):
        return subprocess.run(
            [str(self.binary_path), *args],
            cwd=self.work_dir,
            check=False,
            capture_output=True,
            text=True,
        )

    def test_signup_then_login(self):
        result = self.run_backend(
            "signup", "testuser", "pass123", "pass123", "03001234567",
            "Test User", "test@example.com", "Mother", "City",
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr or result.stdout)
        self.assertIn('"success":true', result.stdout.lower())

        login = self.run_backend("login", "testuser", "pass123", "user")
        self.assertIn('"success":true', login.stdout.lower())

    def test_cities_load_with_windows_line_endings(self):
        cities = self.work_dir / "output" / "cities.txt"
        cities.write_bytes(b"1|Lahore|1\r\n2|Karachi|1\r\n")
        result = self.run_backend("get-cities")
        self.assertIn("Lahore", result.stdout)
        self.assertIn("Karachi", result.stdout)

    def test_wrong_password_is_rejected(self):
        result = self.run_backend("login", "demo", "wrong-password1", "user")
        self.assertIn('"success":false', result.stdout.lower())


if __name__ == "__main__":
    unittest.main()

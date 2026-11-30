import unittest
from os import environ
import sys_vars

class TestValidEnvPath(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        # Set an alternative path for sys vars for testing
        environ["SYS_VARS_PATH"] = "./tests/secrets"

        # Put a value in the environment
        environ["DEPLOY_ENV"] = "development"

        cls.sys_vars = sys_vars.SysVars()

    def setUp(self) -> None:
        self.sys_vars.clear()

    @classmethod
    def tearDownClass(cls) -> None:
        del environ["SYS_VARS_PATH"]
        del environ["DEPLOY_ENV"]

    def test_valid_env_path(self) -> None:
        """Will provide the expected value because `SYS_VARS_PATH` exists."""
        self.assertEqual(self.sys_vars.get("DEPLOY_ENV"), "development")



class TestInvalidEnvPath(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        # Set an alternative path for sys vars for testing
        environ["SYS_VARS_PATH"] = "./tests/not-a-secret-path"

        cls.sys_vars = sys_vars.SysVars()

    def setUp(self) -> None:
        self.sys_vars.clear()

    @classmethod
    def tearDownClass(cls) -> None:
        del environ["SYS_VARS_PATH"]

    def test_invalid_env_path(self) -> None:
        """Will provide the default value because `SYS_VARS_PATH` does not exist."""
        self.assertEqual(self.sys_vars.get("DEPLOY_ENV", default=""), "")

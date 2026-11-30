import unittest
from os import environ


class TestCompat(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        # Set an alternative path for sys vars for testing
        environ["SYS_VARS_PATH"] = "./tests/secrets"

        # Because the library sets the sys vars path at import time,
        # we need to import it here and make it a global variable
        global sys_vars
        import sys_vars

    def test_raised_deprecation_warning(self) -> None:
        """Will raise a `DeprecationWarning`."""
        with self.assertWarns(DeprecationWarning):
            val = sys_vars.get("NON_EXISTENT_SYSTEM_VARIABLE", default="this-is-the-default")
            self.assertEqual(val, "this-is-the-default")

import os
import unittest
from unittest.mock import patch

from laboratorio.ambiente import ambiente


class TestAmbiente(unittest.TestCase):
    def test_ci(self):
        with patch.dict("os.environ", {"CI": "true"}):
            self.assertEqual(ambiente(), "ci")

    def test_local(self):
        with patch.dict("os.environ"):
            os.environ.pop("CI", None)
            self.assertEqual(ambiente(), "local")

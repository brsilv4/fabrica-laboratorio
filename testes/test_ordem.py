import unittest

from laboratorio.ordem import inverter_palavras


class TestInverterPalavras(unittest.TestCase):
    def test_inverte_a_ordem(self):
        self.assertEqual(inverter_palavras("um dois três"), "três dois um")

    def test_espacos_repetidos_viram_um(self):
        self.assertEqual(inverter_palavras("um   dois  três"), "três dois um")

    def test_texto_vazio(self):
        self.assertEqual(inverter_palavras(""), "")


if __name__ == "__main__":
    unittest.main()

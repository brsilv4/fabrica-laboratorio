import unittest

from laboratorio.linhas import contar_linhas


class ContarLinhasTest(unittest.TestCase):
    def test_duas_linhas(self):
        self.assertEqual(contar_linhas("a\nb"), 2)

    def test_ignora_linhas_vazias_ou_so_com_espacos(self):
        self.assertEqual(contar_linhas("a\n\n   \n\t\nb\n"), 2)

    def test_texto_vazio(self):
        self.assertEqual(contar_linhas(""), 0)


if __name__ == "__main__":
    unittest.main()

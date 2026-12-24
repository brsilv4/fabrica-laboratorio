import unittest

from laboratorio.vogais import contar_vogais


class TestContarVogais(unittest.TestCase):
    def test_minusculas_e_maiusculas(self):
        self.assertEqual(contar_vogais("aeiou"), 5)
        self.assertEqual(contar_vogais("AEIOU"), 5)

    def test_com_acento(self):
        self.assertEqual(contar_vogais("áàâãéêíóôõúü"), 12)
        self.assertEqual(contar_vogais("ÁÀÂÃÉÊÍÓÔÕÚÜ"), 12)

    def test_outros_caracteres_nao_contam(self):
        self.assertEqual(contar_vogais("bcdçñy 123 !?"), 0)

    def test_exemplo(self):
        self.assertEqual(contar_vogais("Olá, Mundo"), 4)

    def test_texto_vazio(self):
        self.assertEqual(contar_vogais(""), 0)


if __name__ == "__main__":
    unittest.main()

import unittest

from laboratorio.texto import contar_palavras, slug


class TestSlug(unittest.TestCase):
    def test_remove_acentos_e_pontuacao(self):
        self.assertEqual(slug("Olá, Mundo!"), "ola-mundo")

    def test_junta_separadores_repetidos(self):
        self.assertEqual(slug("  a -- b  "), "a-b")

    def test_texto_sem_letras_vira_vazio(self):
        self.assertEqual(slug("!!!"), "")


class TestContarPalavras(unittest.TestCase):
    def test_conta_palavras(self):
        self.assertEqual(contar_palavras("a b"), 2)

    def test_texto_vazio(self):
        self.assertEqual(contar_palavras(""), 0)

    def test_texto_so_com_espacos(self):
        self.assertEqual(contar_palavras("   "), 0)


if __name__ == "__main__":
    unittest.main()

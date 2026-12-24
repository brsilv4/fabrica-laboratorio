import unittest

from laboratorio.texto import slug


class TestSlug(unittest.TestCase):
    def test_remove_acentos_e_pontuacao(self):
        self.assertEqual(slug("Olá, Mundo!"), "ola-mundo")

    def test_junta_separadores_repetidos(self):
        self.assertEqual(slug("  a -- b  "), "a-b")

    def test_texto_sem_letras_vira_vazio(self):
        self.assertEqual(slug("!!!"), "")


if __name__ == "__main__":
    unittest.main()

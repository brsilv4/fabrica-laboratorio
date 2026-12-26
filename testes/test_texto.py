import unittest

from laboratorio.texto import contar_palavras, maior_palavra, slug, truncar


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


class TestMaiorPalavra(unittest.TestCase):
    def test_palavra_mais_longa(self):
        self.assertEqual(maior_palavra("um dois três quatro"), "quatro")

    def test_empate_devolve_a_primeira(self):
        self.assertEqual(maior_palavra("casa bola"), "casa")

    def test_mantem_maiusculas_e_acentos(self):
        self.assertEqual(maior_palavra("o Pão é"), "Pão")

    def test_texto_vazio(self):
        self.assertEqual(maior_palavra(""), "")

    def test_texto_so_com_espacos(self):
        self.assertEqual(maior_palavra("   "), "")


class TestTruncar(unittest.TestCase):
    def test_texto_dentro_do_limite_volta_igual(self):
        self.assertEqual(truncar("abc", 4), "abc")
        self.assertEqual(truncar("abcd", 4), "abcd")
        self.assertEqual(truncar("", 1), "")

    def test_texto_maior_fica_com_exatamente_limite_caracteres(self):
        for limite in range(1, 6):
            with self.subTest(limite=limite):
                resultado = truncar("abcdef", limite)
                self.assertEqual(len(resultado), limite)
                self.assertTrue(resultado.endswith("…"))

    def test_exemplo_do_aceite(self):
        self.assertEqual(truncar("abcdef", 4), "abc…")

    def test_limite_menor_que_um(self):
        for limite in (0, -1):
            with self.subTest(limite=limite), self.assertRaises(ValueError):
                truncar("abc", limite)


if __name__ == "__main__":
    unittest.main()

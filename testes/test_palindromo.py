import unittest

from laboratorio.palindromo import eh_palindromo


class TestEhPalindromo(unittest.TestCase):
    def test_ignora_maiusculas_acentos_espacos_e_pontuacao(self):
        self.assertTrue(eh_palindromo("Á, b a!"))

    def test_numeros_contam(self):
        self.assertTrue(eh_palindromo("12-21"))
        self.assertFalse(eh_palindromo("a1a2"))

    def test_frase_palindroma(self):
        self.assertTrue(eh_palindromo("Socorram-me, subi no ônibus em Marrocos"))

    def test_nao_palindromo(self):
        self.assertFalse(eh_palindromo("fábrica"))

    def test_sem_letras_nem_numeros(self):
        for texto in ("", "   ", "?!, -"):
            with self.subTest(texto=texto):
                self.assertFalse(eh_palindromo(texto))


if __name__ == "__main__":
    unittest.main()

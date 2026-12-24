import unittest

from laboratorio.tempo import formatar_duracao


class TestFormatarDuracao(unittest.TestCase):
    def test_minutos_e_segundos(self):
        self.assertEqual(formatar_duracao(90), "1min30s")

    def test_so_segundos(self):
        self.assertEqual(formatar_duracao(45), "45s")

    def test_hora_exata(self):
        self.assertEqual(formatar_duracao(3600), "1h")

    def test_horas_minutos_e_segundos(self):
        self.assertEqual(formatar_duracao(3661), "1h1min1s")

    def test_omite_parte_zero_no_meio(self):
        self.assertEqual(formatar_duracao(3601), "1h1s")

    def test_zero(self):
        self.assertEqual(formatar_duracao(0), "0s")

    def test_negativo_levanta_erro(self):
        with self.assertRaises(ValueError):
            formatar_duracao(-1)


if __name__ == "__main__":
    unittest.main()

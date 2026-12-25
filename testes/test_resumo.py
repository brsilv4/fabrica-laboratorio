import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from laboratorio import resumo


class TestGravarResumo(unittest.TestCase):
    def test_caminho_padrao(self):
        self.assertEqual(resumo.CAMINHO_RESUMO, "/tmp/fabrica-resumo.txt")

    def test_grava_substituindo_e_devolve_o_caminho(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = str(Path(pasta) / "resumo.txt")
            Path(caminho).write_text("conteúdo anterior bem mais longo\n", "utf-8")
            with patch.object(resumo, "CAMINHO_RESUMO", caminho):
                devolvido = resumo.gravar_resumo("um  dois\ntrês")
            self.assertEqual(devolvido, caminho)
            self.assertEqual(Path(caminho).read_text("utf-8"), "palavras: 3\n")


if __name__ == "__main__":
    unittest.main()

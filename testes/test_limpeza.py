import tempfile
import unittest
from pathlib import Path

from laboratorio.limpeza import apagar_vazios


class ApagarVaziosTest(unittest.TestCase):
    def setUp(self):
        temporaria = tempfile.TemporaryDirectory()
        self.addCleanup(temporaria.cleanup)
        self.raiz = Path(temporaria.name)
        self.pasta = self.raiz / "pasta"
        self.pasta.mkdir()

    def test_apaga_so_arquivos_vazios(self):
        (self.pasta / "vazio").touch()
        (self.pasta / "cheio").write_text("x")

        self.assertEqual(apagar_vazios(self.pasta), ["vazio"])
        self.assertFalse((self.pasta / "vazio").exists())
        self.assertEqual((self.pasta / "cheio").read_text(), "x")

    def test_nao_entra_em_subpastas(self):
        subpasta = self.pasta / "sub"
        subpasta.mkdir()
        (subpasta / "vazio").touch()
        (self.pasta / "subvazia").mkdir()

        self.assertEqual(apagar_vazios(self.pasta), [])
        self.assertTrue((subpasta / "vazio").exists())
        self.assertTrue((self.pasta / "subvazia").is_dir())

    def test_nao_apaga_nem_segue_links_simbolicos(self):
        alvo = self.raiz / "alvo"
        alvo.touch()
        fora = self.raiz / "fora"
        fora.mkdir()
        (fora / "vazio").touch()
        (self.pasta / "link_arquivo").symlink_to(alvo)
        (self.pasta / "link_pasta").symlink_to(fora)
        (self.pasta / "link_quebrado").symlink_to(self.raiz / "nada")

        self.assertEqual(apagar_vazios(self.pasta), [])
        for nome in ("link_arquivo", "link_pasta", "link_quebrado"):
            self.assertTrue((self.pasta / nome).is_symlink(), nome)
        self.assertTrue(alvo.exists())
        self.assertTrue((fora / "vazio").exists())

    def test_devolve_nomes_em_ordem_alfabetica(self):
        for nome in ("c", "a", "b"):
            (self.pasta / nome).touch()

        self.assertEqual(apagar_vazios(self.pasta), ["a", "b", "c"])

    def test_pasta_inexistente(self):
        with self.assertRaises(FileNotFoundError):
            apagar_vazios(self.raiz / "nao_existe")


if __name__ == "__main__":
    unittest.main()

import csv
from decimal import Decimal
import importlib.util
import tempfile
import unittest
from pathlib import Path

RAIZ_REPO = Path(__file__).resolve().parent.parent
CAMINHO_SCRIPT = RAIZ_REPO / "scripts" / "verificar-links.py"

spec = importlib.util.spec_from_file_location("verificar_links", CAMINHO_SCRIPT)
assert spec is not None and spec.loader is not None
verificar_links = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verificar_links)


class VerificarCursoTests(unittest.TestCase):
    def _criar_site_minimo(self, tmp: Path) -> None:
        (tmp / "_config.yml").write_text(
            "title: Teste\nexclude:\n  - README.md\n  - scripts\n",
            encoding="utf-8",
        )
        (tmp / "README.md").write_text("# Montra\n\nVer [Início](index.md).\n", encoding="utf-8")
        (tmp / "index.md").write_text(
            '---\ntitle: "Início"\nnav_order: 1\n---\n\n# Início\n\n## Secção A\n\nIr para [secção](#secção-a).\n',
            encoding="utf-8",
        )

    def test_site_minimo_valido_passa(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            self._criar_site_minimo(tmp)
            total, erros = verificar_links.verificar_repositorio(tmp)
            self.assertEqual(erros, [])
            self.assertGreaterEqual(total, 2)

    def test_deteta_link_para_ficheiro_excluido_do_jekyll(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            self._criar_site_minimo(tmp)
            (tmp / "pagina.md").write_text(
                '---\ntitle: "Página"\nnav_order: 2\n---\n\n# Página\n\nVer [README](README.md).\n',
                encoding="utf-8",
            )
            _, erros = verificar_links.verificar_repositorio(tmp)
            self.assertTrue(
                any("excluído do site Jekyll: README.md" in e for e in erros),
                f"Esperava erro de ficheiro excluído, obtive: {erros}",
            )

    def test_deteta_tabela_markdown_partida_sem_cabecalho(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            self._criar_site_minimo(tmp)
            (tmp / "tabela.md").write_text(
                '---\ntitle: "Tabela"\nnav_order: 2\n---\n\n# Tabela\n\n'
                "| Col A | Col B |\n|---|---|\n| 1 | 2 |\n\n| Linha órfã | Sem cabeçalho |\n",
                encoding="utf-8",
            )
            _, erros = verificar_links.verificar_repositorio(tmp)
            self.assertTrue(
                any("tabela Markdown sem linha separadora" in e for e in erros),
                f"Esperava erro de tabela partida, obtive: {erros}",
            )

    def test_deteta_ancora_local_inexistente(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            self._criar_site_minimo(tmp)
            (tmp / "ancora.md").write_text(
                '---\ntitle: "Âncora"\nnav_order: 2\n---\n\n# Âncora\n\n[Partida](#nao-existe)\n',
                encoding="utf-8",
            )
            _, erros = verificar_links.verificar_repositorio(tmp)
            self.assertTrue(
                any("âncora local inexistente" in e for e in erros),
                f"Esperava erro de âncora local, obtive: {erros}",
            )

    def test_deteta_front_matter_em_falta_ou_parent_invalido(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            self._criar_site_minimo(tmp)
            (tmp / "sem-fm.md").write_text("# Sem front-matter\n", encoding="utf-8")
            (tmp / "orfao.md").write_text(
                '---\ntitle: "Órfão"\nparent: "Secção Inexistente"\nnav_order: 1\n---\n\n# Órfão\n',
                encoding="utf-8",
            )
            _, erros = verificar_links.verificar_repositorio(tmp)
            self.assertTrue(any("sem front-matter YAML" in e for e in erros))
            self.assertTrue(any("Secção Inexistente" in e for e in erros))

    def test_repositorio_real_inteiro_valido(self) -> None:
        _, erros = verificar_links.verificar_repositorio(RAIZ_REPO)
        self.assertEqual(erros, [], f"Erros no repositório real: {erros}")

    def test_ficheiros_de_treino_csv_e_html_consistentes(self) -> None:
        csv_path = RAIZ_REPO / "exemplos" / "dados" / "extrato-treino.csv"
        self.assertTrue(csv_path.exists())
        saidas = Decimal("0")
        entradas = Decimal("0")
        linhas = 0
        with csv_path.open(encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter=";"):
                linhas += 1
                val = Decimal(row["Valor"].replace(",", "."))
                if val < 0:
                    saidas += -val
                else:
                    entradas += val
        self.assertEqual(linhas, 24)
        self.assertEqual(saidas, Decimal("560.10"))
        self.assertEqual(entradas, Decimal("1450.00"))

        html_path = RAIZ_REPO / "exemplos" / "dados" / "despesas-exemplo.html"
        self.assertTrue(html_path.exists())
        html = html_path.read_text(encoding="utf-8")
        self.assertIn('lang="pt-PT"', html)
        self.assertIn("<dialog", html)
        self.assertIn("localStorage", html)
        self.assertIn("\\uFEFF", html)
        self.assertNotIn("onclick=", html)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Verifica integridade dos ficheiros Markdown e do site Jekyll do curso.

Validações feitas:
1. Links internos relativos apontam para ficheiros existentes.
2. Âncoras em links internos (ficheiro.md#ancora) e âncoras puras (#ancora)
   existem no ficheiro alvo (<a id="..."> ou título Markdown).
3. Páginas publicadas no site Jekyll (não listadas em `exclude` de `_config.yml`)
   não apontam para ficheiros excluídos do site (evita 404 no GitHub Pages)
   e têm front-matter YAML válido (`title`, `nav_order` e `parent` existente).
4. Tabelas Markdown fora de blocos de código têm linha separadora de cabeçalho.

Uso: python3 scripts/verificar-links.py
Sai com código 1 se encontrar qualquer erro.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

RAIZ = Path(__file__).resolve().parent.parent
PADRAO_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
PADRAO_SEPARADOR_TABELA = re.compile(r"^\s*\|[\s:\-|]+\|\s*$")
PASTAS_IGNORADAS = {".git", "_site", "vendor", ".bundle", ".jekyll-cache", ".sass-cache"}


def extrair_linhas_fora_de_codigo(texto: str) -> list[tuple[int, str]]:
    """Devolve (numero_linha_1_based, linha) ignorando blocos cercados por ``` ou ~~~."""
    resultado: list[tuple[int, str]] = []
    cerca_ativa: str | None = None
    for idx, linha in enumerate(texto.splitlines(), start=1):
        limpa = linha.lstrip()
        m = re.match(r"^(`{3,}|~{3,})", limpa)
        if m:
            marcador = m.group(1)[0]
            if cerca_ativa is None:
                cerca_ativa = marcador
                continue
            if cerca_ativa == marcador and re.match(rf"^{re.escape(marcador)}{{3,}}\s*$", limpa):
                cerca_ativa = None
                continue
        if cerca_ativa is None:
            resultado.append((idx, linha))
    return resultado


def ler_exclusoes_config(raiz: Path) -> set[str]:
    """Lê a lista `exclude:` de `_config.yml` (fonte única de verdade)."""
    config = raiz / "_config.yml"
    if not config.exists():
        return set()
    exclusoes: set[str] = set()
    em_exclude = False
    for linha in config.read_text(encoding="utf-8").splitlines():
        if re.match(r"^exclude:\s*$", linha):
            em_exclude = True
            continue
        if em_exclude:
            m = re.match(r"^\s*-\s+(.+?)\s*$", linha)
            if m:
                valor = m.group(1).strip("\"'").rstrip("/")
                exclusoes.add(valor)
            elif linha.strip() and not linha.lstrip().startswith("#"):
                em_exclude = False
    return exclusoes


def esta_excluido_do_site(caminho_rel: Path, exclusoes: set[str]) -> bool:
    rel_posix = caminho_rel.as_posix()
    if rel_posix in exclusoes:
        return True
    partes = caminho_rel.parts
    return bool(partes and partes[0] in exclusoes)


def extrair_front_matter(texto: str) -> dict[str, str] | None:
    linhas = texto.splitlines()
    if not linhas or linhas[0].strip() != "---":
        return None
    dados: dict[str, str] = {}
    for idx in range(1, len(linhas)):
        if linhas[idx].strip() == "---":
            return dados
        m = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", linhas[idx])
        if m:
            dados[m.group(1)] = m.group(2).strip().strip("\"'")
    return None


def extrair_ancoras_validas(texto: str) -> set[str]:
    ids = set(re.findall(r'<a id="([^"]+)"', texto))
    for _, linha in extrair_linhas_fora_de_codigo(texto):
        m = re.match(r"^#{1,6}\s+(.+)$", linha)
        if m:
            titulo = m.group(1).strip()
            slug = re.sub(r"[^\w\s-]", "", titulo.lower(), flags=re.UNICODE)
            ids.add(re.sub(r"[\s_]+", "-", slug.strip()))
    return ids


def verificar_tabelas(caminho_rel: Path, texto: str) -> list[str]:
    erros: list[str] = []
    linhas = extrair_linhas_fora_de_codigo(texto)
    for i, (num_linha, linha) in enumerate(linhas):
        atual_tabela = linha.strip().startswith("|")
        anterior_tabela = (
            i > 0
            and linhas[i - 1][0] == num_linha - 1
            and linhas[i - 1][1].strip().startswith("|")
        )
        if atual_tabela and not anterior_tabela:
            tem_separador = (
                i + 1 < len(linhas)
                and linhas[i + 1][0] == num_linha + 1
                and bool(PADRAO_SEPARADOR_TABELA.match(linhas[i + 1][1]))
                and "-" in linhas[i + 1][1]
            )
            if not tem_separador:
                erros.append(
                    f"{caminho_rel}:{num_linha} -> tabela Markdown sem linha separadora de cabeçalho"
                )
    return erros


def verificar_repositorio(raiz: Path) -> tuple[int, list[str]]:
    raiz = raiz.resolve()
    exclusoes = ler_exclusoes_config(raiz)
    tem_site_jekyll = (raiz / "_config.yml").exists()
    erros: list[str] = []
    total_links = 0

    ficheiros_md = [
        md
        for md in sorted(raiz.rglob("*.md"))
        if not any(parte in PASTAS_IGNORADAS for parte in md.relative_to(raiz).parts)
    ]

    pais_validos: set[str] = set()
    front_matters: dict[Path, dict[str, str] | None] = {}
    cache_ancoras: dict[Path, set[str]] = {}

    for md in ficheiros_md:
        texto = md.read_text(encoding="utf-8")
        fm = extrair_front_matter(texto)
        front_matters[md] = fm
        cache_ancoras[md] = extrair_ancoras_validas(texto)
        if fm and fm.get("has_children", "").lower() == "true" and fm.get("title"):
            pais_validos.add(fm["title"])

    for md in ficheiros_md:
        rel_md = md.relative_to(raiz)
        texto = md.read_text(encoding="utf-8")
        pagina_site = tem_site_jekyll and not esta_excluido_do_site(rel_md, exclusoes)

        if pagina_site:
            fm = front_matters[md]
            if fm is None:
                erros.append(f"{rel_md} -> página do site sem front-matter YAML")
            else:
                if not fm.get("title"):
                    erros.append(f"{rel_md} -> front-matter sem 'title'")
                if not fm.get("nav_order"):
                    erros.append(f"{rel_md} -> front-matter sem 'nav_order'")
                parent = fm.get("parent")
                if parent and parent not in pais_validos:
                    erros.append(
                        f"{rel_md} -> parent '{parent}' não corresponde a nenhuma secção com has_children: true"
                    )

        erros.extend(verificar_tabelas(rel_md, texto))

        texto_sem_codigo = "\n".join(linha for _, linha in extrair_linhas_fora_de_codigo(texto))
        for alvo in PADRAO_LINK.findall(texto_sem_codigo):
            alvo = alvo.strip().strip("<>")
            if alvo.startswith(("http://", "https://", "mailto:")):
                continue
            if alvo.startswith("#"):
                total_links += 1
                ancora_pura = unquote(alvo[1:])
                if ancora_pura and ancora_pura not in cache_ancoras[md]:
                    erros.append(f"{rel_md} -> {alvo} (âncora local inexistente)")
                continue

            caminho, _, ancora = alvo.partition("#")
            caminho = unquote(caminho)
            if not caminho:
                continue
            total_links += 1
            destino = (md.parent / caminho).resolve()
            if not destino.exists():
                erros.append(f"{rel_md} -> {alvo}")
                continue

            try:
                rel_destino = destino.relative_to(raiz)
            except ValueError:
                erros.append(f"{rel_md} -> {alvo} (aponta para fora do repositório)")
                continue

            if pagina_site and esta_excluido_do_site(rel_destino, exclusoes):
                erros.append(
                    f"{rel_md} -> {alvo} (página publicada aponta para ficheiro excluído do site Jekyll: {rel_destino.as_posix()})"
                )

            if ancora and destino.suffix == ".md":
                ids = cache_ancoras.get(destino)
                if ids is None:
                    ids = extrair_ancoras_validas(destino.read_text(encoding="utf-8"))
                    cache_ancoras[destino] = ids
                if unquote(ancora) not in ids:
                    erros.append(f"{rel_md} -> {alvo} (âncora inexistente)")

    return total_links, erros


def main() -> int:
    total, erros = verificar_repositorio(RAIZ)
    print(f"Links internos verificados: {total}")
    if erros:
        print(f"Erros encontrados ({len(erros)}):")
        for erro in erros:
            print(f"  {erro}")
        return 1
    print("Todos os links internos, âncoras, tabelas e front-matter estão válidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Verifica links internos (ficheiros) em todos os .md do repositório.

Os links .md relativos são convertidos para páginas do site pelo
jekyll-relative-links; aqui confirma-se que o ficheiro alvo existe.

Uso: python3 scripts/verificar-links.py
Sai com código 1 se algum link interno apontar para um ficheiro inexistente.
Links externos (http/https/mailto) e âncoras puras (#...) são ignorados:
a validade dos externos confirma-se manualmente na página oficial,
com data de verificação registada (ver CONTRIBUTING.md).
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

RAIZ = Path(__file__).resolve().parent.parent
PADRAO = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def main() -> int:
    erros = []
    total = 0
    for md in sorted(RAIZ.rglob("*.md")):
        if "_site" in md.parts or "vendor" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8")
        for alvo in PADRAO.findall(texto):
            alvo = alvo.strip().strip("<>")
            if alvo.startswith(("http://", "https://", "mailto:", "#")):
                continue
            caminho = unquote(alvo.split("#", 1)[0])
            if not caminho:
                continue
            total += 1
            destino = (md.parent / caminho).resolve()
            if not destino.exists():
                erros.append(f"{md.relative_to(RAIZ)} -> {alvo}")
    print(f"Links internos verificados: {total}")
    if erros:
        print("Links partidos:")
        for erro in erros:
            print(f"  {erro}")
        return 1
    print("Todos os links internos apontam para ficheiros existentes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

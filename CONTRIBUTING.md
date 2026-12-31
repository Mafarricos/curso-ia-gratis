# Contribuir

Obrigado por quereres melhorar este curso. As contribuições mais valiosas são as que tornam um iniciante mais capaz de fazer — e de verificar — coisas reais.

## Princípios

- **Fontes oficiais ou open-source com licença clara.** Indica custo real (grátis/trial/pago) e data de verificação de cada link externo novo ou alterado.
- **Nada de conteúdo copiado** de cursos pagos, prompts «secretos», promessas de rendimento ou links de afiliado.
- **Bases transferíveis antes de cliques numa ferramenta.** Ferramentas mudam em meses; especificar, dar contexto, verificar e definir limites fica.
- **Exemplos genéricos e da realidade de quem aprende** (casa, trabalho, estudo, pequeno negócio), sem depender de projetos ou casos pessoais específicos.
- **Português de Portugal**, direto e sem jargão desnecessário. Termos técnicos novos entram também no [glossário](referencia/glossario.md).

## Estrutura de um módulo novo

Cada módulo precisa de: objetivo, tempo estimado, ideia central, exemplo guiado com material realista, passos «agora tu», entrega verificável, secção «se correr mal», checklist de verificação, teste passa/não passa e aprofundamento gratuito. Segue o formato dos módulos existentes em `modulos/`.

Exercícios soltos vão para o [banco de exercícios](exercicios/banco-de-exercicios.md), projetos para o [menu de projetos](projetos/menu-de-projetos.md) e modelos copiáveis para `templates/`.

## Antes de submeteres

1. Corre a verificação de links internos: `python3 scripts/verificar-links.py`
2. Confirma que cada link externo novo abre e diz o que afirmas, na página oficial.
3. Lê o teu texto como um iniciante: consegues executar sem conhecimento que o curso ainda não deu?
4. Se alterares factos, preços ou funcionalidades de ferramentas, indica a fonte primária e a data.

Correções de factos com link para a fonte primária são as contribuições mais valiosas de todas.

## Manter o site do curso (Jekyll)

O site é gerado com Jekyll e o tema just-the-docs em versão fixada em `_config.yml` (`remote_theme`), a partir da raiz do repositório. A página inicial é `index.md`; `README.md` continua a ser a montra no GitHub. Scripts, templates de issues e ficheiros de manutenção estão excluídos da publicação em `_config.yml`.

- **Conteúdo novo:** cria o ficheiro Markdown na pasta certa com cabeçalho de navegação (`title`, `parent`, `nav_order`) igual ao dos vizinhos. Secção nova precisa também de um `index.md` na pasta com `has_children: true`.
- **Links internos:** liga sempre para o ficheiro `.md` relativo; o `jekyll-relative-links` converte para a página do site, e o link continua a funcionar no GitHub.
- **Antes de submeteres:** `python3 scripts/verificar-links.py`, `python3 -m unittest discover -s tests -v` e, se tiveres Ruby, `bundle install && bundle exec jekyll build --strict_front_matter`. Cada PR corre o workflow «Build de teste Jekyll» (sem publicar); na `main`, o workflow «Publicar site no GitHub Pages» (`.github/workflows/pages.yml`) compila com Jekyll 4 e publica via GitHub Actions (em *Settings → Pages → Build and deployment → Source: GitHub Actions*).
- **Casos reais:** a página `casos-reais.md` só entra com vídeo público, autoria e limites exatos (projeto próprio, de terceiros com atribuição, ou alerta — nunca disfarçado de caso de construção). Cada caso tem âncora estável `<a id="..."></a>` antes do título; as caixas «Ver na prática» no fim dos módulos/trilhos ligam para `casos-reais.md#ancora` sem duplicar o texto do caso. Sem detalhe minucioso de projetos do autor para além do que o vídeo público mostra.
- **Atualizar o tema:** muda a versão fixada no `remote_theme` deliberadamente, num PR próprio, e confirma a build verde antes de fundir.

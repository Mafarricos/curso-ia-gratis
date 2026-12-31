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

## Manter a página do curso (GitHub Pages)

A página pública vive em `docs/index.html` e é publicada automaticamente a partir da branch `main`, pasta `docs/`, sempre que algo é fundido — não há passo de publicação manual nem build para correr.

- **Conteúdo** (módulos, trilhos, referência, exemplos, templates): edita o ficheiro Markdown correspondente e funde na `main`. A página liga para esses ficheiros, por isso o conteúdo novo fica visível sem tocar no HTML.
- **Estrutura nova** (módulo, trilho ou secção novos): acrescenta também o cartão/link em `docs/index.html` e a entrada no `README.md`, na mesma alteração.
- **Antes de fundir:** `python3 scripts/verificar-links.py` — verifica os links internos dos Markdown e os links da página para ficheiros do repositório. Se renomeares ou apagares um ficheiro ligado na página, o script acusa.

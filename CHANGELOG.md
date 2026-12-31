# Registo de alterações

## 2026-12-31 — Auditoria técnica, novos exemplos resolvidos e guias PT/UE

- Correção das dependências Jekyll do tema `just-the-docs` (`jekyll-seo-tag`, `jekyll-include-cache` e `bigdecimal`), adição de `.gitignore`, correção de tabela Markdown partida em `referencia/falhas-e-correcoes.md` e de link para ficheiro excluído do site em `referencia/diagnostico-e-planos.md`.
- Validador `scripts/verificar-links.py` alargado (âncoras locais, tabelas partidas, front-matter YAML e links para ficheiros excluídos do Jekyll) com suite de testes automáticos em `tests/`.
- Link oficial em português de Portugal para *Elements of AI* (`elementsofai.pt`) e harmonização do plano de manutenção mensal no módulo 09.
- Novo template de manual pessoal (módulo 01) e quatro novos exemplos resolvidos: manual pessoal (01), app sem código testada e corrigida (05), análise de dados anonimizada e conferida (06) e uma peça em três formatos (07).
- Ficheiros práticos de treino prontos a abrir ou descarregar em `exemplos/dados/`: app HTML funcional de despesas offline (`despesas-exemplo.html`) e extrato CSV fictício com separador `;` (`extrato-treino.csv`).
- Workflow oficial `.github/workflows/pages.yml` (`actions/deploy-pages`) para publicar o site com Jekyll 4 automaticamente a partir da `main`.
- Dois novos guias de referência: usar voz, fotografia e transcrição no dia a dia; e higiene prática de privacidade, RGPD e regras europeias de IA (AI Act) em Portugal.
- Enriquecimentos práticos nos módulos 00, 01, 02 (entrevista inversa), 05, 06 (fórmulas PT-PT na folha de cálculo), 07, 08 e no glossário.

## 2026-12-31 — Tempos, casos reais e Jekyll

- Enquadramento de tempo revisto e aceite: 30–40 horas de prática em 7–8 semanas no plano principal, somando módulos, diagnóstico, projeto e uso real; ritmos alternativos recalculados para fecharem com o total.
- Página «Casos reais: IA na prática» com vídeos públicos do autor, autoria e limites exatos, e caixas «Ver na prática» nos módulos e trilhos relevantes.
- Conversão para Jekyll com tema just-the-docs em versão fixada e navegação por secções.

## 2026-12-31 — Página, exemplos e feedback

- Página legível do curso em `docs/` (GitHub Pages), pensada para quem chega pelo telemóvel e nunca usou o GitHub.
- Três exemplos resolvidos de entregas (biblioteca de prompts, fluxo documentado, limites de agente com teste de armadilhas), ligados a partir dos módulos 02–04.
- Enquadramento honesto de profundidade e tempo como referência inicial prática, coerente com os tempos dos módulos (valores revistos na entrada acima).
- Templates de issues como porta de feedback: «fiquei preso», correção de facto com fonte e sugestão.

## 2026-12-31 — Camada de referência

- Novo módulo 09: aprender com IA e manter-se atualizado sem FOMO, com diagnóstico final e portefólio.
- Nova secção `referencia/`: diagnóstico e planos de estudo, glossário sem jargão, escolher ferramentas, pesquisa e fontes, falhas frequentes e correções.
- Novos trilhos por perfil em `trilhos/`: trabalho e escritório, pequeno negócio, estudantes, criadores de conteúdo e técnico (opcional).
- Banco de 24 exercícios com entrega verificável e menu de 15 projetos graduados.
- Seis templates novos: verificação, fluxo repetível, limites de agente, decisão, sessão de estudo e especificação de app.
- README reorganizado com ponto de partida, trilhos, referência rápida e templates; CONTRIBUTING detalhado; LICENSE.md explícita.
- Script `scripts/verificar-links.py` para validar links internos antes de publicar.

## Base inicial

- Módulos 00–08, projeto final do agente pessoal, fontes gratuitas oficiais verificadas, checklist para avaliar cursos pagos e template de prompt reutilizável.

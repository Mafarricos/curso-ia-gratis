---
title: "Exemplo resolvido — Biblioteca de prompts (módulo 02)"
parent: "Exemplos resolvidos"
nav_order: 1
---

# Exemplo resolvido — Biblioteca de prompts (módulo 02)

> Exemplo fictício mas realista: «Marta», administrativa numa pequena empresa de serviços. Serve para veres o nível de detalhe de uma entrega bem feita. Copia a estrutura, não o conteúdo — os teus prompts têm de nascer das tuas tarefas.

## Os 5 prompts

### 1. Email de seguimento após reunião (trabalho)

```text
Papel: és um assistente administrativo a ajudar-me a escrever em PT-PT.
Objetivo: email de seguimento da reunião de hoje, para o cliente confirmar os próximos passos.
Contexto: as minhas notas da reunião são estas: [COLAR NOTAS]
Restrições: máximo 150 palavras, tom cordial e direto, sem promessas novas.
Formato: assunto; 3 decisões em lista; tabela responsável/prazo; próximo passo.
Incerteza: prazo que não esteja nas notas escreve [PRAZO POR CONFIRMAR].
Verificação: no fim, lista decisões e prazos que devo confirmar antes de enviar.
```

**Testado 2×:** reunião com cliente e reunião interna. **Como verifico:** comparo decisões/prazos com as notas; confirmo que não prometeu nada novo.

### 2. Resumo de documento longo (trabalho)

```text
Resume o documento abaixo para eu decidir se o leio inteiro.
Formato: 1) do que trata, em 2 frases; 2) 5 pontos que afetam o meu trabalho;
3) números, datas e obrigações mencionados, com a página/secção onde estão;
4) o que o documento NÃO diz e eu devia perguntar.
Regras: só o que está no documento; marca [VERIFICAR] onde não tiveres a certeza.
Documento: [COLAR]
```

**Testado 2×:** contrato de fornecedor e relatório trimestral. **Como verifico:** abro o original nos 3 números mais importantes e confirmo.

### 3. Ementa e lista de compras (casa)

```text
Tenho em casa: [LISTA DO FRIGORÍFICO E DESPENSA]
Somos [N] pessoas, jantamos em casa [DIAS], um de nós não come [RESTRIÇÃO].
Propõe ementas simples (máx. 30 min) usando primeiro o que já tenho.
Formato: tabela dia/prato; depois lista de compras só com o que falta,
agrupada por secção do supermercado, com quantidades.
Não inventes ingredientes que eu não tenha nem estejam na lista de compras.
```

**Testado 2×:** duas semanas seguidas. **Como verifico:** confiro a lista contra a despensa antes de sair; quantidades ajusto eu.

### 4. Explicar um tema para aprender (estudo)

```text
Quero perceber [TEMA] ao nível de explicar a um colega.
Primeiro: os 5 conceitos essenciais e o erro mais comum de quem começa.
Depois, um conceito de cada vez: explicação curta + exemplo do meu contexto
([CONTEXTO]). No fim de cada um, faz-me uma pergunta e espera pela resposta.
Não avances enquanto eu não responder. Corrige o meu raciocínio, não me dês
a resposta feita.
```

**Testado 2×:** dois temas diferentes. **Como verifico:** escrevo o resumo sem olhar e comparo; o que falhar, repito.

### 5. Descrição honesta para vender (comunicação)

```text
Escreve um anúncio para vender [OBJETO] em [PLATAFORMA], em PT-PT.
Factos (só estes): [IDADE, ESTADO, DEFEITOS, PREÇO, ENTREGA]
Restrições: título máx. 60 caracteres, descrição máx. 90 palavras,
honesto sobre os defeitos, sem superlativos vazios.
Formato: título / descrição / 5 características / frase de entrega.
Não inventes características. No fim, lista perguntas que um comprador
faria e o anúncio não responde.
```

**Testado 2×:** dois objetos diferentes. **Como verifico:** releio como compradora desconfiada; se alguma frase me surpreenderia ao ver o objeto, sai.

## O que torna esta biblioteca uma boa entrega

- Cada prompt tem **contexto, restrições, formato e regra de não-invenção** — não é uma frase mágica.
- Cada um foi **testado duas vezes com dados diferentes** e tem **critério de verificação escrito**.
- Os [PREENCHER]/[COLAR] marcam o que muda de cada vez; o resto fica fixo.
- Outra pessoa conseguiria usar estes prompts e obter resultado parecido — é o teste do módulo 02.

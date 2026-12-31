---
title: "03 — Fluxos repetíveis (antes de agentes)"
parent: "Módulos"
nav_order: 4
---

# 03 — Fluxos repetíveis (antes de agentes)
**Tempo:** 3 h · **Entrega:** 1 fluxo documentado que outra pessoa consegue executar

## Objetivo
- Transformar uma tarefa que repetes num processo com passos, entradas e saídas claras.
- Saber onde a IA entra, onde entras tu, e onde se verifica.
- Medir se o fluxo poupa mesmo tempo — com números teus, não promessas.

## A ideia central
Um agente sem fluxo é um estagiário sem instruções: improvisa. Um **fluxo** é a receita: entrada → passos (teus e da IA) → verificação → saída. Quem domina fluxos consegue depois automatizar ou delegar a um agente em segurança. Quem salta para agentes sem fluxo só automatiza a confusão.

## Exemplo guiado: relatório semanal em 15 minutos
**Situação:** todas as sextas tens de resumir a semana para a chefia/equipa e demoras 1 hora a juntar notas soltas.

**O fluxo:**
1. **Entrada (tu, durante a semana):** notas soltas numa nota única do telemóvel — 1 linha por acontecimento, sem formatar.
2. **Passo IA — estruturar:** cola as notas e pede:
```text
Transforma estas notas soltas no meu relatório semanal.
Estrutura: Feito / Em curso / Bloqueios / Próxima semana.
Regras: só uses factos das notas; não inventes datas nem resultados;
onde uma nota estiver ambígua, escreve [CONFIRMAR: ...] em vez de adivinhar.
Tom: direto, frases curtas, PT-PT. Máximo 250 palavras.
Notas: [COLAR]
```
3. **Verificação (tu, 5 min):** resolves os [CONFIRMAR], confirmas números e nomes. Este passo nunca se delega.
4. **Passo IA — polir:** «Encurta 20% sem perder factos. Mantém os [CONFIRMAR] resolvidos como estão.»
5. **Saída:** colas no email/documento. Regista o tempo total.

**O que observar:** a IA fez a parte mecânica (estruturar, polir); tu ficaste com o julgamento (o que é verdade, o que se promete). É esta divisão que se procura em todos os fluxos.

## Agora tu, passo a passo
1. Lista 5 tarefas que repetes pelo menos uma vez por mês. Escolhe a que mais te irrita ou mais tempo consome.
2. Descreve como a fazes hoje, passo a passo, sem IA. Cronometra da próxima vez que a fizeres «à antiga» — é o teu antes.
3. Desenha o fluxo novo: entrada, passos IA (com o prompt exato de cada um), passos teus, ponto de verificação, saída.
4. Executa o fluxo completo **duas vezes** em situações reais. Na primeira, anota tudo o que falhou; ajusta os prompts; na segunda, cronometra.
5. Documenta em 1 página, como se fosse para um colega te substituir nas férias.

Escolhe uma tarefa que consigas executar **pelo menos 3 vezes nas próximas 2 semanas** (diária ou semanal). Se a tua tarefa candidata é mensal, usa-a para desenhar o fluxo, mas faz as 3 execuções de treino com uma tarefa mais frequente — senão o módulo fica em aberto um mês e perdes o fio.

## Entrega: o teu fluxo documentado
```text
Tarefa: ... | Frequência: ... | Tempo antes: ... | Tempo com fluxo: ...
Entrada: (o que junto, onde)
Passo 1 (eu): ...
Passo 2 (IA): prompt exato: ...
Verificação (eu): o que confirmo, como
Saída: (formato, destino)
Se falhar: (o que faço quando a IA erra aqui)
```

## Se correr mal
- **A IA salta passos ou mistura tudo:** um prompt por passo. Fluxo bom é uma cadeia de pedidos pequenos e verificáveis, não um pedido gigante.
- **Resultados inconsistentes entre semanas:** a entrada varia. Padroniza a entrada (modelo de notas, campos fixos) antes de culpares o prompt.
- **Não poupou tempo:** ou a tarefa era demasiado pequena, ou estás a verificar o que não precisa e a não verificar o que precisa. Mede onde foi o tempo.

## Verificação
- [ ] Fluxo executado 2 vezes em situações reais, com tempos registados.
- [ ] Ponto de verificação humana explícito, antes da saída.
- [ ] Outra pessoa conseguiria executar só com o meu documento.

Vê uma entrega preenchida: [exemplo resolvido de fluxo documentado](../exemplos/fluxo-documentado-exemplo.md).

## Teste do módulo (passa/não passa)
Executa o fluxo uma terceira vez **sem improvisar**: segue o teu documento à letra. **Passas se:** o resultado sair utilizável e o tempo for menor do que o «antes» que mediste. Se tiveres de inventar passos pelo caminho, o documento está incompleto — completa-o onde tropeçaste.

## Desafio extra
Acrescenta ao fluxo um passo de «crítica»: a IA relê a saída à procura de erros, omissões e promessas que não devias fazer. Compara quantos problemas apanha antes de ti.

## Aprofundar (base gratuita)
- [Applied AI Foundations — OpenAI Academy](https://academy.openai.com/public/courses/applied-ai-foundations-szsmv): transformar prompts em fluxos repetíveis com pontos de revisão.

## Ver na prática

> **Ver na prática:** [vender usados parados com ajuda de um assistente](../casos-reais.md#vender-usados) e o [início público do AutoCut](../casos-reais.md#autocut), um fluxo de criador a nascer.

---
title: "Exemplo resolvido — Fluxo documentado (módulo 03)"
parent: "Exemplos resolvidos"
nav_order: 3
---

# Exemplo resolvido — Fluxo documentado (módulo 03)

> Exemplo fictício mas realista, no formato do [template de fluxo](../templates/fluxo-repetivel.md). Repara nos tempos medidos, no ponto de verificação e no registo de erros — é isso que distingue um fluxo de uma intenção.

```text
Tarefa: relatório semanal para a chefia | Frequência: semanal (sexta)
Tempo antes: ~60 min | Tempo com fluxo: ~15 min (medido 3 semanas)

ENTRADA (o que junto, onde, em que formato):
Nota única no telemóvel, «Semana», 1 linha por acontecimento durante a
semana, sem formatar. Ex.: «ter cliente X aprovou orçamento», «qua avaria
impressora resolvida», «qui reunião fornecedor Y adiada p/ dia 18».

PASSO 1 (eu, 2 min): releio a nota e apago linhas pessoais/irrelevantes.
PASSO 2 (IA): prompt exato:
  Transforma estas notas soltas no meu relatório semanal.
  Estrutura: Feito / Em curso / Bloqueios / Próxima semana.
  Regras: só factos das notas; não inventes datas nem resultados;
  onde uma nota estiver ambígua, escreve [CONFIRMAR: ...].
  Tom direto, frases curtas, PT-PT, máximo 250 palavras.
  Notas: [COLAR]
PASSO 3 (eu — verificação, 5 min): resolvo os [CONFIRMAR], confirmo
  nomes, datas e números contra as notas e a agenda. Este passo nunca
  se delega: é o que assino.
PASSO 4 (IA, opcional — polir): «Encurta 20% sem perder factos.
  Mantém datas e nomes exatamente como estão.»

SAÍDA: email para a chefia, sexta até às 17h. Guardo cópia na pasta
«Relatórios» com a data.
SE FALHAR: se inventar um facto, volto às notas e corrijo à mão;
  se a estrutura vier trocada, repito o passo 2 com a estrutura colada
  outra vez. Nunca envio sem o passo 3.
REGISTO DE ERROS E AJUSTES:
- Semana 1: inventou «reunião de segunda» que não estava nas notas.
  → Ajuste: acrescentei «só factos das notas» e os [CONFIRMAR].
- Semana 2: misturou Bloqueios com Em curso.
  → Ajuste: um exemplo de cada secção no prompt.
- Semana 3: sem erros; 14 minutos no total.
```

## O que torna este fluxo uma boa entrega

- **Tempos medidos**, não estimados: 60 → 15 minutos, em 3 execuções reais.
- **Verificação humana explícita** antes da saída, com o que se confirma e como.
- **Prompt exato guardado**, para a tarefa não depender de memória nem de sorte.
- **Registo de erros com ajustes**: o fluxo melhorou porque os erros ficaram escritos.
- Outra pessoa conseguiria executá-lo só com este documento — o teste do módulo 03.

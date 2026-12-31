---
title: "Exemplo resolvido — Análise de dados anonimizada e conferida (módulo 06)"
parent: "Exemplos resolvidos"
nav_order: 6
---

# Exemplo resolvido — Análise de dados anonimizada e conferida (módulo 06)

> Exemplo fictício mas realista: «Tiago» exportou o extrato bancário de novembro em CSV para descobrir quanto gastava realmente em subscrições e pequenas compras recorrentes. Podes descarregar e testar exatamente este conjunto de dados em [`extrato-treino.csv`](dados/extrato-treino.csv).

## 1. Como foi feita a anonimização (antes de abrir o assistente)

1. Exportou o ficheiro `movimentos-nov.csv` do banco (separador `;`) e guardou o original intocado fora da pasta de testes.
2. Numa cópia na folha de cálculo, **apagou** as colunas `Saldo após movimento`, `N.º Conta` e `Referência/IBAN`, deixando só `Data;Descrição;Valor`.
3. Nas transferências com nomes de pessoas («TRF MB WAY JOAO SILVA»), substituiu o nome por `[PESSOA 1]`, `[SENHORIO]`.

Excerto do que entrou no pedido (os 24 movimentos completos estão em [`extrato-treino.csv`](dados/extrato-treino.csv)):

```text
Data;Descrição;Valor
02/11/2026;CONTINENTE MODELO;-54,20
03/11/2026;STREAMING VIDEO MENSAL;-11,99
05/11/2026;VIA VERDE PORTAGENS;-8,45
08/11/2026;APP FITNESS PRO;-9,99
12/11/2026;PINGO DOCE;-38,90
15/11/2026;CLOUD ARMAZENAMENTO;-2,99
19/11/2026;VIA VERDE ESTACIONAMENTO;-3,20
24/11/2026;CONTINENTE BOM DIA;-14,20
27/11/2026;AUDIOBOOKS SUB;-8,99
```

## 2. Entrega registada e erros apanhados na conferência

```text
Dados analisados: 24 movimentos de novembro (cópia CSV só com Data, Descrição e Valor).
Anonimização feita: removidos saldo, IBAN, n.º de conta e nomes próprios em MB Way.
Pergunta que queria responder: quanto pago por mês e por ano em subscrições automáticas
e se os totais por categoria batem certo com o extrato.

RESPOSTA (após conferência minha):
- Supermercado: 246,80 € (6 movimentos; maior: 54,20 €)
- Casa: 109,80 € (3 movimentos) · Saúde: 74,40 € (2 movimentos) · Lazer: 25,50 € (3 movimentos)
- Transportes: 62,65 € (combustível + 3 movimentos Via Verde)
- Subscrições detetadas: 5 serviços = 40,95 €/mês (491,40 €/ano!) — total de saídas: 560,10 €

CONFERÊNCIA NA FOLHA DE CÁLCULO (erros que apanhei à IA):
1. Erro de soma em Supermercado: a IA apresentou 232,60 € porque saltou a linha de
   24/11 («CONTINENTE BOM DIA -14,20») na soma, embora a tivesse listado! Apanhei ao
   filtrar as lojas de supermercado na folha de cálculo.
2. Classificação trocada: pôs «VIA VERDE ESTACIONAMENTO» em «Outros» e «VIA VERDE
   PORTAGENS» em «Transportes». Dei a regra «tudo o que começa por VIA VERDE é
   Transportes» e pedi também a fórmula de Excel para o próximo mês:
   =SOMA.SE(B2:B25; "*VIA VERDE*"; C2:C25)

DECISÃO QUE TOMEI COM ISTO:
Cancelei no próprio dia «APP FITNESS PRO» (9,99 €/mês, sem uso há 4 meses) e
«AUDIOBOOKS SUB» (8,99 €/mês) → poupança real confirmada de 18,98 €/mês (227,76 €/ano).
```

## O que torna esta análise uma boa entrega

- **Anonimização a partir do CSV**, apagando colunas inteiras em vez de tentar «riscar» um PDF.
- **Divisão certa de trabalho:** a IA agrupou descrições confusas do extrato e destacou 5 subscrições espalhadas pelo mês; a folha de cálculo validou as somas ao cêntimo.
- **Terminou numa decisão concreta e mensurável**, não apenas numa tabela bonita.

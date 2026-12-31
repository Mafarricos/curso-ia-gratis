---
title: "Exemplo resolvido — App sem código testada e corrigida (módulo 05)"
parent: "Exemplos resolvidos"
nav_order: 5
---

# Exemplo resolvido — App sem código testada e corrigida (módulo 05)

> Exemplo fictício mas realista, no formato do [template de especificação de app](../templates/especificacao-app.md): «Sofia», que nunca programou, pediu um controlador simples de validades da despensa/arca num único ficheiro HTML. Repara sobretudo nos **erros apanhados nos testes** e nos **pedidos cirúrgicos** que os resolveram.

## 1. Especificação e registo da entrega

```text
Nome e para que serve (1 frase): «Validades lá de casa» — lista simples no telemóvel
para saber o que está prestes a passar de prazo na despensa e no congelador.
Para quem: eu e o meu companheiro (no telemóvel da cozinha) | Onde corre: navegador
Sem internet depois de aberta? sim | Contas ou servidores? não (ficheiro único HTML)

ECRÃ PRINCIPAL — o que se vê e o que se pode fazer:
- Formulário rápido: Produto, Local (Despensa / Frigorífico / Congelador),
  Quantidade, Data de validade e botão grande «Guardar».
- Lista ordenada pela validade mais próxima primeiro, com destaque visual para o que
  expira nos próximos 7 dias ou já expirou.
- Botão «Consumido/Apagar» em cada item, com confirmação.
- Botões no fundo: «Exportar CSV» e «Importar CSV» (para backup).

DADOS QUE GUARDA (e onde): localStorage do navegador daquele aparelho.
EXPORTAR / BACKUP: botão Exportar CSV; guardo o ficheiro exportado no fim do mês.

COMO SEI QUE FUNCIONA (testes meus):
- [x] Tarefa principal feita do início ao fim (adicionei 6 produtos reais)
- [x] Fechar e reabrir: os dados continuam lá
- [x] Casos maus: campo vazio, quantidade com vírgula (1,5 kg), data passada
- [x] Apagar com confirmação
- [x] Outra pessoa usou sem explicações minhas (o meu companheiro adicionou 2 itens)

Ficheiro guardado em: IA na Prática/05-app/validades.html
Cópia de segurança em: IA na Prática/05-app/validades-2026-12-31-v2.html
Limitações que conheço: não sincroniza sozinho entre dois telemóveis; se limpar os
dados do navegador sem exportar CSV primeiro, perco a lista.
Próxima funcionalidade (uma só): filtro rápido para ver só «Congelador».
```

## 2. Diário de testes e correções cirúrgicas (onde a app ficou utilizável)

A primeira versão abriu à primeira, mas falhou em três testes práticos. Em vez de pedir «melhora a app», cada falha levou um pedido isolado sobre uma cópia guardada:

| Teste que falhou | O que aconteceu | Pedido cirúrgico à IA |
|---|---|---|
| Quantidade `1,5` no telemóvel | Mostrou `NaN` porque o código só aceitava ponto (`1.5`) | «Quando escrevo `1,5` na quantidade, aparece `NaN`. Aceita texto livre ou converte vírgula em ponto, sem alterar mais nada no ficheiro.» |
| Abrir o CSV no Excel em PT-PT | Tudo colado numa coluna só e acentos estragados (`FeijÃ£o`) | «O CSV exportado abre numa coluna só e estraga os acentos no Excel em Portugal. Muda o separador do CSV para `;` e acrescenta UTF-8 com BOM, mantendo o resto igual.» |
| Teste do módulo (alteração nova) | Pedi um filtro por local e a IA apagou o botão de confirmação ao remover | Voltei à cópia `v1` que funcionava e pedi: «A partir deste código exato, acrescenta apenas um filtro por Local acima da lista. Não alteres a função de apagar nem o CSV.» |

## O que torna esta entrega uma boa prova de competência

- **Comportamento especificado antes do código:** ecrã, dados, funcionamento offline e backup definidos à partida.
- **Casos maus testados de propósito:** vírgula portuguesa, acentos no CSV e teste com outra pessoa real.
- **Cópias numeradas antes de pedir mudanças:** quando a terceira alteração partiu uma função antiga, voltar atrás demorou 10 segundos.

Queres ver e testar um ficheiro HTML único real no teu navegador ou telemóvel? Abre ou guarda a [app de despesas de exemplo (`despesas-exemplo.html`)](dados/despesas-exemplo.html), construída segundo o exemplo guiado do módulo 05.

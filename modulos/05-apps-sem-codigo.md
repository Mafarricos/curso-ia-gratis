---
title: "05 — Apps e sites sem saber programar"
parent: "Módulos"
nav_order: 6
---

# 05 — Apps e sites sem saber programar
**Tempo:** 4–6 h · **Entrega:** 1 app/site pequeno a funcionar, testado por ti

## Objetivo
- Pedir código à IA como quem encomenda: especificação clara, entregas pequenas, testes teus.
- Publicar ou guardar o resultado de forma que consigas voltar a abrir e alterar.
- Perceber o suficiente para não ficares refém: onde está o código, como se muda, o que não tocar.

«Sem código» significa: a IA escreve o código, tu especificas, testas e decides. Se não testares, não sabes se funciona.

## Exemplo guiado: um contador de despesas da casa
**Especificação — copia e adapta (repara: nenhuma linha de código, tudo comportamento):**
```text
Quero uma página web simples, num único ficheiro HTML, para registar despesas da casa.
Funciona no telemóvel e no computador, sem internet depois de aberta, sem contas nem servidores.
Ecrã principal: formulário com valor (€), categoria (Supermercado, Casa, Transportes, Lazer, Outros), nota opcional e botão «Adicionar».
Abaixo: lista das despesas do mês atual, total do mês em destaque e total por categoria.
Guardar os dados no navegador (localStorage) para não se perderem ao fechar.
Botão para apagar uma despesa, com confirmação. Botão para exportar CSV.
Português de Portugal, botões grandes, legível com luz do sol: contraste alto.
Entrega só o ficheiro completo e, no fim, 3 frases: como abro, onde ficam os dados, como faço backup.
```
**Testa como um utilizador desconfiado:**
1. Adiciona 3 despesas reais. Fecha e reabre: continuam lá?
2. Tenta valor vazio, valor com vírgula (12,50) e valor absurdo (999999). O que acontece?
3. Apaga uma despesa. Exporta o CSV e abre-o: os valores batem certo com a lista?
4. Mostra a outra pessoa sem explicares nada: consegue adicionar uma despesa sozinha?

**Corrige em conversa, um problema de cada vez:** «Quando escrevo 12,50 com vírgula, dá erro. Aceita vírgula e ponto como separador decimal, sem mudar o resto.» Pedidos pequenos e cirúrgicos; «refaz tudo melhor» parte o que já funcionava.

## Agora tu, passo a passo
1. Escolhe um problema pequeno e teu: lista de compras partilhável, registo de treinos, calculadora de orçamento de uma obra, página de um pequeno negócio, contador de dias para um evento. Pequeno é requisito, não falta de ambição.
2. Escreve a especificação com: para quem, ecrãs, dados que guarda, o que acontece sem internet, idioma e como sabes que funciona.
3. Pede a primeira versão **mínima** (só o ecrã principal a funcionar). Testa. Só depois pede a funcionalidade seguinte.
4. Testa os casos maus: campos vazios, números estranhos, fechar e reabrir, ecrã pequeno.
5. Guarda o ficheiro e uma cópia de segurança com data. Anota como se abre e como se faz backup dos dados.
6. Se quiseres publicar: pede à IA as opções gratuitas atuais e os passos, e confirma preços/condições nas páginas oficiais antes de criares contas.

**Guardar a app (o passo onde quase todos ficam presos):** copia todo o código da resposta da IA, cola num editor de texto simples (Bloco de Notas no Windows, TextEdit em modo texto simples no Mac) e guarda como `despesas.html` — a terminação tem de ser `.html`, não `.txt`. Depois faz duplo clique no ficheiro: abre no navegador, sem internet. No telemóvel, envia o ficheiro para ti próprio (email/WhatsApp) e abre-o a partir daí; alguns telemóveis precisam de uma app de ficheiros para isto.

**Onde ficam os dados:** no `localStorage` daquele navegador, naquele aparelho. Se limpares os dados do navegador ou mudares de telemóvel, os dados não vão atrás. É por isso que o botão «exportar CSV» e a cópia de segurança fazem parte da especificação — exporta uma vez por mês.

**Limite honesto desta técnica:** um ficheiro único não partilha dados entre pessoas nem sincroniza entre aparelhos. «Lista partilhável» ou contas de utilizador exigem servidor — fica para depois do curso.

## Entrega
```text
A minha app: (nome e para que serve, 1 frase)
Ficheiro guardado em: ... | Cópia de segurança em: ...
Testei: adicionar / apagar / fechar e reabrir / dados errados / outra pessoa usou
Limitações que conheço: ...
Próxima funcionalidade que pediria: ...
```

## Se correr mal
- **A IA entrega código que não abre:** cola a mensagem de erro exata e pede correção mínima. Sem a mensagem, ela adivinha.
- **Cada correção parte outra coisa:** volta à cópia de segurança que funcionava e pede mudanças uma de cada vez, dizendo «sem mudar o resto».
- **Dados desapareceram:** provavelmente estavam só no navegador. É por isso que exportar/backup faz parte da especificação desde o início.

## Verificação
- [ ] A app abre e faz a tarefa principal, testada por mim e por outra pessoa.
- [ ] Sei onde estão o ficheiro e os dados, e tenho cópia de segurança.
- [ ] Testei pelo menos 3 casos maus (vazio, formato errado, reabrir).

Usa o [template de especificação de app](../templates/especificacao-app.md), vê o diário de testes no [exemplo resolvido de app sem código](../exemplos/app-sem-codigo-exemplo.md) e experimenta no navegador a [app HTML de despesas pronta a abrir](../exemplos/dados/despesas-exemplo.html).

## Teste do módulo (passa/não passa)
Pede uma alteração nova que não estava na especificação (ex.: «acrescenta um gráfico de barras por categoria») e integra-a sem perder dados nem partir o resto. **Passas se:** conseguires especificar, testar e, se correr mal, voltar à cópia anterior sozinho. É isto, na prática, «fazer apps sem saber programar»: não é o primeiro pedido, é o ciclo especificar → testar → corrigir.

## Desafio extra
Pede à IA que te explique o teu próprio ficheiro em linguagem simples, secção a secção, e marca onde mudarias o título, as cores e as categorias. Faz uma dessas mudanças tu, à mão, numa cópia. Perder o medo do ficheiro vale mais do que a funcionalidade.

## Aprofundar (base gratuita)
- [Generative AI for Beginners — Microsoft](https://github.com/microsoft/generative-ai-for-beginners), incluindo a lição de aplicações low-code, para quem quiser ver o lado técnico.

## Ver na prática

> **Ver na prática:** a [primeira versão pública do AutoCut](../casos-reais.md#autocut), a [ferramenta BadBox](../casos-reais.md#badbox) e a [execução do CleanYourTV](../casos-reais.md#cleanyourtv), projeto open-source de outra pessoa.

---
title: "02 — Prompts que dão resultados profissionais"
parent: "Módulos"
nav_order: 3
---

# 02 — Prompts que dão resultados profissionais
**Tempo:** 2 h · **Entrega:** a tua biblioteca de 5 prompts reutilizáveis, testados

## Objetivo
- Escrever pedidos completos à primeira, sem depender de «truques».
- Reutilizar o que funciona: prompts como ferramentas tuas, não como frases mágicas.
- Separar gerar de verificar, para apanhar erros antes de usares o resultado.

## A fórmula (não é magia, é especificação)
**Papel + Objetivo + Contexto + Restrições + Formato + Exemplo + Critério de verificação**

Não precisas dos 7 elementos sempre. Precisas de pensar neles: o que não disseres, a IA adivinha — e adivinha a média da internet, não a tua realidade.

## Exemplo guiado: o mesmo pedido, fraco e forte
**Fraco:** «Escreve um anúncio para vender a minha bicicleta.»

**Forte — copia e adapta:**
```text
És um copywriter de classificados em Portugal.
Objetivo: anúncio para vender a minha bicicleta de cidade no OLX, para vender em 2 semanas sem baixar muito o preço.
Contexto: bicicleta urbana, quadro de alumínio tamanho M, 7 velocidades, travões novos em 2025, pequenos riscos no quadro, comprada em 2022 por 420 €, vendo por 190 €. Entrego em mão em Coimbra.
Restrições: PT-PT, título com máximo 60 caracteres, descrição com máximo 90 palavras, honesto sobre os riscos, sem superlativos vazios («imperdível», «único»).
Formato: título / descrição / 5 pontos de características / frase final sobre entrega.
Não inventes características que não estejam no contexto.
```
**Depois, verifica em segunda passagem:**
```text
Relê o anúncio que escreveste como um comprador desconfiado.
Lista: 1) afirmações sem prova, 2) perguntas que um comprador faria e o anúncio não responde, 3) uma frase que cortavas.
Não reescrevas ainda: só diagnostica.
```
Esta separação — **gerar, depois criticar, só depois corrigir** — é a técnica que mais sobe a qualidade, em qualquer tarefa.

## Técnicas que funcionam (e porquê)
1. **Dar o material-fonte** em vez de pedir de memória — reduz invenção. Cola o texto, os números, o email original.
2. **Pedir estrutura antes do texto** — corriges o esqueleto em 10 segundos, não 3 páginas no fim.
3. **Mostrar um exemplo do que queres** (um bom, um mau) — calibra tom e formato melhor do que adjetivos.
4. **Pedir incerteza explícita** — «marca [VERIFICAR] o que não souberes; não inventes números/datas/nomes».
5. **Iterar com feedback concreto** — «encurta 30%, mantém os 3 números, tom mais direto» vence «melhora isto» sempre.
6. **Pedir alternativas** — «dá-me 3 versões: curta, formal e bem-humorada» e escolhes, em vez de aceitares a primeira.
7. **Entrevista inversa (quando não sabes o que falta)** — termina o pedido com: «Antes de responderes, faz-me até 3 perguntas sobre o contexto que te falta para fazeres um trabalho rigoroso.» A própria IA ajuda-te a fechar a especificação.

## Agora tu, passo a passo
1. Escolhe 5 tarefas que repetes na vida real, uma de cada área: trabalho, finanças pessoais, estudo/aprendizagem, casa e conteúdo/comunicação.
2. Para cada uma, escreve o prompt com a fórmula completa, usando o [template de prompt](../templates/prompt-tarefa.md). Deixa [PREENCHER] onde muda de cada vez.
3. Testa cada prompt **duas vezes, com dados diferentes**. Um prompt que só funciona uma vez é sorte, não ferramenta.
4. Faz a segunda passagem de verificação em pelo menos 2 deles e regista o que apanhaste.
5. Guarda a biblioteca onde a vais mesmo usar: notas do telemóvel, documento fixado, ou os «prompts guardados» do assistente.

## Entrega: a tua biblioteca
| # | Tarefa | Prompt (com [PREENCHER]) | Testado 2×? | Como verifico o resultado |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

## Se correr mal
- **Resultado bonito mas inútil:** faltou objetivo mensurável. Diz para que serve e como vais julgar («para o cliente perceber em 10 segundos quanto custa»).
- **Tom errado:** mostra um exemplo teu («escreve neste tom: …») em vez de descreveres o tom com adjetivos.
- **Demasiado criativo com factos:** volta ao material-fonte e à regra «só uses o que te dei; o resto marca [VERIFICAR]».

## Verificação
- [ ] 5 prompts testados duas vezes cada, com dados diferentes.
- [ ] Cada prompt diz como verificar o resultado.
- [ ] Outra pessoa conseguiria usar os meus prompts e obter resultado parecido.

Vê uma entrega preenchida: [exemplo resolvido de biblioteca de prompts](../exemplos/biblioteca-de-prompts-exemplo.md).

## Desafio extra
Pega no prompt que mais usas e faz 3 versões: rápida (2 linhas), completa (fórmula inteira) e «modo especialista» (com exemplos e critérios). Usa cada uma uma semana e fica com a que ganha no teu caso real.

## Teste do módulo (passa/não passa)
Dá um dos teus 5 prompts a outra pessoa (ou a ti, daqui a uma semana, sem contexto) com dados novos. **Passas se:** o resultado sair utilizável sem explicações adicionais tuas. Se precisares de explicar «o que eu queria dizer era…», o prompt ainda não é ferramenta — reescreve-o com o que faltou.

## Aprofundar (base gratuita)
- [AI Foundations — OpenAI Academy](https://academy.openai.com/public/courses/ai-foundations-dnq5w) e [AI Fluency — Anthropic](https://academy.claude.com/courses/ai-fluency-framework-foundations), para praticares com exercícios guiados.

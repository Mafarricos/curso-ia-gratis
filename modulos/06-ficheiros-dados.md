---
title: "06 — Ligar a IA ao teu mundo: ficheiros e folhas de cálculo"
parent: "Módulos"
nav_order: 7
---

# 06 — Ligar a IA ao teu mundo: ficheiros e folhas de cálculo
**Tempo:** 3 h · **Entrega:** 1 análise dos teus dados, com números conferidos por ti

## Objetivo
- Dar documentos e folhas de cálculo à IA sem entregar dados sensíveis.
- Pedir análises que consegues conferir — e conferi-las mesmo.
- Transformar dados desarrumados (talões, extratos, listas) em tabelas úteis.

## A regra antes de tudo: anonimiza
Antes de colares ou carregares qualquer documento:
- Remove ou substitui: nome completo, NIF, IBAN, morada, números de cliente/conta, dados de saúde identificáveis.
- Substitui por etiquetas: [NOME], [CONTA 1]. A análise raramente precisa da identidade; precisa dos números e das categorias.
- Se o documento for de outra pessoa (clientes, família, trabalho), pergunta-te se tens autorização para o partilhar com um serviço externo. Na dúvida, não partilhes.

**Três armadilhas práticas:** 1) Riscar o nome num PDF com um marcador digital pode deixar o texto escondido por baixo — para anonimizar, trabalha a partir do CSV ou copia só as colunas data/descrição/valor para um documento novo. 2) CSV português usa muitas vezes `;` como separador e vírgula nos decimais (12,50); se a folha de cálculo mostrar tudo numa coluna só, importa com separador `;`. 3) Fotografias de talões podem levar localização nos metadados: fotografa só o papel, sem pessoas nem moradas à volta.

**Sem dados teus à mão?** Descarrega o [extrato CSV fictício de treino (`extrato-treino.csv`)](../exemplos/dados/extrato-treino.csv) (24 movimentos com separador `;`) e confere os totais contra este gabarito: Supermercado 246,80 € · Casa 109,80 € · Saúde 74,40 € · Transportes 62,65 € · Subscrições 40,95 € · Lazer 25,50 € (total de saídas: 560,10 €; entradas: 1 450,00 €). Se preferires colar só algumas linhas rápidas no chat, usa estes movimentos curtos: Supermercado 42,30 + 18,75 (61,05) · Transportes 9,60 · Subscrição música 6,99 · Farmácia 23,40 · Café 4,50 + 4,50 (9,00) · Transferência recebida 200,00. Se a IA der outros números, já tens o teu primeiro erro para registar.

## Exemplo guiado: para onde foi o dinheiro este mês
**Situação:** tens o extrato do banco em PDF/CSV e queres perceber os gastos sem entregar a tua vida a um servidor.

**Passo 1 — prepara:** exporta o extrato em CSV se o banco permitir. Abre-o e apaga as colunas de saldo e referências; mantém data, descrição e valor. Substitui o teu nome e número de conta se aparecerem.

**Passo 2 — pede a análise:**
```text
Analisa estes movimentos bancários anonimizados de um mês.
1) Agrupa cada movimento numa categoria: Casa, Supermercado, Transportes, Saúde, Lazer, Subscrições, Transferências, Outros.
2) Apresenta uma tabela: categoria | total gasto | n.º de movimentos | maior movimento.
3) Lista as subscrições recorrentes que detetares, com valor e periodicidade aparente.
4) Assinala movimentos que não conseguiste classificar, sem adivinhar.
Regras: usa só os dados que te dei; mostra como chegaste a cada total; não dês conselhos de investimento.
Dados: [COLAR CSV]
```
**Passo 3 — confere (não saltes):** soma tu, na folha de cálculo, o total de uma categoria e compara. Confere o maior movimento contra o extrato original. Se um total não bater, pede: «o total de Supermercado não confere com a minha soma de X; lista os movimentos que incluíste nessa categoria».

**O que observar:** a IA é rápida a classificar e a resumir, mas pode somar mal ou classificar com confiança o que não percebeu. O teu trabalho é conferir amostras e totais — 10 minutos que transformam «acho que gasto muito» em números em que confias. Melhor ainda: pede à IA **a fórmula para a tua folha de cálculo** («dá-me a fórmula para Excel em português de Portugal, com `;`, para somar tudo o que contenha Continente ou Pingo Doce») — assim quem calcula ao cêntimo é a folha, não o modelo.

## Agora tu, passo a passo
1. Escolhe um conjunto de dados teu: extrato de um mês, talões de compras, registo de treinos, inventário de casa, lista de clientes (anonimizada).
2. Anonimiza seguindo a regra acima. Guarda o original intocado; trabalha numa cópia.
3. Pede uma primeira análise com estrutura: tabela, categorias, o que não conseguiu classificar.
4. Confere pelo menos 2 totais e 3 classificações contra o original. Regista os erros que apanhaste.
5. Pede uma segunda vista útil: comparação com o mês anterior, evolução semanal, ou «os 5 maiores gastos e o que têm em comum».
6. Guarda a análise e os prompts usados — no próximo mês, repetes em minutos (é um fluxo do módulo 03).

## Entrega
```text
Dados analisados: ... | Anonimização feita: ...
Pergunta que queria responder: ...
Resposta (com números): ...
Conferi: (totais/classificações) | Erros que apanhei: ...
Decisão que tomei com isto: ...
```

## Se correr mal
- **Totais errados:** pede a lista de movimentos por categoria e soma tu. Para contas sérias, a folha de cálculo soma; a IA classifica e explica.
- **Classificações absurdas:** dá exemplos teus («Pingo Doce e Continente são Supermercado; Via Verde é Transportes») e pede para refazer só as categorias afetadas.
- **Documento demasiado grande/recusado:** divide por mês ou por secções e analisa em partes, juntando os resultados tu.

## Verificação
- [ ] Dados anonimizados antes de partilhar; original guardado intocado.
- [ ] Conferi totais e classificações contra o original e registei erros.
- [ ] A análise responde a uma pergunta concreta e levou a uma decisão.

Vê uma entrega preenchida, incluindo um erro de soma apanhado na conferência: [exemplo resolvido de análise de dados](../exemplos/analise-dados-exemplo.md).

## Teste do módulo (passa/não passa)
Introduz de propósito um erro nos dados (duplica um movimento grande) sem dizeres à IA, e pede a análise outra vez. **Passas se:** o teu processo de conferência apanhar o duplicado. Se não apanhar, o teu ponto de verificação está fraco — reforça-o (ex.: conferir sempre o maior movimento e o total geral contra o extrato).

## Desafio extra
Transforma 10 talões/faturas em papel (fotografados) numa tabela com data, loja, total e categoria. Confere cada total contra o papel. É o exercício que melhor mostra onde a leitura automática acerta e onde inventa.

## Aprofundar (base gratuita)
- [Applied AI Foundations — OpenAI Academy](https://academy.openai.com/public/courses/applied-ai-foundations-szsmv), para estruturares o fluxo com pontos de revisão.

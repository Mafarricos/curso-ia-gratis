---
title: "Trilho técnico (opcional): programar e construir com IA"
parent: "Trilhos por perfil"
nav_order: 5
---

# Trilho técnico (opcional): programar e construir com IA

**Para quem:** já programa um pouco — ou quer começar — e quer ir além do assistente: código assistido, APIs, automações e IA local. Este trilho não é necessário para concluir o curso; é a ponte para quem quer construir.

**Pré-requisitos honestos:** conforto básico com ficheiros e pastas, vontade de ler mensagens de erro, e um editor de código instalado. Python básico ajuda nas fontes técnicas indicadas no fim.

**Ordem sugerida:** curso principal completo (00–09) → este trilho. Saltar a base para «ir direto aos agentes» é o erro mais caro que vemos: sem fluxos, limites e verificação, o código gerado só acelera a confusão.

## Degraus, um de cada vez

### 1. Programar com assistente, com método

- Especifica comportamento antes de pedir código: entradas, saídas, casos maus (módulo 05, agora com código à vista).
- Pede entregas pequenas e testa cada uma. Cola mensagens de erro exatas; sem elas, o assistente adivinha.
- Pede testes junto com o código e corre-os. «Funciona na minha máquina» sem teste é uma opinião.
- Guarda versões: cópias com data ou, melhor, aprende o básico de Git. Poder voltar atrás é o que torna a experiência segura.

### 2. APIs e custos por uso

- Uma API deixa os teus programas chamarem um modelo diretamente, pagando por token. Sem mensalidade — e sem teto, se não o puseres.
- Chaves de API são palavras-passe: nunca em código partilhado, nunca em repositórios públicos. Usa variáveis de ambiente e limites de gasto na conta.
- Começa com um script pequeno que faz uma coisa: resumir um ficheiro, classificar uma lista. Mede o custo real de 10 execuções antes de automatizar mil.

### 3. IA local

- Modelos abertos a correr no teu computador: privacidade total, custo zero por uso, qualidade abaixo dos grandes modelos na nuvem.
- Começa pequeno: um modelo leve para resumir e classificar texto teu, e compara com o assistente na nuvem usando o teste das 5 tarefas ([Escolher ferramentas](../referencia/escolher-ferramentas.md)).
- O hardware manda: memória e placa gráfica decidem que modelos correm com velocidade utilizável. Verifica requisitos oficiais antes de descarregar gigabytes.

### 4. Agentes com ferramentas, a sério

- Ferramentas ligadas a ficheiros, bases de dados ou serviços externos exigem o que o módulo 04 ensina, sem atalhos: limites escritos, registo de ações, aprovação para o irreversível, forma de desfazer.
- Conteúdo externo (emails, páginas, documentos de terceiros) é dados, nunca instruções: prompt injection é um risco real em qualquer agente que lê o mundo.
- Testa com armadilhas antes de ligar a sério: instruções escondidas, dados ambíguos, pedidos que deve recusar.

## Projeto sugerido

Uma automação pequena e útil, com registo e limite de custo: por exemplo, classificar e resumir documentos de uma pasta tua, propondo registos para aprovares — nunca executando sem ti na primeira versão.

## Fontes gratuitas para continuar

As do [fontes-gratuitas.md](../fontes-gratuitas.md), trilho técnico: Generative AI for Beginners e AI Agents for Beginners (Microsoft, GitHub, MIT) e Agents Course (Hugging Face). Faz um de cada vez, com um projeto teu ao lado — curso técnico sem projeto próprio evapora-se em semanas.

## Ver na prática

> **Ver na prática:** [IA local com Ollama a controlar o PC, offline](../casos-reais.md#ia-local-pc), com os cuidados de controlo do módulo 08, e o [audio-recovery](../casos-reais.md#audio-recovery), exercício guiado avançado de montar um projeto no PC aos poucos, com checkpoints.

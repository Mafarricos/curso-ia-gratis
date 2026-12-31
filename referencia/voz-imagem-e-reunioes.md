---
title: "Usar voz, fotografia e transcrição no dia a dia"
parent: "Referência"
nav_order: 6
---

# Usar voz, fotografia e transcrição no dia a dia

Falar em linguagem natural com a IA não obriga a escrever tudo no teclado. Quase todos os assistentes atuais são **multimodais** no telemóvel e no computador: aceitam voz ditada, fotografias, capturas de ecrã e ficheiros de áudio. Para muitas pessoas, é aqui que o bloqueio da «página em branco» desaparece.

## 1. Ditar em vez de escrever (quando não sabes por onde começar)

Escrever um pedido estruturado custa quando estás cansado ou com pressa; explicar o problema em voz alta durante 45 segundos é natural.

**O método «fala desarrumado → pede estrutura»:**
1. Usa o microfone do assistente (ou o ditado do teclado do telemóvel) e despeja o contexto como falarias com um colega — com hesitações e fora de ordem.
2. Termina a fala com esta frase:
   > «Organiza o que acabei de dizer num pedido claro, diz-me o que entendeste em 4 pontos e faz-me até 2 perguntas sobre o que falta antes de escreveres a versão final.»
3. Confere sobretudo **nomes próprios, valores e negações** («não quero» vs. «quero»): a transcrição automática falha exatamente aí.

## 2. Fotografias e capturas de ecrã úteis (e seguras)

Uma fotografia poupa dez minutos de descrição manual quando o problema é visual ou está em papel:

- **Quadros brancos e apontamentos à mão:** fotografar o esquema de uma reunião e pedir «passa isto para uma tabela de tarefas; onde a letra estiver ilegível, escreve `[ILEGÍVEL]` em vez de adivinhares».
- **Mensagens de erro e ecrãs técnicos:** captura só da janela do erro → «o que significa este erro e quais são os 3 passos mais seguros para despistar sem apagar dados?».
- **Manuais, rótulos e cartas noutra língua:** fotografar as instruções de um aparelho → «traduz para PT-PT e resume os cuidados de segurança».
- **Frigorífico ou despensa:** foto das prateleiras → lista do que há para cruzar com uma receita (confere sempre validades e quantidades reais).

**Três regras de privacidade antes de enviares uma imagem:**
1. **Recorta à volta:** em cima da secretária aparecem muitas vezes cartas com morada, cartões, ecrãs abertos ao fundo ou fotografias de outras pessoas.
2. **Tapa no papel antes de fotografar:** um pedaço de papel por cima do NIF, nome e código de barras é mais seguro do que «riscar» por cima no telemóvel com pincéis semitransparentes.
3. **Pessoas e menores:** não carregues fotografias identificáveis de terceiros (e muito menos de crianças) para assistentes na nuvem.

## 3. Transcrever reuniões e notas de voz

Transformar áudio em texto é uma das pontes mais produtivas para os fluxos do [módulo 03](../modulos/03-fluxos.md), mas exige duas disciplinas:

- **Consentimento primeiro (regra ética e legal):** nunca graves uma reunião, chamada ou consulta com outras pessoas sem todas saberem e concordarem explicitamente — e, em contexto de trabalho, sem respeitares a política da empresa. Se não podes gravar, grava **uma nota de voz tua de 2 minutos** logo a seguir à reunião, sozinho, a resumir decisões e prazos enquanto estão frescos. O efeito prático é quase o mesmo e o risco cai a zero.
- **Prompt seguro para limpar transcrições:**
  ```text
  Abaixo está uma transcrição automática (pode ter palavras trocadas pelo reconhecimento de voz).
  Extrai: 1) decisões tomadas, 2) tarefas com responsável e prazo apenas se ditos explicitamente,
  3) números, valores ou nomes que pareçam mal transcritos para eu confirmar, marcados com [CONFIRMAR ÁUDIO].
  Não inventes contexto que não esteja no texto.
  Transcrição: [COLAR]
  ```

## Erros típicos em voz e imagem

| O que corre mal | Causa | Como evitar |
|---|---|---|
| Leu `150 €` em vez de `1.500 €` num talão ou quadro | Reflexo, dobra do papel ou letra ambígua | Confere sempre totais e valores linha a linha contra o papel original ([módulo 06](../modulos/06-ficheiros-dados.md)) |
| Trocou «não avançar» por «avançar» na ata | Ruído de fundo na transcrição de voz | Relê todas as decisões críticas antes de partilhar a ata |
| Conversa por voz em tempo real deu resposta simpática mas superficial | O modo de voz privilegia respostas curtas e conversacionais | Usa a voz para pensar e recolher contexto; pede o documento ou tabela final por escrito na conversa |

---
title: "Casos reais: IA na prática"
nav_order: 5.5
---

# Casos reais: IA na prática

Casos reais do autor do curso, Carlos Correia: uns mostrados em vídeo no canal [@Carlos___Correia](https://www.youtube.com/@Carlos___Correia), outros publicados como projetos abertos no GitHub, como o LuzCerta e o audio-recovery abaixo. Servem para veres os módulos aplicados a problemas concretos — incluindo os limites de cada caso e quem fez o quê. Nenhum deles é uma promessa de resultado: são exemplos de método, não de rendimento.

<a id="vender-usados"></a>

## Vender usados parados com ajuda de um assistente

- **O que foi feito:** usar um assistente de IA para tratar do trabalho repetitivo de vender objetos usados que estavam parados em casa — organizar o que havia para vender, preparar anúncios e acompanhar o processo — até as vendas acontecerem.
- **Ilustra:** [módulo 04 — Assistentes e agentes](modulos/04-agentes.md) e [módulo 03 — Fluxos repetíveis](modulos/03-fluxos.md).
- **Limite e autoria:** caso do autor. Os cerca de 650 € do vídeo são usados parados transformados em vendas, não rendimento gerado pela IA nem um resultado replicável à vontade: dependem do que cada pessoa tem parado em casa e do mercado. O código de convite mencionado no vídeo já esgotou.
- **Vídeo:** [Muse/Neo a vender usados](https://youtu.be/p6ZFI8woYV8)

<a id="autocut"></a>

## AutoCut: uma app de IA local, do início

- **O que foi feito:** o início público do AutoCut, uma app de IA que corre localmente, mostrada na sua primeira versão.
- **Ilustra:** [módulo 03 — Fluxos repetíveis](modulos/03-fluxos.md), [módulo 05 — Apps sem saber programar](modulos/05-apps-sem-codigo.md) e o [trilho de criadores de conteúdo](trilhos/criadores-de-conteudo.md).
- **Limite e autoria:** projeto do autor, aqui apenas como registo do ponto de partida e da primeira versão pública. Não descreve o estado atual do projeto.
- **Vídeo:** [AutoCut, app de IA local](https://youtu.be/P9HaTa6Wpr8)

<a id="ia-local-pc"></a>

## IA local a controlar o PC, sem nuvem

- **O que foi feito:** correr um modelo local com Ollama, offline, e usá-lo para controlar tarefas no próprio computador, sem enviar os dados para um serviço externo.
- **Ilustra:** o [trilho técnico](trilhos/tecnico.md) e o [módulo 08 — Segurança, privacidade, custos e verificação](modulos/08-seguranca-custos.md).
- **Limite e autoria:** caso do autor. Local não significa automaticamente seguro: um modelo a controlar o PC precisa dos mesmos limites, aprovações e registo que qualquer agente (módulos 04 e 08), e modelos locais pequenos erram mais do que os grandes da nuvem.
- **Vídeo:** [IA local a controlar o PC](https://youtu.be/oN-qnRzbj_I)

## Auditar segurança com ajuda de IA

Dois casos do mesmo método em pontos diferentes de maturidade: primeiro o despiste básico e cru, depois a ferramenta mais polida. Nos dois, a IA ajuda a investigar — a decisão e a responsabilidade continuam a ser de quem audita.

<a id="goodcloud"></a>

### GoodCloud em routers GL.iNet: despistar o que não devia estar lá

- **O que foi feito:** um script/ferramenta feito com ajuda de IA para despistar processos anormais e ligações suspeitas num router GL.iNet, a propósito do serviço GoodCloud. É um caso mais básico e cru que o BadBox abaixo: mostra o despiste antes da ferramenta polida.
- **Ilustra:** [módulo 08 — Segurança, privacidade, custos e verificação](modulos/08-seguranca-custos.md).
- **Aviso:** no vídeo há acesso SSH como root através de um agente. Isto é auditoria avançada e arriscada — **não é receita para iniciante nem para copiar**. Um agente com acesso root pode partir o aparelho ou abrir buracos novos; é exatamente o tipo de limite que o [módulo 04 — Assistentes e agentes](modulos/04-agentes.md) ensina a pôr antes de delegar.
- **Limite e autoria:** ferramenta do autor, com código **não publicado nem disponibilizado**; este curso não promete acesso ao script. E a recomendação principal para quem tem um router destes continua a ser a simples: atualizar o firmware e seguir a orientação oficial do fabricante.
- **Vídeo:** [O Perigo Escondido no GoodCloud dos Routers GL.iNet](https://youtu.be/ftQV_qXPJyo)

<a id="badbox"></a>

### BadBox: auditar uma TV box contra malware

- **O que foi feito:** uma ferramenta de auditoria anti-malware para Android TV/Google TV, para detetar sinais de infeções conhecidas em boxes e ajudar a decidir o que fazer com o aparelho.
- **Ilustra:** [módulo 05 — Apps sem saber programar](modulos/05-apps-sem-codigo.md), [módulo 08 — Segurança, privacidade, custos e verificação](modulos/08-seguranca-custos.md) e o [menu de projetos](projetos/menu-de-projetos.md).
- **Limite e autoria:** projeto do autor, público e aberto: [repositório badbox-tv-audit](https://github.com/Mafarricos/badbox-tv-audit). Auditar não é o mesmo que garantir que um aparelho está limpo; lê as limitações no repositório antes de confiares num resultado.
- **Vídeo:** [BadBox anti-malware](https://youtu.be/MTn_WrXzEeA)

<a id="cleanyourtv"></a>

## CleanYourTV: executar o projeto de outra pessoa com ajuda de IA

- **O que foi feito:** demonstrar e executar o CleanYourTV, que limpa o excesso de aplicações e publicidade de uma Android TV/Google TV, seguindo o projeto com ajuda de um assistente de IA.
- **Ilustra:** [módulo 05 — Apps sem saber programar](modulos/05-apps-sem-codigo.md) — neste caso, executar e verificar o trabalho de terceiros em vez de construir do zero.
- **Limite e autoria:** o CleanYourTV **não é do autor deste curso**: é um projeto open-source de [Gathin23](https://github.com/Gathin23/cleanyourtv), aqui demonstrado e executado com ajuda de IA. Crédito e código são do autor original; confirma sempre a origem antes de executares ferramentas deste tipo no teu aparelho.
- **Vídeo:** [CleanYourTV](https://youtu.be/-Xe5admIFG0)

<a id="mecool"></a>

## Malware em boxes Mecool: um alerta de segurança real

- **O que foi feito:** um alerta sobre malware encontrado em boxes de TV Mecool e o que isso significa para quem tem um aparelho destes ligado à rede de casa.
- **Ilustra:** [módulo 08 — Segurança, privacidade, custos e verificação](modulos/08-seguranca-custos.md).
- **Limite e autoria:** isto é um alerta de segurança real, não um caso de construir com IA. A lição do módulo é a inversa: aparelhos baratos e sem atualizações são uma superfície de risco, e a verificação começa antes da compra.
- **Vídeo:** [Malware nas boxes Mecool](https://youtu.be/cTIbeyCmQB4)

<a id="luzcerta"></a>

## LuzCerta: comparar energia sem fazer contas à mão

- **O que foi feito:** uma app Android que lê os dados da fatura e compara o custo em vários comercializadores, para decidir com números e não com publicidade. O cálculo é determinístico e corrige a matemática do LLM, com guardrails nos conselhos.
- **Ilustra:** [módulo 05 — Apps sem saber programar](modulos/05-apps-sem-codigo.md) (construir a app), [módulo 06 — Ficheiros e dados](modulos/06-ficheiros-dados.md) (fatura e XLSX como dados, anonimizar antes de partilhar, reconciliar totais) e [módulo 08 — Segurança, privacidade, custos e verificação](modulos/08-seguranca-custos.md) (a fatura tem dados pessoais e não deve sair do telemóvel).
- **Limite e autoria:** projeto do autor, feito com ajuda de IA, público e aberto: [repositório LuzCerta](https://github.com/Mafarricos/LuzCerta). Preços e tarifas mudam; confirma sempre na fonte oficial antes de trocar de contrato. Não é aconselhamento financeiro.
- **Projeto para repetir:** compilar, instalar, alterar um texto ou um comercializador com fonte citada e recompilar; boas primeiras tarefas no repositório, como testes de cálculo com fatura fictícia.

<a id="audio-recovery"></a>

## Recuperar áudio com IA local, peça a peça

- **O que foi feito:** uma ferramenta Windows/Python que junta peças de IA local para limpar e recuperar gravações degradadas, sem enviar a voz para a cloud.
- **Ilustra:** o [trilho técnico](trilhos/tecnico.md) como exercício guiado avançado de montar o projeto no PC aos poucos. Pré-requisitos: PC Windows, Python instalado, espaço em disco para modelos e paciência para dependências; GPU NVIDIA/CUDA ajuda nas etapas avançadas, mas não é obrigatória para o primeiro checkpoint.
- **Checkpoints:** 1) ambiente Python a correr e testes a passar; 2) clipes sintéticos com falha simulada recuperados com DSP/RMS e medidos; 3) ler o código com o agente e explicar FFT/VAD/RMS; 4) só depois explorar Silero e RVC com a própria voz.
- **Limite e autoria:** funcionalidade isolada do autor, pública e aberta: [repositório audio-recovery](https://github.com/Mafarricos/audio-recovery). Modelos de voz têm licenças e termos próprios; lê-os antes de usar ou partilhar resultados. Nunca clones nem uses a voz de outra pessoa sem autorização dela.

## Uma nota de honestidade

Nem tudo o que aparece no canal foi feito com IA. O vídeo do Flight Wall Mini, por exemplo, mostra o produto oficial e não uma personalização do autor — por isso não entra nesta página como caso. Quando um caso for de outra pessoa, ou não tiver sido feito com IA, dizemos isso aqui, como no CleanYourTV acima.

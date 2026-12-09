# Roteiro 1 — A FFT na FPGA

**Objetivo:** calcular a FFT de um sinal na FPGA da DE1-SoC, ler o espectro e conferir o
resultado do hardware contra a referência calculada no computador.

**Tempo:** cerca de 40 minutos.
**Você precisa de:** um computador do laboratório com a placa ligada pelo USB. Nenhum
instrumento.

---

## O que acontece por baixo

Quando você clica em **Calcular FFT na FPGA**, o aplicativo envia as amostras pela rede ao
servidor que roda no processador ARM da placa. O servidor escreve as amostras na memória
da FPGA, dispara o bloco da FFT e devolve o espectro. O bloco é o núcleo de FFT da Intel:

- calcula a FFT de **1024 pontos**. Um sinal maior é dividido em pedaços de 1024 e
  combinado no computador ("quatro passos"): uma FFT de 8192 pontos usa 8 FFTs da placa;
- trabalha em **ponto fixo Q15.8** (inteiros de 24 bits, 8 deles depois da vírgula) com
  **ponto flutuante em bloco**: todas as amostras de um quadro dividem o mesmo expoente.

Por isso o aplicativo **normaliza** a entrada: multiplica o sinal por um fator que o leva
perto do valor máximo do formato, calcula a FFT e divide o resultado pelo mesmo fator.
Assim, o sinal usa todos os bits disponíveis.

Duas contas que você vai usar:

- a raia de índice *k* corresponde à frequência **f = k · fs / N**;
- num sinal real, o espectro é simétrico: a raia *k* e a raia *N − k* têm a mesma
  magnitude. Só a metade de 0 a fs/2 traz informação nova.

---

## Etapa 1 — Abrir o aplicativo e achar a placa

**Faça:** abra o menu do sistema e clique em **Morphe**.

**Confira:**
- a placa ao lado do seu computador aparece com a bolinha **verde** e o texto
  **"você está aqui"**;
- a linha verde embaixo diz qual placa foi escolhida.

![Tela inicial](img/01_tela_inicial.png)

Se a placa aparecer em vermelho ("a FPGA não foi preparada"), clique em
**Gravar a FPGA (USB)** e espere a bolinha ficar verde. Se nenhuma placa aparecer, veja
"Problemas comuns" no [Manual de uso](../MANUAL-DE-USO.md).

---

## Etapa 2 — A FFT de uma senoide

**Faça:**
1. Clique em **FFT (1 sinal → FPGA)**.
2. Em **Sinal x[n]**, escolha **Tipo: Senóide**, com **N = 1024**, **A = 1**,
   **f = 62,5 Hz** e **fs = 1000 Hz**. Clique em **Gerar**.
3. Deixe marcado **Normalizar entrada** e clique em **Calcular FFT na FPGA**.

**Confira:**
- |X[k]| tem **dois picos**, um em *k* = 64 e outro em *k* = 1024 − 64 = 960;
- 64 = 62,5 · 1024 / 1000: a frequência caiu **exatamente** sobre uma raia.

**Faça de novo** com **f = 50 Hz**.

**Confira:** agora 50 · 1024 / 1000 = 51,2 não é inteiro. O pico se espalha pelas raias
vizinhas: é o **vazamento espectral**. Anote a altura do pico nos dois casos.

---

## Etapa 3 — A FFT de um arquivo de áudio

**Faça:**
1. Em **Tipo**, escolha **Arquivo** e clique em **Escolher arquivo…**.
2. Abra `exemplos/sinais/duas_senoides_8k.wav`, que está na pasta do Morphe (no
   laboratório, `/opt/morphe/exemplos/sinais/`). É 1 s de áudio a 8 kHz com um tom de
   300 Hz e outro de 3 kHz.
3. Clique em **Gerar** e depois em **Calcular FFT na FPGA**.

**Confira:**
- a barra de status, embaixo, diz **"FFT com 8192 pontos em quatro passos: 8 FFTs de 1024
  na FPGA"**. O arquivo tem 8000 amostras, completadas com zeros até 8192;
- os picos ficam em *k* ≈ 307 (300 Hz) e *k* ≈ 3072 (3 kHz), e nos simétricos;
- o pico de 300 Hz é mais alto que o de 3 kHz, porque a amplitude do tom de 300 Hz é
  maior (0,5 contra 0,3).

![FFT do arquivo .wav](img/08_fft_wav.png)

---

## Etapa 4 — Comparar a placa com o computador

**Faça:**
1. Na janela da FFT, clique em **Salvar tudo (x, X) em 1 arquivo .mrph** e salve na sua
   pasta.
2. Na tela inicial, clique em **Comparar .mrph (FPGA) × NumPy**.
3. Clique em **Abrir bundle .mrph…** e abra o arquivo que você salvou.

**Confira:**
- o gráfico do meio sobrepõe a FFT da placa (verde) e a do NumPy (tracejado vermelho);
- em **Métricas**, a **SNR** fica acima de **90 dB**. No teste do laboratório deu
  95,99 dB.

![Comparador](img/10_comparador.png)

A SNR aqui é a razão entre a energia do espectro e a energia do erro (FPGA − NumPy). Cada
6 dB equivalem, aproximadamente, a 1 bit de precisão.

---

## Etapa 5 — Voltar ao tempo pela IFFT (versão completa)

A versão só com ADC e FFT não tem a IFFT; nela, pule esta etapa.

**Faça:** na janela da FFT, com o espectro da Etapa 3 calculado, clique em
**IFFT na FPGA (voltar ao tempo)**.

**Confira:** o x[n] reconstruído coincide com o original. A placa usou o mesmo bloco da
FFT, no modo inverso.

![IFFT](img/09_ifft.png)

---

## Para entregar

1. **Vazamento.** Com N = 1024 e fs = 1000 Hz, quais frequências caem exatamente sobre
   uma raia? Mostre a FFT de uma delas e a de uma frequência que não cai.
2. **Normalização.** Repita a Etapa 4 com **Normalizar entrada** desmarcado e um sinal de
   amplitude 0,01. Anote a SNR nos dois casos e explique a diferença usando o formato
   Q15.8.
3. **Resolução.** Qual é a distância em Hz entre duas raias na Etapa 3? E se o arquivo
   fosse cortado em 1024 amostras?

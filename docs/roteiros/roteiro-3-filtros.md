# Roteiro 3 — Filtros FIR e IIR na FPGA

> Este roteiro usa a **versão completa** do Morphe, que tem os blocos de convolução, FIR
> e IIR. A versão só com ADC e FFT não tem as janelas de filtro.

**Objetivo:** projetar um filtro FIR e um IIR para a mesma especificação, aplicar os dois
na FPGA a um sinal de áudio e comparar o custo, a fase e a precisão de cada um.

**Tempo:** cerca de 60 minutos.
**Você precisa de:** a placa ligada ao seu computador, com a versão completa. Nenhum
instrumento.

---

## O que acontece por baixo

- **FIR:** a FPGA calcula a convolução y = x ∗ h com x e h de até **1024 amostras**, em
  ponto fixo **Q15.16** (inteiros de 32 bits, 16 deles depois da vírgula). A soma é feita
  em 64 bits e arredondada uma vez só, na saída: o erro é de no máximo **0,5 LSB**.
- **IIR:** a FPGA executa uma **cascata de seções de segunda ordem** (até 16 seções), na
  forma direta I, também em Q15.16. A saída é **igual bit a bit** a um modelo em ponto
  fixo calculado no computador, e por isso a janela pode dizer se a placa acertou cada
  amostra.
- Sinais maiores que 1024 amostras são processados em blocos: o FIR por sobreposição e
  soma, o IIR passando o estado do filtro de um bloco ao seguinte.

O sinal de teste é `exemplos/sinais/duas_senoides_8k.wav` (no laboratório,
`/opt/morphe/exemplos/sinais/`): 1 s a 8 kHz, com um tom de **300 Hz** e outro de
**3 kHz**. A tarefa é **manter o 300 Hz e eliminar o 3 kHz**.

**Especificação:** passa-baixas, fs = 8000 Hz, banda passante até **1000 Hz** com
ondulação de 1 dB, banda de rejeição a partir de **1500 Hz** com atenuação de **40 dB**.

---

## Etapa 1 — Projetar o FIR

**Faça:**
1. Abra o Morphe e clique em **Filtro FIR (FPGA)**.
2. Em **Coeficientes do filtro h[n]**, clique em **Projetar filtro…**.
3. Escolha **Modo de projeto: Por especificação** e **Tipo de filtro: Passa-baixa**.
4. Preencha **fs = 8000**, **fp = 1000**, **Δf transição = 500**, **δp = 1** e
   **δs = 40**. Clique em **Recalcular projeto**.

**Confira:**
- em **Resumo**: a janela escolhida e o número de coeficientes (**N taps**). Anote os
  dois;
- a resposta em frequência fica abaixo da linha pontilhada de 40 dB depois de 1500 Hz,
  tanto com os coeficientes em ponto flutuante quanto com eles quantizados em Q15.16;
- a fase é uma **reta**: o atraso de grupo é constante, (N − 1)/2 amostras.

![Projetista FIR](img/05_fir_projetista.png)

**Faça:** clique em **Aplicar a janela FIR**.

---

## Etapa 2 — Aplicar o FIR na placa

**Faça:**
1. Na janela do FIR, clique em **Carregar x[n] de arquivo…** e abra
   `duas_senoides_8k.wav`.
2. Clique em **Aplicar FIR (FPGA)**.

**Confira:**
- a barra de status diz quantos blocos foram processados;
- em y[n], **o tom de 3 kHz sumiu**: sobra uma senoide lenta, a de 300 Hz.

![Janela FIR](img/04_fir.png)

**Faça:** clique em **Salvar bundle (.mrph)…** e guarde o arquivo.

---

## Etapa 3 — Projetar o IIR

**Faça:**
1. Volte à tela inicial e clique em **Filtro IIR (FPGA)**.
2. Clique em **Projetar filtro IIR…**.
3. Escolha **Aproximação: Butterworth** e **Tipo: Passa-baixa**.
4. Preencha **fp passante = 1000**, **fs rejeição = 1500**, **δp = 1**, **δs = 40** e
   **Fs amostragem = 8000**. Clique em **Recalcular projeto**.

**Confira:**
- em **Resumo**: a **ordem** do filtro e o número de seções de segunda ordem. Anote;
- no mapa de **polos e zeros**, os polos depois da quantização (cruzes vermelhas) ficam
  dentro do círculo unitário. Se algum saísse, o filtro ficaria instável na placa;
- a fase **não** é uma reta.

![Projetista IIR](img/07_iir_projetista.png)

**Faça:** clique em **Aplicar à janela IIR**.

---

## Etapa 4 — Aplicar o IIR na placa

**Faça:**
1. Na janela do IIR, clique em **Carregar x[n] de arquivo…** e abra
   `duas_senoides_8k.wav`.
2. Clique em **Aplicar IIR (FPGA)**.

**Confira:**
- a barra de status diz se a placa bateu **bit a bit** com o modelo em ponto fixo;
- o tom de 3 kHz sumiu também aqui.

![Janela IIR](img/06_iir.png)

**Faça de novo** a Etapa 3 com **Chebyshev I** e com **Elíptica**, sem mudar a
especificação. Anote a ordem de cada uma.

---

## Para entregar

1. **Custo.** Uma tabela com o número de coeficientes do FIR e a ordem do IIR
   (Butterworth, Chebyshev I e Elíptica) para a mesma especificação. Quantas
   multiplicações por amostra cada um faz?
2. **Fase.** Por que a fase do FIR é uma reta e a do IIR não? Em que aplicação isso
   importa?
3. **Precisão.** O FIR tem erro de até 0,5 LSB e o IIR é igual bit a bit ao modelo.
   Explique por que o IIR exige um modelo bit a bit, e não "parecido": o que acontece com
   um erro de 1 LSB numa realimentação?
4. **Estabilidade.** Projete um IIR com banda de transição bem estreita (por exemplo, de
   1000 a 1020 Hz). O que acontece com os polos depois da quantização?

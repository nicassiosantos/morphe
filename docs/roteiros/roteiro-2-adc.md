# Roteiro 2 — Capturar um sinal real pelo ADC

**Objetivo:** ligar um gerador de funções ao conversor analógico-digital (ADC) da
DE1-SoC, capturar o sinal, medir a qualidade da conversão e calcular o espectro na FPGA.

**Tempo:** cerca de 50 minutos.
**Você precisa de:** a placa ligada ao seu computador, um **gerador de funções** com
saída de offset DC, um **osciloscópio** para conferir o sinal antes de ligar e dois fios
com ponta para o conector J15.

---

## Cuidado antes de ligar

O ADC da placa é o **LTC2308**: 12 bits, 8 canais, no conector **J15** (2×5 pinos, pino 1
no furo quadrado).

| pino | sinal | pino | sinal |
|---|---|---|---|
| 1 | **5 V — não ligar!** | 2 | CH0 |
| 3 | CH1 | 4 | CH2 |
| 5 | CH3 | 6 | CH4 |
| 7 | CH5 | 8 | CH6 |
| 9 | CH7 | 10 | **GND** |

- cada canal aceita de **0 a 4,096 V**. **Tensão negativa pode danificar o conversor**;
- por isso o gerador precisa de **offset DC de cerca de 2 V** e no máximo **4 Vpp**:
  a senoide fica entre 0 e 4 V;
- **confira no osciloscópio** antes de ligar à placa;
- não há filtro antialiasing: tudo o que estiver acima de fs/2 volta como alias.

**Faça:** ajuste o gerador para uma senoide de **1 kHz**, **2 Vpp**, **offset de 2 V**.
Confira no osciloscópio. Ligue a saída ao **pino 2 (CH0)** e o terra ao **pino 10**.

---

## Etapa 1 — Voltímetro

**Faça:**
1. Abra o Morphe e clique em **Aquisição (ADC da placa)**.
2. Em **Entrada**, deixe **Modo: Simples (0 a 4,096 V)** e **Canal: CH0**.
3. Em **Voltímetro**, clique em **Ler tensão**.

**Confira:** a leitura fica perto de **2 V**, a média do sinal (o offset do gerador).

---

## Etapa 2 — Capturar

**Faça:**
1. Em **Captura**, coloque **fs = 10000 Hz**, **Como: Número de amostras**,
   **Amostras: 2048**.
2. Clique em **Capturar**.

**Confira:**
- o gráfico mostra cerca de 0,2 s de senoide;
- em **Medidas da captura**: **nível DC** ≈ 2 V, **pico a pico** ≈ 2 V e
  **freq. do pico** ≈ 1000 Hz;
- anote a **SINAD** e o **ENOB** (número efetivo de bits). No teste do laboratório, com o
  gerador da bancada, o ENOB ficou em torno de **9 bits**. O conversor promete cerca de
  12; o ruído do gerador e da fiação entra na conta.

![Janela Aquisição](img/12_aquisicao_adc.png)

A fs real aparece embaixo do campo: ela é **50 MHz ÷ D**, com D inteiro. Nem toda fs que
você digitar é exata.

---

## Etapa 3 — O espectro da captura, na FPGA

**Faça:**
1. Volte à tela inicial e abra **FFT (1 sinal → FPGA)**.
2. Em **Tipo**, escolha **Captura do ADC**. O sinal da Etapa 2 aparece no gráfico.
3. Clique em **Calcular FFT na FPGA**.

**Confira:**
- há um pico grande em *k* = 0: é o **nível DC** de 2 V;
- o pico da senoide fica em f = 1000 Hz, ou seja, em *k* = 1000 · N / fs.

**Na versão completa** existe também o **Analisador espectral (ADC → FFT na FPGA)**, que
repete captura e FFT continuamente, em volts de pico, com opção de tirar o nível DC e de
escolher a janela (Hann, Blackman-Harris, Flat-top ou Retangular).

---

## Etapa 4 — Aliasing

**Faça:** mantenha **fs = 10000 Hz** e mude o gerador para **9 kHz**. Capture de novo e
leia a **freq. do pico**.

**Confira:** a frequência medida é **1 kHz**, e não 9 kHz. Como 9 kHz está acima de
fs/2 = 5 kHz, o tom aparece em fs − f = 10 − 9 = 1 kHz.

---

## Para entregar

1. A tabela da Etapa 2 (nível DC, pico a pico, frequência, SINAD e ENOB) e a frequência
   do gerador.
2. **Aliasing:** com fs = 10 kHz, preveja a frequência medida para tons de 4, 6, 11 e
   14 kHz. Meça e compare.
3. **ENOB e amplitude:** repita a Etapa 2 com 0,5 Vpp e com 3,5 Vpp. O ENOB muda? Por quê?
4. **Salvar:** em **Salvar captura (.csv, .npy, .wav)…**, salve uma captura e abra-a no
   Python ou no MATLAB.

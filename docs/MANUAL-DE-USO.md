# Manual de uso do Morphe

Este manual é para quem **usa** a plataforma: alunos, monitores e professores da
disciplina de Processamento Digital de Sinais. Como a plataforma funciona por dentro e
como mantê-la estão no documento **Como o Morphe funciona** (`docs/como-funciona/como-funciona.pdf`) e, para a versão completa, no manual do sistema (ramo `estagio/v1.1-1024pontos`, `docs/manual/manual.pdf`).

---

## 1. O que é o Morphe

O Morphe executa operações de PDS na **FPGA** de uma placa **DE1-SoC** e mostra o
resultado ao lado da mesma conta feita no computador, com o erro medido. Você escolhe o
sinal e a operação no aplicativo; a placa faz a conta em hardware, em ponto fixo, e
devolve o resultado.

```
 computador (aplicativo)  ──rede──►  processador ARM da placa  ──►  FPGA (blocos de PDS)
         ▲                                (morphe_server)                    │
         └────────────────────────── resultado ◄──────────────────────────────┘
```

Existem duas versões, cada uma num ramo do repositório:

| versão | blocos na FPGA | quem usa |
|---|---|---|
| **completa** (`estagio/v1.1-1024pontos`) | convolução, FIR, IIR, FFT, IFFT, ADC e codec de áudio | professores, monitores, turmas futuras |
| **ADC e FFT** (`estagio/adc-fft`) | ADC e FFT | a turma de PDS de 2026.2 |

O aplicativo mostra só as janelas que a placa sabe executar.

---

## 2. Abrir

Nos computadores do laboratório o Morphe já está instalado. Abra o menu do sistema e
clique em **Morphe**. Ao abrir, o aplicativo:

1. grava a FPGA da placa ligada pelo USB a este computador, se ela ainda não estiver
   gravada;
2. procura as placas na rede, pelo nome, sem você digitar endereço;
3. escolhe a placa livre mais próxima e conecta.

![Tela inicial](roteiros/img/01_tela_inicial.png)

Na lista **Placas do laboratório**:

| cor | significa | o que fazer |
|---|---|---|
| verde | livre e pronta; "você está aqui" marca a placa ligada a este computador | nada: use |
| laranja | ocupada: outra pessoa está executando uma operação | espere ou use outra placa. Não dá erro: a sua operação entra na fila |
| vermelha | ligada, mas **a FPGA não foi preparada** | clique em **Gravar a FPGA (USB)** |
| cinza | sem resposta: desligada, fora da rede ou com servidor antigo | confira se a placa está ligada e com o cabo de rede |

Os botões **Usar** trocam de placa, e **Procurar de novo** refaz a busca. Em
**Conexão manual** você pode digitar um endereço e uma porta, o que só é preciso numa
rede onde a busca automática não funciona.

---

## 3. As janelas

| janela | o que faz | versão |
|---|---|---|
| **Gerador de Sinais** | gera impulso, senoide, exponencial ou retangular, desloca e inverte no tempo, e salva em `.mrph` | as duas |
| **Aquisição (ADC da placa)** | voltímetro, captura de N amostras, gravação por um tempo e modo ao vivo; mede nível DC, pico a pico, frequência, SINAD e ENOB; salva em `.csv`, `.npy` ou `.wav` | as duas |
| **FFT** | FFT na FPGA de um sinal gerado, de um arquivo ou da última captura do ADC; magnitude e fase; IFFT de volta ao tempo (na completa) | as duas |
| **Comparador** | abre um `.mrph` salvo por qualquer janela e compara FPGA × NumPy: erro máximo, erro RMS, SNR | as duas |
| **Analisador espectral** | captura do ADC e FFT na FPGA continuamente, em volts de pico, com escolha de janela | completa |
| **Convolução** | convolução de dois sinais na FPGA | completa |
| **Filtro FIR** e **Projetar filtro FIR** | projeto por especificação (o programa escolhe a janela e o número de coeficientes) e aplicação na FPGA | completa |
| **Filtro IIR** e **Projetar filtro IIR** | Butterworth, Chebyshev I e II e elíptico, em seções de segunda ordem; aplicação na FPGA, conferida bit a bit | completa |
| **IFFT** | IFFT na FPGA de um espectro salvo em arquivo | completa |
| **Áudio** | captura do microfone e reprodução pelo codec da placa; filtragem IIR ao vivo | completa |

Todas as janelas de operação seguem o mesmo fluxo: **escolher o sinal → executar na
FPGA → ver o resultado ao lado da referência**. O botão **Salvar … (.mrph)** guarda
entrada, resultado e parâmetros num arquivo só, que o Comparador abre depois.

### Sinais de entrada

Em toda janela, o campo **Tipo** aceita:

- **um sinal gerado** (impulso, senoide, exponencial, retangular);
- **Arquivo**: `.wav`, `.csv`, `.txt` ou `.npy`. Há sinais prontos em
  `exemplos/sinais/` (no laboratório, `/opt/morphe/exemplos/sinais/`);
- **Captura do ADC**: a última captura feita na janela Aquisição.

### Tamanhos e formatos

O hardware processa **1024 amostras por vez**. Sinais maiores são divididos em blocos
automaticamente, e o resultado é o mesmo de uma operação só. Os formatos numéricos são:

| bloco | formato | precisão medida contra o computador |
|---|---|---|
| convolução e FIR | Q15.16 (32 bits) | erro máximo de 0,5 LSB |
| IIR | Q15.16, acumulador de 72 bits | igual bit a bit ao modelo em ponto fixo |
| FFT e IFFT | Q15.8 com ponto flutuante em bloco | relação sinal-erro de cerca de 93 dB |
| ADC | 12 bits, 0 a 4,096 V | ENOB de cerca de 9 bits com o gerador da bancada |

---

## 4. Roteiros de prática

| roteiro | assunto | versão |
|---|---|---|
| [Roteiro 1 — A FFT na FPGA](roteiros/roteiro-1-fft.md) | espectro, vazamento, comparação com o NumPy, IFFT | as duas |
| [Roteiro 2 — Capturar um sinal real pelo ADC](roteiros/roteiro-2-adc.md) | ligação do gerador, captura, ENOB, aliasing | as duas |
| Roteiro 3 — Filtros FIR e IIR na FPGA (no ramo `estagio/v1.1-1024pontos`, `docs/roteiros/`) | projeto por especificação, custo, fase, precisão | completa |

Para quem quer **criar um bloco próprio** em Verilog e ligá-lo à plataforma, há o roteiro
do somador (ramo `estagio/modulo-soma-adc-fft`) e o da convolução
(`estagio/modulo-conv`).

---

## 5. Problemas comuns

As mensagens abaixo foram provocadas de propósito numa placa do laboratório, em
08/12/2026, para conferir o que cada uma quer dizer.

| o que aparece | causa provável | o que fazer |
|---|---|---|
| placa **vermelha**: "ligada, mas a FPGA não foi preparada" | a placa foi ligada e ninguém gravou a FPGA | **Gravar a FPGA (USB)** no computador ligado a ela |
| placa **cinza**: "sem resposta: desligada, fora da rede, ou com servidor antigo" | placa desligada, sem cabo de rede, **ou servidor parado** | confira a placa; se ela estiver ligada e na rede, peça ao monitor para reiniciar o servidor |
| "Erro na FFT: [Errno 111] Connection refused" | a placa responde na rede, mas nada atende na porta: servidor parado ou **porta errada** na Conexão manual | o Morphe usa a porta **5000**; se a porta estiver certa, o servidor está parado |
| "Erro na FFT: [Errno 113] No route to host" | nenhuma máquina nesse endereço | volte à busca automática (**Procurar de novo**) |
| "CONV: timeout", com a FFT funcionando | o bitstream na FPGA é de outra versão (por exemplo, o da adc-fft com o servidor da completa) | grave a FPGA com a versão certa (`./morphe-up.sh --board <placa>`) |
| placa **laranja** e a operação demora | outra pessoa está usando a placa | espere: a operação está na fila e volta certa |
| "o bitstream na FPGA (sysid …) não é o deste servidor" | o servidor e o bitstream são de versões diferentes | `./morphe-up.sh --board <placa> --deploy` com o ramo certo |

**Depois de testar um módulo próprio** (roteiro do somador), devolva a placa à versão da
turma, ou ela deixa de atender o ADC para os outros:

```bash
cd /opt/morphe
./morphe-up.sh --board <nome da placa> --deploy
```

---

## 6. Para monitores e professores

| tarefa | como | detalhes |
|---|---|---|
| preparar uma placa | `./morphe-up.sh --board <nome>` | `PREPARACAO.md` |
| instalar num computador | `sudo ./instala-quartus.sh` e `sudo ./instala-morphe.sh` | `PREPARACAO.md` |
| atualizar todos os computadores | `./atualizar-lab.sh` na estação; `--status` só mostra a versão de cada um | `PREPARACAO.md` |
| trocar a versão dos computadores | `./atualizar-lab.sh --ramo estagio/adc-fft` | idem |
| ver o que cada placa está fazendo | `python3 Python/ferramentas/estado_placas.py` | `PREPARACAO.md` |
| pôr uma placa nova em serviço | gravar o cartão, declarar no `placas.conf` | `docs/NOVA-PLACA.md` |
| conferir os blocos contra a placa | `python3 ferramentas/testa_blocos.py --placa <ip>` (de dentro de `Python/`) | `docs/PRECISAO-NUMERICA.md` |

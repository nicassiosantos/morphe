# Morphe

**Processamento Digital de Sinais em hardware, para a sala de aula.** O Morphe executa
convolução, filtros FIR e IIR, FFT e IFFT na FPGA de uma placa **DE1-SoC**, captura sinais
reais pelo ADC e pelo codec de áudio da placa, e mostra cada resultado do hardware ao
lado da mesma conta feita no computador, com o erro medido.

<p align="center">
  <img src="docs/roteiros/img/01_tela_inicial.png" width="46%" alt="Tela inicial: as placas do laboratório">
  &nbsp;
  <img src="docs/roteiros/img/10_comparador.png" width="50%" alt="Comparador: FFT da placa contra o NumPy">
</p>

O aluno abre o aplicativo, escolhe o sinal e a operação e vê o resultado. Ele não precisa
saber o endereço da placa, gravar a FPGA à mão nem abrir uma sessão remota: o aplicativo
grava a FPGA da placa ligada ao computador, acha as placas na rede pelo nome e escolhe a
que está livre.

> Trabalho de conclusão de curso de **Carlos Valadão** (UEFS), evoluído no estágio de
> **Antonio Nicassio Santos Lima** no Laboratório de Processamento de Sinais (LABPS) da
> UEFS, sob supervisão do **Prof. Armando S. Sanca**. Licença GPL v3 (`LICENSE`,
> `NOTICE.md`).

---

## Começar

| você é | o que fazer | onde ler |
|---|---|---|
| **aluno** | menu do sistema → **Morphe**. O aplicativo grava a placa e conecta sozinho | [Manual de uso](docs/MANUAL-DE-USO.md) e [roteiros](#roteiros-de-prática) |
| **monitor ou professor** | preparar uma placa: `./morphe-up.sh --board <nome>`; instalar ou atualizar os computadores: `instala-morphe.sh`, `atualizar-lab.sh` | [`PREPARACAO.md`](PREPARACAO.md) |
| **quem vai estender a plataforma** | ler o manual do sistema e seguir um roteiro de módulo | [`docs/manual/manual.pdf`](docs/manual/manual.pdf) |

Numa máquina com o Morphe em `/opt/morphe`, a partir da pasta do repositório:

```bash
./morphe-up.sh --board de1soc-02     # grava a FPGA, sobe o servidor e confere (morphe_ping 4/4)
cd Python && python3 morphe_app.py   # abre o aplicativo, já conectado
```

O `--board` é o nome da placa no `placas.conf` e no prompt do console serial
(`root@de1soc-02`). A placa 1 se chama `de1soclinux`, o nome de fábrica. O endereço IP
vem sozinho da rede.

---

## O que roda na placa

| bloco | formato | o que faz | precisão medida contra o computador |
|---|---|---|---|
| **Convolução** | Q15.16 | x ∗ h com até 1024 amostras cada; soma em 64 bits e um arredondamento só | erro ≤ 0,5 LSB |
| **FIR** | Q15.16 | segunda instância da convolução, com o projetista por especificação | erro ≤ 0,5 LSB |
| **IIR** | Q15.16, acumulador de 72 bits | cascata de até 16 seções de segunda ordem, forma direta I, estado preservado entre blocos | **igual bit a bit** ao modelo em ponto fixo |
| **FFT / IFFT** | Q15.8 com ponto flutuante em bloco | núcleo de FFT da Intel, 1024 pontos, radix-4 | relação sinal-erro de ~93 dB |
| **ADC** | 12 bits, 0 a 4,096 V | controlador próprio do LTC2308, fs de 1 a 200 kHz, até 32 768 amostras ou contínua | ENOB de 9,0 bits com o gerador da bancada |
| **Codec de áudio** | 16 bits, 48,8 kHz | captura do microfone, reprodução e filtragem IIR ao vivo | saída igual bit a bit ao modelo |

Sinais maiores que o hardware são divididos automaticamente: convolução e FIR por
sobreposição e soma, IIR passando o estado de um bloco ao outro, FFT de 1024·M pontos pelo
algoritmo de quatro passos.

### Medidas na placa (08/12/2026)

Tempo de ida e volta (computador → placa → computador), média de 20 repetições:

| operação | caso | tempo | resultado |
|---|---|---|---|
| FFT | 1024 pontos | 29,3 ms | 92,7 a 93,3 dB contra o NumPy |
| IFFT | 1024 pontos | 31,1 ms | 92,7 a 93,2 dB |
| FFT longa | 8192 pontos (8 FFTs na placa) | 0,24 s | 92,9 dB |
| IIR | 11 seções, 1024 amostras | 15,8 ms | bit a bit |
| Convolução / FIR | 1024 amostras (a FPGA completa 1024 × 1024) | 220 ms | ≤ 0,5 LSB |
| Captura do ADC | 1024 amostras a 100 kHz | 12,5 ms | contínua a 200 kHz sem perda |

### Usabilidade, antes e depois do estágio

Contada em passos (comandos, ações físicas e interações em que o usuário pode errar):

| cenário | antes | depois |
|---|---|---|
| primeira vez num computador novo | 40 | 8 |
| rotina de uma aula | 9 | 2 |
| placa preparada por outra pessoa | 4 | 2 |

---

## Como funciona

```mermaid
flowchart LR
    A["Aplicativo<br/>Python/Tk<br/>(computador)"] -- "TCP 5000<br/>protocolo MRPH" --> B["morphe_server<br/>C, Linux embarcado<br/>(ARM do HPS)"]
    A -. "UDP 5001<br/>placa livre?" .-> B
    B -- "ponte HPS–FPGA<br/>(Avalon-MM)" --> C["Memórias e PIOs<br/>start / done"]
    C --> D["Blocos em Verilog<br/>conv · FIR · IIR · FFT · ADC · áudio"]
    A -- "USB-Blaster<br/>(grava a FPGA ao abrir)" --> D
```

O servidor escreve as amostras nas memórias internas da FPGA, dispara o bloco por um
registrador de início, espera o sinal de conclusão e devolve o resultado pelo mesmo
socket. Cada placa responde, numa porta UDP, se está livre ou ocupada; o aplicativo usa
isso para escolher a placa e mostrar quem está usando cada uma.

---

## Duas versões

| ramo | conteúdo | quem usa |
|---|---|---|
| **`estagio/v1.1-1024pontos`** (este) | versão **completa**: todos os blocos acima | professores, monitores, turmas futuras |
| [`estagio/adc-fft`](../../tree/estagio/adc-fft) | só **ADC e FFT**: hardware, servidor, aplicativo e documentação reduzidos | a turma de PDS de 2026.2 |
| [`estagio/modulo-soma-adc-fft`](../../tree/estagio/modulo-soma-adc-fft) | roteiro em que o aluno cria um bloco próprio (um somador) e o liga à plataforma | criação de módulos |
| [`estagio/modulo-conv`](../../tree/estagio/modulo-conv) | roteiro em que o aluno escreve a própria convolução e a compara com a da plataforma | criação de módulos |

O bitstream e o servidor de uma placa precisam ser **do mesmo ramo**. Para trocar a versão
de uma placa: `./morphe-up.sh --board <nome> --deploy` a partir do ramo desejado.

---

## Roteiros de prática

| roteiro | assunto | PDF |
|---|---|---|
| [1 — A FFT na FPGA](docs/roteiros/roteiro-1-fft.md) | espectro, vazamento, comparação com o NumPy, IFFT | [PDF](docs/roteiros/roteiro-1-fft.pdf) |
| [2 — Capturar um sinal real pelo ADC](docs/roteiros/roteiro-2-adc.md) | ligação do gerador, captura, ENOB, aliasing | [PDF](docs/roteiros/roteiro-2-adc.pdf) |
| [3 — Filtros FIR e IIR na FPGA](docs/roteiros/roteiro-3-filtros.md) | projeto por especificação, custo, fase, precisão | [PDF](docs/roteiros/roteiro-3-filtros.pdf) |

Os PDFs são gerados a partir dos `.md` por `python3 docs/roteiros/gera_pdf.py <arquivo.md>`.

## Documentação

| documento | para quem | assunto |
|---|---|---|
| [`docs/MANUAL-DE-USO.md`](docs/MANUAL-DE-USO.md) ([PDF](docs/MANUAL-DE-USO.pdf)) | alunos, monitores | abrir, escolher a placa, cada janela, problemas comuns |
| [`docs/manual/manual.pdf`](docs/manual/manual.pdf) | quem mantém ou estende | manual do sistema (72 p.): arquitetura, hardware, servidor, protocolo, precisão numérica, aplicativo, placas, laboratório, como acrescentar um bloco. Fonte em LaTeX em `docs/manual/` |
| [`PREPARACAO.md`](PREPARACAO.md) | monitores | preparar placas, instalar para uma turma, Quartus nos computadores |
| [`docs/NOVA-PLACA.md`](docs/NOVA-PLACA.md) | monitores | pôr uma placa nova em serviço; trocar a placa de computador ou de ponto de rede |
| [`docs/ADC.md`](docs/ADC.md) | todos | o ADC da placa: pinagem do J15, faixas, captura, medidas |
| [`docs/PRECISAO-NUMERICA.md`](docs/PRECISAO-NUMERICA.md) | quem estende | formatos de ponto fixo e erros medidos em cada bloco |
| [`docs/GERENCIAMENTO-PLACAS.md`](docs/GERENCIAMENTO-PLACAS.md) | quem estende | o caminho de uma requisição, com várias placas e vários clientes |
| [`docs/COMPILAR-IIR.md`](docs/COMPILAR-IIR.md), [`docs/COMPILAR-ADC.md`](docs/COMPILAR-ADC.md) | quem estende | recompilar o bitstream |
| [`docs/ANALISADOR-ESPECTRAL.md`](docs/ANALISADOR-ESPECTRAL.md) | todos | a janela do analisador espectral |
| [`docs/RESSALVAS.md`](docs/RESSALVAS.md) | quem estende | o que foi corrigido no projeto original, e por quê |
| [`docs/REQUISITOS.md`](docs/REQUISITOS.md) | registro | requisitos de usabilidade e de recursos, cada um com a origem e o estado |
| [`docs/LINHA-DE-BASE-PASSOS.md`](docs/LINHA-DE-BASE-PASSOS.md) | registro | a medição de usabilidade antes das mudanças |
| [`docs/DECISOES.md`](docs/DECISOES.md), [`docs/DIARIO.md`](docs/DIARIO.md) | registro | as decisões do estágio e o diário, dia a dia |

---

## O que é cada pasta

| pasta | o que é |
|---|---|
| `Python/` | o aplicativo (`morphe_app.py` e as janelas) e os módulos: protocolo, projeto de filtros, processamento em blocos, núcleo de DSP |
| `Python/ferramentas/` | testes contra a placa (`testa_*.py`), estado das placas, comparação com o MATLAB, geração de figuras. Rodar de dentro de `Python/`: `python3 ferramentas/testa_blocos.py --placa <ip>` |
| `C/` | o servidor que roda no processador ARM da placa (`morphe_server.c`) e o `autostart/` que o sobe no boot |
| `Quartus/` | o projeto de hardware e o bitstream pronto (`output_files/soc_system_time_limited.sof`). Mapa em `Quartus/README.md`; testbenches em `Quartus/testbench/` |
| `exemplos/` | resultados reais da placa em `.mrph`, para o comparador, e sinais de teste em `exemplos/sinais/` |
| `docs/` | documentação, roteiros e registro do estágio |
| `legado/` | arquivos do projeto original que o produto não usa, guardados para referência |
| raiz | `morphe-up.sh` (prepara a placa), `deploy.sh` (envia o servidor), `instala-quartus.sh`, `instala-morphe.sh`, `atualizar.sh`, `atualizar-lab.sh` (instalação e atualização), `placas.conf` (as placas do laboratório) |

**Não mova os `iir_*.v` para fora de `Quartus/`:** eles não estão listados no
`soc_system.qsf`; o Quartus os encontra por estarem na pasta do projeto.

## Conferir

Testes contra a placa, de dentro de `Python/`:

```bash
python3 ferramentas/testa_blocos.py --placa <ip>        # conv, FIR, FFT longa, IIR em blocos
python3 ferramentas/testa_iir_hw.py <ip>                # IIR bit a bit, 4 casos
python3 ferramentas/testa_ifft_roundtrip.py <ip>        # x -> FFT -> IFFT -> x
python3 ferramentas/testa_adc.py <ip> basico            # ADC sem nada ligado
```

Sem `--placa`, o `testa_blocos.py` confere os modelos e o processamento em blocos sem
hardware.

Para conferir que as fontes e o bitstream de um clone são os validados na placa:
`sha256sum -c PROVENIENCIA.sha256`. A lista foi gerada em 15/09/2026, e o servidor mudou
depois; `C/morphe_server.c` e `C/morphe_config.h` falham até ela ser regerada com
`gera_proveniencia.sh`.

## Limitações conhecidas

- O núcleo de FFT usa uma **licença de avaliação** da Intel: o bitstream funciona enquanto
  o programa de gravação mantém a conexão (*tether*). O aplicativo e o `morphe-up.sh`
  cuidam disso em segundo plano.
- A convolução sempre calcula 1024 × 1024 pontos, qualquer que seja o tamanho de h.
- Algumas mensagens de falha ainda não apontam a causa exata (servidor parado, porta
  errada, bitstream de outra versão no servidor completo). Ver o Manual de uso,
  "Problemas comuns".
- Não há imagem pronta de cartão SD: uma placa nova segue o procedimento de
  `docs/NOVA-PLACA.md`.

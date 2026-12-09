# Diário de atividades — estágio no LabDSP/UEFS

Registro do que foi feito, medido e validado, em ordem cronológica. Serve de base
para as reuniões de fechamento de ciclo e para o relatório final.

**Regra deste arquivo:** só entra aqui o que foi **verificado**, com o número medido
e onde ele foi medido. Trabalho escrito mas não validado fica marcado como tal — a
distinção entre "escrito" e "funciona" é o que torna este registro útil.

Estagiário: Antonio Nicassio Santos Lima · Supervisor: Prof. Armando S. Sanca
Plataforma: Morphe (TCC de Carlos Valadão) · DE1-SoC · Fork: `nicassiosantos/morphe`

> As entradas até 10/09 são anteriores ao início oficial do estágio (21/09/2026,
> conforme o plano revisado) e foram reconstituídas a partir das notas de trabalho.
> A partir de 14/09 o registro é feito no dia.

---

## 26/11 e 08/12/2026 — Coleta final na placa 1; roteiros de operação e manual de uso

**Coleta final**, automatizada com scripts, no LABPS-47722 (cabo da placa 1). Tempos de ida
e volta, 20 repetições: FFT 1024 = 29,3 ms (92,7–93,3 dB contra o NumPy); IFFT 1024 =
31,1 ms (92,7–93,2 dB); FFT de 8192 em quatro passos = 0,24 s (92,9 dB); IIR de 11 seções =
15,8 ms, bit a bit com o modelo; convolução e FIR (x = 1024, h = 64) = 220 ms, erro ≤ 0,5
LSB (a FPGA sempre faz 1024 × 1024); captura do ADC de 1024 amostras = 12,5 ms; codec com
IIR ao vivo bit a bit; concorrência 32/32 respostas certas. Cenário A contado pelo
procedimento: **40 → 8 passos**. Sete falhas provocadas (RU-10): quatro mensagens ainda não
apontam a causa. 17 prints do aplicativo e 8 figuras do `gerar_figuras.py`.

Achados: a placa 1 estava com um servidor de um build local (16/11, depois outro de 04/12),
e por isso sem ADC para a turma; voltou à adc-fft com `--deploy`. O `morphe_export.py`
falhava no Tk 8.6 (`Tcl_Obj` em `int()`): corrigido no `cget`. O README da adc-fft dizia
que o `.sof` versionado era o da completa: corrigido.

**09/12:** roteiros de operação em `docs/roteiros/` (FFT, ADC, filtros), `MANUAL-DE-USO.md`
e README reescrito; PDFs gerados por `docs/roteiros/gera_pdf.py` (Markdown → HTML →
navegador). Os roteiros de FFT e ADC e o manual de uso também foram para a adc-fft.

## 10/11/2026 — Roteiro do somador e "como funciona" na Área de Trabalho dos alunos; trabalho sem placa

**Material à mostra nos PCs.** O roteiro do somador (`roteiro-modulo.pdf`) só existia
na branch `estagio/modulo-soma-adc-fft`, que não vai aos PCs; o PDF e o `trechos.txt`
passaram para a `estagio/adc-fft` (16d8dbd), ao lado do `docs/como-funciona/`.
O `atualizar-lab.sh` ganhou o `--atalhos` (7b43403 na adc-fft, e55d294 na principal):
com `--usuario alunopds`, cria na Área de Trabalho dessa conta, em cada PC, links para
os dois PDFs do `/opt/morphe` — links, e não cópias, para o PDF corrigido chegar com o
próximo `atualizar-lab`. **Validado no laboratório:** `atualizar-lab` levou os 8 PCs a
7b43403; `--preparar --usuario alunopds` instalou a chave da estação nas 8 contas de
aluno; `--atalhos --usuario alunopds` criou os 2 atalhos nos 8 (5 em "Área de Trabalho",
3 em "Desktop": o script segue o `xdg-user-dir` de cada PC).

**Trabalhar sem placa.** Não há placa para cada PC. O roteiro do somador (e396bd7)
ganhou a seção "Sem placa no seu computador": Verilog, Platform Designer, compilação e
o código do servidor e do aplicativo são feitos em qualquer PC; o clone vai num
`.tar.gz` (sem `db/`, `incremental_db/` e `.morphe-estado/`), por pendrive ou `scp`, para
`~/grupoN` no PC da placa, onde se grava, testa e devolve — duas idas por grupo, em
fila. A5, B5, B6 e a devolução dizem "computador da placa" em vez de "estação".
Gravar pela conta `alunopds` de um PC de aluno (`--setup-ssh` + `--deploy`) ainda não
foi testado: o estagiário vai seguir o roteiro num PC sem placa para conferir.

## 09/11/2026 — Cenário C medido: 2 passos; os 8 PCs da sala na adc-fft

**Medição de usabilidade, cenário C (PC de aluno, placa já preparada).** Num PC do
laboratório com a placa no USB, na conta `alunopds`, partindo com a FPGA por gravar,
contado pela regra da `LINHA-DE-BASE-PASSOS.md`:

| passo | o que o aluno faz |
|---|---|
| 1 | abrir o aplicativo (ele grava a FPGA e conecta sozinho; esperar não é passo) |
| 2 | escolher a FFT, carregar o sinal, executar — resultado correto |

Linha de base: **4** (14/09). O aluno não abre mais terminal nem escolhe placa ou
endereço. Com o B (2 passos, 29/10), os dois cenários do dia a dia terminam no mesmo
caminho: abrir o aplicativo e operar. O PC usado não foi anotado — qualquer PC da sala
tem a mesma instalação (abaixo), então a contagem não depende dele.

**A sala tem 8 PCs mais a estação** (`172.16.101.237`), conferido com `hostname -I` em
todas as máquinas. O PC 3 e o PC 4 não tinham sumido: são o `.230.168` (LABPS-47721) e
o `.230.170` (LABPS-47722), que haviam entrado no `computadores.conf` como máquinas
novas. Arquivo corrigido nos dois ramos (principal `0d27dfa`, adc-fft `3ccd4d5`).
`atualizar-lab.sh --ramo estagio/adc-fft` e `--status`: **8 de 8 em `3ccd4d5`**, 0 com
problema (o PC 6, `.230.80`, estava em `50559fa`).

## 03/11/2026 — Documento de requisitos; README e PREPARACAO com `--board`

**`docs/REQUISITOS.md`** (atividade 2 do cronograma): perfis de usuário, o problema de
partida (40 / 9 / 4 passos e os sete pontos tácitos), 19 requisitos de usabilidade,
16 de recursos (placas, computadores, rede, FPGA e licença) e 4 de qualidade, cada um
com a origem, a forma de verificar e o estado, com a evidência. Vale para a versão
completa e para a adc-fft. Fica em aberto: cenários A e C, imagem de cartão (v1.5),
roteiros de operação, manual em dia e um levantamento das mensagens de falha.

**README e PREPARACAO.md**, nas duas versões: o `morphe-up.sh` vai sempre com
`--board <nome da placa>` (ver a medição de 29/10 abaixo). Na adc-fft, o "Estado desta
versão" ainda dizia que o bitstream ADC+FFT faltava compilar; foi compilado em 27/10.

**PCs do laboratório na adc-fft `3efe08e`** (`atualizar-lab.sh --ramo estagio/adc-fft`
da estação, depois do `atualizar.sh` dela, que foi a `a1e2d4a`): 7 de 10 atualizados e
conferidos com `--status` — `.101.233`, `.230.4`, `.101.235`, `.101.236`, `.101.234`,
`.230.168` e `.230.170`. Sem SSH ("No route to host"): `.101.230` (PC 3), `.101.231`
(PC 4) e `.230.80` (PC 6, LABPS-47806, que respondia em 28/10): desligados ou com IP
novo.

## 29/10/2026 — Versão completa revalidada na placa; roteiro do somador na adc-fft

**Versão completa (principal, `2cd9583`) VALIDADA na placa 2** (`de1soc-02`,
`172.16.230.52`), com o bitstream e o servidor gravados pelo `morphe-up.sh` de
`/opt/morphe` na estação. É a primeira validação dela desde 19/10, depois de o
aplicativo passar a gravar a FPGA ao abrir. Seis testes, nenhum falhou:

| teste | resultado |
|---|---|
| `morphe_ping` | **4/4**; convolução com impulso, erro 0; FFT com impulso plana (variação 0,0 %) |
| `testa_blocos --placa` | **TUDO OK**: convolução em blocos 89,0 dB (uma operação só: 71 dB), espectrograma 92,5 dB, FFT de 8192 pontos 92,9 dB, ida e volta pela IFFT 87,2 dB, FIR 89,0 dB, IIR com 0 amostras diferentes do modelo (5000 e 20 000 amostras) |
| `testa_ifft_roundtrip` | 0 falhas; erro relativo 6,1·10⁻⁵, ganho 0,99995 |
| `testa_iir_hw` | 0 falhas; os 4 casos bit a bit iguais ao modelo, saturação sinalizada |
| `testa_adc basico` | **TUDO OK**; 32 768 amostras a 200 kHz; contínua com 2 000 000 de 2 000 000 amostras em 10 s |
| `testa_codec tudo` | **TUDO OK**; captura a −68 dBFS (sem cabo de áudio); IIR ao vivo com 0 LSB de diferença, 0,7 ms por bloco de 13,3 ms |

**Roteiro do somador refeito sobre a adc-fft** (`estagio/modulo-soma-adc-fft`,
`ff6bc63`): seguido passo a passo na estação, com o Quartus 20.1 e a placa 2; texto
corrigido onde não batia com a adc-fft, 21 prints refeitos no 20.1, gabarito novo
(`soma_core.v`, `soma.v`, Platform Designer, topo, servidor com o opcode 9, janela
Soma). PDF regerado (35 p.), sem a parte de simulação.

**Documentação para alunos:** `docs/como-funciona/como-funciona.pdf` na adc-fft
(13 p.): pontes HPS–FPGA, mapa de endereços, o combinado start/done, ADC, FFT,
servidor, protocolo, aplicativo, infraestrutura e o que mexer para acrescentar um
módulo. Escrito a partir do código da branch; não depende de placa.

**Limpeza da adc-fft:** saíram de `Quartus/soc_system/` 94 arquivos do Platform
Designer da versão completa, que o `.qip` não usa (`9ca1db2`; `PROVENIENCIA.sha256`
e `gen_hps_header.py --check` conferem), e os testbenches (`50559fa`).

Também resolvidos (relatado pelo Antonio): o teste das duas contas no LABPS-47722,
com o botão "Gravar a FPGA (USB)", e os PC3 e PC4 de volta à rede.

**Medição de usabilidade, cenário B (rotina do dia, tudo instalado).** Na estação, com
a placa 2 de volta na adc-fft (`morphe-up.sh --deploy`, 4/4) e partindo a frio, contado
pela regra da `LINHA-DE-BASE-PASSOS.md`:

| caminho | passos | quais |
|---|---|---|
| do aluno | **2** | abrir o aplicativo (ele grava a FPGA e conecta sozinho); executar a operação (FFT, pico em k = 80, correto) |
| do `morphe-up.sh` | **3** | `./morphe-up.sh --board <placa>`; abrir o aplicativo; executar a operação |

Linha de base: **9** (14/09, antes); depois da v1.2: **3** (14/09). Pelo caminho do
aluno a preparação sumiu: dos 2 passos, um é a operação em si.

Na mesma medição apareceu um erro de documentação: o README e o PREPARACAO.md mandavam
rodar `./morphe-up.sh` **sem argumento**, e ele para pedindo o `--board`. Desde 22/10
o `placas.conf` não liga cabo a placa, e sem o `--board` o script só deduz a placa.
Corrigido em 03/11.

## 27/10/2026 — Versão adc-fft compilada; placa trocada de PC e de ponto de rede

**Branch `estagio/adc-fft` completa** (ADC e FFT): recebeu os commits da principal
que tiram o cabo do `placas.conf`, trazem o `placas.local.conf` e fazem o
`morphe-up.sh` conferir a placa pela assinatura. Compilada na estação com o
Quartus 20.1 (`1b59dbc`): **24 % dos ALMs** (a completa usa 45 %), 46 % da memória,
9 DSPs, `clock_50` com Fmax de **76,27 MHz**. Na placa 1 (`172.16.230.24`):
`morphe_ping` **4/4**, com a placa confirmando a assinatura MRPH;
`testa_blocos --placa` **TUDO OK** (FFT de 8192 pontos a 92,9 dB contra o `np.fft`);
`testa_adc basico` **TUDO OK** (contínua de 10 s a 200 kHz, 2 000 000 de 2 000 000
amostras). Placa 2 (`172.16.230.52`) passada para a adc-fft: `morphe_ping` **4/4**.
Isso valida também a conferência pela assinatura do `morphe-up.sh` (`cb551df`), que
estava só escrita.

**Troca de PC e de ponto de rede, VALIDADA com a placa 2.** A placa saiu da estação e
foi para o LABPS-47721 (`172.16.230.168`), noutro ponto de rede. Ao abrir, o
aplicativo, na conta do aluno, **gravou a FPGA sozinho pelo USB** e conectou;
a Aquisição e a FFT com a "Captura do ADC" funcionaram. Nenhum passo na estação.

Ferramentas novas: `atualizar-lab.sh --ramo` troca o ramo do `/opt/morphe` de todos
os PCs por SSH (5 PCs passaram para a adc-fft; 3 estavam desligados), e
`morphe-up.sh --board <hostname>` acha o IP pelo broadcast (`7bc2c00`).

Achados:
- o LABPS-47721 estava fora do `computadores.conf`, por isso continuava em
  `be57936`, de 15/10. Já tinha a chave SSH da estação: provavelmente é um dos 8
  com o IP trocado. Acrescentado;
- o `ps` da placa (Ubuntu) sem opções só lista o próprio terminal: para ver o
  servidor, `pgrep -f morphe_server`;
- **nesse ponto de rede o broadcast não volta** (o firewall está desligado e a máscara
  é /16 nos dois lados), mas a pergunta direta pelo IP responde em 1 ms. O app
  achou a placa pela lista do `placas.conf`. Causa não investigada; só faz diferença
  se a placa mudar de IP. A placa manteve o `.52` no ponto novo.

Falta: placa 3 com a adc-fft (`--deploy`), placa 1 num PC e os 3 PCs desligados.

## 22/10/2026 (fim) — Placa 3 em serviço, pelo caminho do aplicativo

Placa 3 (`de1soc-03`, MAC `02:00:00:6d:70:03`, `172.16.230.176`) montada pelo guia
`docs/guias/nova-placa.tex`, cartão gravado com a imagem de 03/09:

- console serial, MAC no U-Boot, DHCP e nome conferidos no primeiro boot;
- FPGA gravada pelo `programar_local.py` (o do aplicativo), servidor por
  `morphe-up.sh --skip-fpga --board 172.16.230.176 --deploy`: `morphe_ping` **4/4**;
- `testa_blocos.py --placa 172.16.230.176`: **TUDO OK** (itens 8 e 9 do IIR com 0
  amostras diferentes);
- início automático instalado; depois de desligar e ligar, a placa voltou sozinha à
  rede, respondendo "FPGA não preparada" (o esperado: bitstream de fábrica);
- chave SSH nas contas `coordenador` e `alunopds`; linha em
  `/opt/morphe/placas.local.conf`, sem o cabo.

Ainda não visto: o aplicativo do menu gravando a placa 3 depois do boot (o mesmo
fluxo já validado na placa 1), e o `--todas` novo (`85dfd12`) com as três placas. O
`atualizar-lab.sh` não alcançou os 8 PCs (desligados).

Achado do dia: o nome do cabo JTAG (`DE-SoC [1-2]`) vem da porta USB da estação, não
da placa. Por isso o `placas.conf` perdeu a coluna do cabo (`85dfd12`) e o
`morphe-up.sh` passou a conferir a placa pela assinatura (`cb551df`).

## 22/10/2026 (noite) — morphe-up confere a placa pela assinatura (ESCRITO, falta validar)

Com a assinatura, a marca `/var/run/morphe-fpga-preparada` virou um risco: o
`morphe-up.sh` a gravava na placa que o `placas.conf` associa ao cabo, e uma placa
diferente na mesma porta USB recebia o bitstream enquanto a outra ganhava a marca, o
que trava o HPS se ela estiver com o bitstream de fábrica. Agora o servidor manda
`fpga_assinatura` no PING e o script, depois de subir o servidor, exige `1`; com `0`,
para dizendo que o cabo está noutra placa. `--marca` mantém o comportamento antigo para
`.sof` sem assinatura. Também: `placas.local.conf` (`9fd17fc`), para registrar placa sem
acesso de escrita ao repositório.

Verificado sem placa: a lógica de confirmação nos cinco casos (WSL, com as respostas
simuladas), o servidor compilando para ARM sem aviso, o `placas.local.conf` lido pelo
`morphe-up.sh`, pelo painel e copiado pelo `atualizar-lab.sh`.

## 22/10/2026 (tarde) — App programando a FPGA ao abrir: VALIDADO na placa 1

Bitstream compilado na estação com o Quartus 20.1 a partir de `83ff652`
(`qsys-generate`, `gen_hps_header.py`, `quartus_sh --flow compile`), gravado na placa 1
(`172.16.230.24`, cabo `DE-SoC [1-2]`) pelo `morphe-up.sh --deploy`:

- `morphe_ping` **4/4**; `testa_blocos.py --placa 172.16.230.24`: **TUDO OK**, itens 8
  e 9 do IIR com 0 amostras diferentes. A assinatura não mudou nada do que já
  funcionava.
- Log do servidor: `FPGA preparada (assinatura MRPH), PIOs de start zerados`.
- `programar_local.py` sozinho: `DE-SoC [1-2]: programada`.
- O teste de verdade: `./morphe-up.sh --down`, placa desligada e ligada (bitstream de
  fábrica, sem marca), app aberto do clone `validacao-final`: programou a FPGA sozinho e
  conectou à placa.

Achado no caminho: aberto pelo menu, o app é o de `/opt/morphe`, que ainda não tem o
código novo. Falta: commit dos arquivos gerados (com a proveniência) e
`/opt/morphe/atualizar.sh`.

## 22/10/2026 — O aplicativo programa a FPGA ao abrir (ESCRITO, falta compilar e validar na placa)

Para a placa poder trocar de computador e de ponto de rede sem ida à estação.

- **Bitstream:** `GP_Enable` no `hps_0` do Qsys, `h2f_gp` exportado, e o `ghrd_top`
  liga `"MRPH"` (`0x4D525048`) no `h2f_gp_in`.
- **Servidor:** lê a assinatura no GPI do FPGA manager (`0xFF706014`, registrador do
  HPS: seguro com qualquer bitstream). Preparada = assinatura **ou** marca do
  `morphe-up.sh`; os PIOs de start são zerados a cada passagem para "preparada".
- **Aplicativo:** `Python/programar_local.py`, chamado pelo painel de placas ao abrir:
  no Linux com Quartus, programa cada cabo `DE-SoC` sem `quartus_pgm` aberto e deixa o
  tether em `.morphe-estado/tethers/`, como o `morphe-up.sh`.

Verificado **sem placa**: `qsys-generate` 23.1 numa cópia do Qsys gera as portas
`hps_0_h2f_gp_gp_in/out`; o `ghrd_top` elabora no Icarus contra esse `soc_system`;
o servidor compila para ARM (zig cc) sem aviso; o `programar_local` no WSL com
`quartus_pgm`/`jtagconfig` falsos programa, pula o cabo com tether, relata o erro do
Quartus, respeita a trava e ignora o USB-Blaster; as mensagens do painel conferidas.

**Falta, na estação:** `qsys-generate` 20.1, `gen_hps_header.py`, compilar, `morphe-up.sh
--deploy`, `testa_blocos` e, num PC com a placa no USB, abrir o aplicativo com a placa
recém-ligada.

## 19/10/2026 (noite, fim) — Bitstream OFICIAL 20.1 com o estado do IIR, validado (a309e06)

Compilado na estação com o Quartus 20.1 a partir de `0bf97a9` (sem `qsys-generate`) e
gravado na placa 1 pelo `morphe-up.sh`; commit `a309e06` com a proveniência (16 de
16 OK) feito na estação.

- `testa_blocos.py --placa 172.16.230.24`: **TUDO OK**; item 8 e item 9 (o
  Butterworth de 200 Hz que pedia 1811 de aquecimento, 20 000 amostras em 20 blocos,
  0,18 s): **0 amostras diferentes** do filtro contínuo.
- `testa_codec.py`: **TUDO OK**, com o ao vivo a 0 LSB do modelo.
- Timing, clock de 50 MHz: pior folga **+3,818 ns** (Fmax ≈ 61,8 MHz; antes +3,716).
- Uso: **14 501 ALMs (45 %)** contra 12 792 (40 %) do bitstream de 15/10, +55
  registradores, DSP e memória iguais. O custo é do estado (os multiplexadores que
  escolhem qual dos 64 registradores vai à SRAM e o caminho de carga na frente de
  cada um) — e não da versão do Quartus, como a cópia em 23.1 sugeria.

Placa 2 não estava no cabo: ainda sem este bitstream.

## 19/10/2026 (noite, fim) — Truncar × arredondar no conv1d: comparação medida

O RTL **antigo** do `conv1d.v` (antes de `d52e8ff`, 15/10) e o **novo** simulados no
Icarus com os mesmos sinais; cada um bate **bit a bit** com o seu modelo (truncado:
cada produto Q32.32 cortado para `[47:16]` antes de somar, em 32 bits; arredondado:
soma em 64 bits e `floor(soma/2¹⁶ + ½)` uma vez, na saída). Erro contra a conta exata:

| caso | versão | erro máx | erro médio | SNR |
|---|---|---|---|---|
| A: x e h aleatórios em ±2, 1024 × 1024 | truncado | 531 LSB | −256 LSB | 76,5 dB |
| | arredondado | 0,50 LSB | −0,01 LSB | 136,8 dB |
| B: FIR passa-baixas de 101 coef. (2 kHz, fs do codec), sinal em 0,5 | truncado | 58 LSB | −46 LSB | 53,4 dB |
| | arredondado | 0,50 LSB | −0,02 LSB | 97,9 dB |
| C: o mesmo FIR, sinal a −40 dBFS (0,01) | truncado | 60 LSB | −46 LSB | 19,4 dB |
| | arredondado | 0,50 LSB | 0,00 LSB | 63,8 dB |

O erro do truncamento era quase todo um **desvio fixo para baixo** (piso em cada
produto: −0,5 LSB em média por termo, somados), ≈ 0,0007 no FIR de 101 coeficientes —
um DC falso de cerca de −63 dBFS, que pesa mais quanto mais fraco o sinal (caso C).
Arredondado, o erro é o mínimo do formato, meio LSB, qualquer que seja o número de
termos. **Na placa 1** (que já arredonda), os casos A e B pela operação FIR: 0
amostras diferentes do modelo arredondado, erro máximo 0,50 LSB contra o exato.

## 19/10/2026 (noite) — Estado do IIR VALIDADO NA PLACA 1 (bitstream de teste 23.1)

Placa 1 (`de1soclinux`, 172.16.230.24) ligada ao notebook: gravado o `.sof` da cópia
compilada com o 23.1 (sem tether), servidor de 586ada9 enviado pela serial e
compilado na placa (o anterior ficou em `~/morphe/bak1910`). Resultados:

- `testa_blocos.py --placa`: **TUDO OK**. Item 8 (Butterworth ordem 4, 1 kHz, 5000
  amostras): blocos pelo estado, **0 amostras diferentes** do filtro contínuo. Item 9
  (Butterworth ordem 4, 200 Hz a 48,8 kHz, o que pedia 1811 de aquecimento e era
  recusado): 20 000 amostras em 20 blocos, 0,52 s, **0 diferentes**.
- Caso mais duro (11 seções, polos em 0,988; pediria 1544 de aquecimento): 10 240
  amostras em 10 blocos, **0 diferentes**; o estado que a placa devolve é igual ao
  do modelo; a chamada sem estado logo depois volta a partir do zero.
- `testa_iir_hw.py`: os 4 casos de um bloco, bit a bit (sem regressão).
- `testa_codec.py`: **TUDO OK**, inclusive o "ao vivo" de 15/10, que nunca tinha
  rodado na placa: 146 448 amostras, 0 LSB contra o modelo, 3,00 s de áudio em 3,01 s.

Falta o bitstream **oficial** (20.1, estação) e a proveniência. A placa 1 ficou com o
`.sof` de teste 23.1, sem tether (a FFT para depois de ~1 h): restaurar com o
`morphe-up.sh --deploy` na estação.

## 19/10/2026 (noite) — Estado do IIR entre blocos (escrito e simulado)

A pedido. Um sinal maior que 1024 amostras vai ao bloco IIR em blocos, e o bloco
zerava o estado a cada execução: o cliente o **reconstruía** reprocessando amostras
do bloco anterior (aquecimento). Com polos perto do círculo unitário o aquecimento
não cabe no bloco — a 48,8 kHz, um Butterworth de ordem 4 com corte em 200 Hz pede
1811 amostras — e o cliente recusava. Das três saídas discutidas (passar o estado;
somar a resposta de entrada zero; dizimar), foi escolhida a de **passar o estado**:
exata e sem aquecimento para qualquer polo.

- `iir_cascade.v`: lê uma palavra de modo na SRAM dos coeficientes; no modo 1
  carrega o estado inicial (x1 x2 y1 y2 por seção); ao fim de toda execução grava o
  estado final e uma marca ("EST1"). Usa as palavras 120–255, livres (a SRAM tem 256
  e os coeficientes ocupam 80): **sem mudar o Platform Designer**. `ghrd_top.v` liga a
  escrita da porta (`iir_coef_writedata`, que estava solta).
- Servidor: `flags` = 1 no `OP_IIR` leva o estado inicial e devolve o final depois
  de y (`extra` bit 1). Bitstream antigo: a marca não aparece e o servidor avisa.
- Cliente: `blocos.iir_por_blocos` encadeia pelo estado (blocos de 1024 inteiros);
  com bitstream antigo volta sozinho ao aquecimento. Janelas Áudio e IIR usam isso.

**Simulado** (`roda_tb_iir.sh`, caso novo `estado`): a cascata de 11 seções (polos
em 0,988) em 3 blocos encadeados dá **bit a bit** a saída do sinal inteiro de uma vez
— sem o estado, as emendas errariam 35 807 LSB; o estado gravado confere com o
modelo; o modo 0 zera de novo. Uma cópia com o modo desligado reprova, como deve.
Os 3 casos antigos continuam passando. Cliente (`testa_blocos.py`, sem placa): o
Butterworth de 200 Hz em 5 blocos pelo estado = filtro contínuo, 0 LSB. Servidor
compila para ARM sem aviso.

**Compilado em cópia com o Quartus 23.1** do notebook (só verificação): clock de
50 MHz com folga de +3,855 ns (Fmax ≈ 62 MHz; o oficial atual tem +3,716), +74
registradores, memória e DSP iguais (55 %, 30/87). **Falta**: compilar o oficial
com a 20.1 na estação, gravar, `testa_blocos.py --placa` (itens 8 e 9) e a
proveniência.

## 19/10/2026 (tarde) — Stem, FIR acima de 1024 coeficientes e salvar para comparar

A pedido, na janela Áudio:
- **Stem**: caixa no topo; no tempo, cada amostra vira uma haste (na filtragem, 128
  amostras do meio — com os 20 ms inteiros, ~1000 hastes viram uma mancha).
- **FIR com mais de 1024 coeficientes**: a janela já filtrava por blocos até 8192
  (overlap-add no sinal e nos coeficientes); o teto de 1023 estava no projetista.
  Ele agora recebe `max_taps`: 8191 quando aberto pelas janelas Áudio e FIR (as que
  aplicam por blocos), 1023 nas demais.
- **Salvar para comparar**: depois de filtrar, grava entrada, filtro e saída num
  bundle `.mrph` (o mesmo formato das janelas FIR e IIR, que o Comparador abre) ou
  num `.npz`.

Testado **sem placa**, com a saída da placa simulada: projetista FIR com 2687 coef.
(Δf = 60 Hz a 48,8 kHz; recusado com o teto antigo); bundle FIR aberto no
Comparador com o erro igual ao ruído injetado (4,4·10⁻⁶); bundle IIR com a saída do
modelo Q15.16: **0** contra o modelo bit a bit e 1,6·10⁻⁴ contra a cascata em
float64. **Falta na placa**: filtrar uma captura com FIR > 1024 coef. e abrir o
bundle no Comparador.

## 19/10/2026 — Janela Áudio simplificada; mensagem do projetista IIR

A pedido, saíram da janela Áudio o **Filtrar ao vivo (IIR)** (de 15/10, nunca testado
na placa) e o **Projetar aqui**: o filtro vem só dos projetistas IIR e FIR, que,
abertos dali, já trazem **Fs = 48 828,125 Hz** (exata: a janela recusa filtro de
outra fs) e bordas na faixa de áudio. A operação `AUDIO` 4 continua no servidor e
no `audio.py`, sem uso no app.

O "erro" relatado no passa-baixa ("fs tem que ser maior que a frequência de corte",
com a Fs de amostragem bem maior) **não era bug de cálculo**: no projetista IIR,
`fs` minúsculo é a borda da banda de rejeição (convenção do professor), e ela estava
abaixo de `fp`. A mensagem agora nomeia o campo e mostra os valores. Manual, cap. 7,
atualizado. Testado no computador (sem placa): projetistas abrem com a fs do codec,
projetam (IIR ordem 13; FIR 323 taps) e aplicam com a fs exata.

## 15/10/2026 (noite) — Filtrar ao vivo pelo IIR da placa, sem bitstream novo

A pedido: filtragem **ao vivo** com o hardware que está no laboratório. O laço roda
**no servidor** (operação `AUDIO` 4): o codec grava sem parar na RAM do áudio, e a
cada `1024 − aquecimento` amostras novas as últimas 1024 vão ao bloco IIR (outra
memória, outro circuito, em paralelo com a captura); das saídas valem as novas. O
cliente recebe entrada e saída, mostra as duas ao vivo e toca a saída na caixa
**do computador** (`aplay`, ou `sounddevice` se houver). Não pode sair pela LINE-out
da placa: a RAM do áudio grava ou toca, não os dois. Só IIR: o bloco FIR gasta
~0,2 s por bloco de 21 ms.

Testado **sem placa** (a placa não estava acessível deste notebook): contra um
servidor falso que imita o laço com o modelo, o cliente recebe no ritmo do áudio
(3,01 s em 3,02 s) e `audio.modelo_ao_vivo` — a referência em Python do laço do
servidor — bate bit a bit. **Falta na placa**: `testa_codec.py <placa> vivo`
confere a saída da placa BIT A BIT contra esse modelo aplicado à entrada que a
própria placa devolveu, o ritmo e o tempo de placa por bloco (o servidor manda os
microssegundos de cada bloco; a janela soma ao atraso).

Também: o FIR por blocos passou a aceitar até 8192 coeficientes (o limite de
1024 é de uma convolução na FPGA; o `conv_por_blocos` já corta o h em pedaços).

## 15/10/2026 (noite) — Filtrar o áudio no IIR da placa (sem bitstream novo)

Janela Áudio, cartão **Filtrar na placa (IIR)**: a última captura ou um arquivo
passa pelo bloco IIR que já existe, em blocos de 1024 com aquecimento
(`blocos.iir_por_blocos`), com um Butterworth projetado na janela ou o filtro do
projetista IIR. Medido contra a placa 1, pela rede, com o bitstream oficial:
3 s de 500 Hz + 5 kHz por um passa-baixas Butterworth de ordem 4 em 1 kHz —
**0 LSB de diferença** para o modelo em ponto fixo com os mesmos blocos; ganho
−0,02 dB em 500 Hz e −57,11 dB em 5 kHz (projeto: −0,02 e −57,10).

**Atraso desta opção** (mostrado em Medidas): a gravação inteira (3,00 s), a
filtragem na placa (6,3 s, 2,1 vezes o tempo real, quase tudo nas 165 idas e
voltas pela rede) e o atraso de grupo do filtro (0,474 ms em 500 Hz, igual ao do
`scipy.signal.group_delay`): 9,3 s do começo do som até começar a ouvi-lo
filtrado. Em tempo real seria só o atraso de grupo mais 20 µs.

Achado no caminho: o `scipy.signal.butter(..., output="sos")` põe o ganho inteiro
na primeira seção, e num passa-baixas de 1 kHz a 48,8 kHz os b dela viram 1, 2 e
1 em Q15.16 — espúrios a −36 dB. Com `iir.distribui_ganho` (o que o projetista
já fazia) os b vão a centenas de LSB e os espúrios caem a −88 dB.

Depois, a pedido: **todas as famílias**. IIR Butterworth, Chebyshev I e II e
elíptico (bloco IIR) e FIR pelo método das janelas (bloco FIR, overlap-add),
projetados na janela ou vindos dos projetistas IIR e FIR. Medido na placa 1,
500 Hz + 5 kHz:

| filtro | contra a referência | 500 Hz / 5 kHz medido (|H|) | filtragem |
|---|---|---|---|
| IIR elíptico ord. 4, PB 1 kHz | 0 LSB (modelo) | −0,22 / −69,54 dB (−0,22 / −69,60) | 12,2× o tempo real |
| IIR Chebyshev II ord. 6, PA 2 kHz | 0 LSB (modelo) | −83,63 / −0,08 dB (−84,08 / −0,08) | 1,6× |
| FIR Hamming 101 coef., PB 1 kHz | 4,9e-5 (np.convolve) | −0,68 / −67,26 dB (−0,68 / −67,28) | 11,9× |

O elíptico precisaria de 1092 amostras de aquecimento por bloco (a estimativa
tem 50 % de folga), mais que o bloco de 1024: a janela usa o máximo possível
(896) quando o resto do transitório na emenda, |p|^896, fica abaixo de −90 dB, e
diz quanto; senão recusa explicando. Com só 128 amostras úteis por bloco, a
filtragem fica 12 vezes mais lenta que o tempo real. O FIR também (~0,2 s por
bloco de 21 ms: o conv1d sempre faz 1024 × 1024).

O **filtro em tempo real** (um bloco novo na FPGA entre a entrada e a saída do
codec) ficou como ideia: escrito e simulado bit a bit, sem compilar, na branch
`estagio/filtro-tempo-real` (`docs/IDEIA-FILTRO-TEMPO-REAL.md`).

## 15/10/2026 (estação) — Bitstream oficial 20.1 validado e no laboratório

Compilado na estação LABPS-47723 com o Quartus 20.1, a partir de `ed9992c`, sem
`qsys-generate`. Folga mínima: 1,727 ns de setup e 0,059 ns de hold (nenhuma
negativa). Na placa 1: `morphe_ping` 4/4, codec configurado, **`testa_codec` TUDO
OK** (captura de 3 s em 3,00 s, reprodução de 4 s sem falha, os loopbacks, o ADC
junto). Versionado em `34a57b8` com a `PROVENIENCIA.sha256` regerada (16
arquivos). `/opt/morphe` e **7 dos 8 PCs** atualizados pelo `atualizar-lab.sh`; o
PC1 (172.16.101.233) estava sem SSH (desligado).

Tropeço registrado: o primeiro `git checkout` falhou por causa de um
`Quartus/c5_pin_model_dump.txt` que o Quartus gera e a branch nova versiona, e o
clone ficou na `estagio/v1.7-adc` — a primeira compilação do dia usou o código
antigo. Os relatórios dela foram guardados num `git stash`. Conferir o
`git log --oneline -1` antes de compilar.

O `morphe-up.sh` passou a configurar o codec (`--codec mic|linha|nao`,
`--codec-volume`). **Validado na placa 1** pelo `/opt/morphe`: compilou o
`codec.c` na placa, configurou o codec, `morphe_ping` 4/4. Padrão: microfone e
−20 dB, o uso do laboratório. Tropeço: o tether do clone de desenvolvimento
ainda prendia o cabo (`SLD HUB CLIENT ... is using the target device`), e o
`/opt/morphe` não o via (o estado dos tethers é por pasta); a segunda execução
passou. Desde então o `morphe-up.sh` encerra qualquer `quartus_pgm` aberto no
mesmo cabo antes de programar, venha de onde vier.

## 15/10/2026 — Convolução e FIR arredondando; loopback do codec audível

**Validado na placa 1** (172.16.230.24), com um bitstream de **teste** compilado pelo
Quartus 23.1 do notebook (folga de setup ≥ 1,73 ns). O oficial, pela 20.1 da
estação, ainda falta.

- **`conv1d.v` arredonda em vez de truncar** (convolução e FIR, que é a segunda
  instância do mesmo módulo): soma em 64 bits (Q32.32) e um arredondamento só, na
  saída. 1024 × 1024 amostras aleatórias em ±2,0, contra a conta inteira exata:
  **erro máximo 0,500 LSB** nas duas operações, duas rodadas cada (antes: 521 LSB).
  Contra o `np.convolve` em float64: SNR de 136,6 a 137,2 dB. Simulado antes em
  `Quartus/testbench/roda_tb_conv.sh` (0,5 LSB contra 539,6 do truncamento).
  `morphe_ping` 4/4.
- **Loopback do codec audível**: microfone de fone no MIC-in, caixa de som na
  LINE-out, `./codec --volume -20 --entrada mic digital`, SW9 baixa: o sopro no
  microfone sai na caixa, passando pela FPGA.
- **IIR comparado com float64**: a janela IIR e o comparador passaram a usar a
  mesma cascata em float64 como referência; o modelo em ponto fixo (bit a bit)
  ficou só como alarme de defeito. Escrito, **ainda não rodado na placa**.
- **Áudio entre o codec e o computador** (etapa 3 do codec), com outro bitstream
  de teste da 23.1 (folga de setup ≥ 1,73 ns, de hold ≥ 0,07 ns):
  `Quartus/audio_buf.v` usa a memória e os registradores do ADC (bit 31 do
  `adc_divisor` = modo áudio; o Platform Designer não foi regenerado); operação
  `AUDIO` (9) no servidor; `Python/audio.py`; janela **Áudio** no app. Medido
  na placa 1: captura de 10 blocos de 1024 e de 3 s seguidos sem perda (o
  microfone pegou os 60 Hz da rede); reprodução de 0,5 s e de 4 s (195 312
  quadros, seis vezes a memória) sem falha, **tom ouvido na caixa**; ADC
  funcionando com o loopback ligado; `morphe_ping` 4/4. A janela foi acionada
  contra a placa por script (captura, as cinco formas do gerador, reprodução da
  captura, os três loopbacks). `tb_audio_buf.v`: as quatro operações, únicas e
  contínuas, TUDO OK. **Mudança de comportamento**: com a SW9 baixa a saída
  fica em silêncio até o software ligar o loopback ou tocar algo.

## 13/10/2026 — Codec de áudio WM8731: configuração pelo HPS, saída e entrada pela FPGA

Feito na **placa 1** (`de1soclinux`), ligada por USB ao notebook do estagiário, com a
branch `estagio/v1.8-codec`. A placa 1 também é **revisão H**: a serial dela é um CP2105,
chip que só existe na rev. H. O ADC continua sendo o LTC2308, igual ao das rev. F e G.

- **Configuração do codec pelo HPS, sem recompilar** (`C/codec.c`): a placa não tem
  `/dev/i2c-*`, então o programa usa o controlador I2C0 (DesignWare) direto. O primeiro
  `./codec detecta` travou: START no barramento e nunca o STOP (`IC_STATUS = 0x27`). A
  causa era o controlador do Cyclone V segurar o SCL em 0 com a FIFO vazia, à espera de
  mais dados; o último byte precisa do **bit 9 (STOP)** no `IC_DATA_CMD`. Corrigido isso:
  o codec **respondeu em 0x1A**, o acelerômetro em 0x53, e um endereço vazio (0x22) foi
  recusado (`TX_ABRT_SOURCE = 0x1000001`). Ou seja, a detecção distingue ACK de NACK.
- **Bypass (etapa 1)**: os 6 registradores foram gravados com ACK. **Não ouvido**: não
  havia cabo P2-P2 para pôr um sinal na LINE-in.
- **Saída pela FPGA (etapa 2)**: `Quartus/audio_i2s.v`, com AUD_XCK = 50/4 = 12,5 MHz,
  codec mestre e fs = 48 828,125 Hz. Compilado com o **Quartus 23.1 do notebook, numa
  cópia** (sem qsys-generate, usando o `soc_system/` da 20.1 que está no git): 0 erros,
  39 % dos ALMs, 55 % da memória, folga de +3,678 ns no `clock_50_1`. Gravado pelo JTAG,
  com `./codec digital` (10 registradores com ACK). **SW9 em cima: tom audível no fone,
  ligado na LINE-out (verde); SW9 embaixo: silêncio.** Isso valida o caminho
  HPS → I2C → codec, o relógio-mestre e o envio I2S da FPGA → DAC do codec.
- `FPGA_I2C_SCLK`/`FPGA_I2C_SDAT` sem driver eram presos em GND pelo Quartus; agora estão
  em alta impedância. Não era a causa do travamento: o codec respondeu ao HPS com o
  bitstream antigo.
- **Recepção pela FPGA**: sem cabo de áudio, a prova foi um medidor de nível
  (`Quartus/audio_vu.v`, pico de |amostra| com decaimento de 0,17 s, 6 dB por degrau,
  até 15 degraus em HEX0..HEX4) e o **próprio fone usado como microfone** no MIC-in
  (rosa), com `./codec --entrada mic digital` (+20 dB). Compilado com o 23.1, na mesma
  cópia: 39 % dos ALMs, folga de +3,723 ns. Medido pelo estagiário:

  | entrada do codec | repouso | com estímulo |
  |---|---|---|
  | MIC-in, com o fone | 5 degraus | até 8 (+3) mexendo no fone; +1 batendo na mesa |
  | LINE-in, vazia | 1 degrau | +1, com dificuldade |

  O nível segue o estímulo e muda com a entrada escolhida por I2C. A queda de 4 degraus
  (~24 dB) bate com tirar o ganho de +20 dB do microfone. Isso valida o caminho
  entrada → ADC do codec → I2S → FPGA.
- **Falta validar:** o loopback e o bypass **audíveis** (precisam de um cabo P2-P2 ou de
  um segundo fone); medir a frequência do tom (só ouvido; a esperada é 1017 Hz). O
  bitstream oficial deve ser compilado com o 20.1 na estação. A placa 1 ficou com o
  `.sof` de teste do 23.1: restaurar com o `morphe-up.sh` de `/opt/morphe`.

## 07/10/2026 — ADC validado com senoide do gerador de funções

Validado pelo estagiário no laboratório, com o gerador de funções no CH0 (pino 2 do J15,
terra no pino 10): senoide de 1 kHz com offset DC de ~2 V, amplitude dentro de 0 a 4 V,
conferida antes no osciloscópio.

- **`testa_adc.py <placa> senoide --f 1000`**: todas as verificações ok — em cada fs, a
  frequência medida dentro de 0,1 % de 1 kHz (o que confere a própria fs), sem saturar e
  ENOB acima de 9 bits.
- **`testa_adc.py <placa> continuo --f 1000`** (10 s a 200 kHz, 2 milhões de amostras):
  todas as verificações ok — captura completa, sem salto nas fronteiras de bloco. Na
  captura inteira: **f = 1000,013 Hz** (13 ppm), **SINAD 56,1 dB, ENOB 9,03**.
- **Leitura do ENOB:** 9,03 passa no critério do teste (> 9), mas com pouca folga e
  longe dos ~11,9 bits que o LTC2308 promete. O número mede o conversor **junto com o
  gerador** (ruído e harmônicas dele entram na SINAD); separar um do outro exigiria um
  gerador melhor ou um filtro na entrada. Não foi investigado.
- **Não registrado:** a placa usada e os números de cada fs do teste `senoide`.

Com isto, o ADC está validado com sinal alternado. Em DC, o registrado é o 3,3 V da
placa lido como 3,3300 V e o terra; a comparação com o multímetro no mesmo ponto segue
sem registro.

## 01/10/2026 — Analisador linear, atualização em um comando, pasta Quartus limpa

- **Analisador espectral sem dB e com o espectro completo**, a pedido: eixo em volts de
  pico, linear, os N pontos de 0 a fs (espelho em fs − f, linha em fs/2). Testado em
  bancada: tom de 1 kHz e 0,5 V com DC de 2 V → pico de 499,97 mV (flat-top), igual nas
  duas metades; DC lido 2,0013 V. **Não testado na placa ainda.**
- **`atualizar.sh`**: `/opt/morphe/atualizar.sh` faz o `git pull` como a conta dona do
  `/opt/morphe`, mostra ramo, versão de antes e de agora e o que mudou. Testado num clone
  limpo (WSL), com e sem atualização pendente.
- **Manual**: referência de tensão do ADC (interna, 2,5 V → 4,096 V; não há referência
  externa no J15), analisador espectral, modos da aquisição, broadcast, `--todas`,
  `atualizar.sh`. Compila sem referência indefinida.
- **Tela inicial com rolagem**: a altura se adapta à tela e o menu rola; créditos e Sair
  fixos. Conferido por captura de tela, com a janela cheia e com 420 px de altura.
- **Pasta Quartus organizada** (branch `estagio/limpeza-quartus`): testbenches em
  `Quartus/testbench/` (os dois rodam TUDO OK do lugar novo); fora o `.sof` de 08/07
  (sem ADC nem IIR), relatórios velhos, `.qws`, e os arquivos listados no `.qsf` sem
  uso: `fir_wrapper.v` + `fir_ii/`, `adcltc2308_controller/`, `ip/debounce/`,
  `stp1.stp`, `fifo.qip` (vazio). **Prova:** síntese (Analysis & Synthesis) do projeto
  antes e depois, em cópias fora do repositório, com o Quartus 23.1 do PC Windows:
  resumos idênticos (20 335 registradores, 30 DSPs, 2 220 342 bits de memória, 382
  pinos) e as mesmas entidades elaboradas; os 51 avisos a menos são todos "entidade não
  existe no projeto", de `fir_ii` e `adcltc2308_controller`. O circuito não mudou, e o
  `.sof` versionado (Quartus 20.1) continua valendo.
- **Validado na estação** (clone da branch em `/tmp`, Quartus 20.1): compilação completa
  sem erro; contra a de 24/09, memória, pinos e DSPs iguais, 11 ALMs e 33 registradores
  a menos (o *fitter* duplica registradores conforme o posicionamento, que muda com
  qualquer alteração do projeto; a síntese é idêntica), folga do relógio de 50 MHz de
  3,789 ns (era 3,756), nenhuma violação. **Esse `.sof` gravado na placa 1:** morphe_ping
  4/4, `testa_ifft_roundtrip` 0 falhas, `testa_iir_hw` 0 falhas (bit a bit),
  `testa_blocos --placa` TUDO OK, `testa_adc basico` TUDO OK (contínua de 2 milhões de
  amostras a 200 kHz). A placa voltou ao `.sof` oficial de 24/09, que segue versionado.
  Branch mesclada na principal.

## 30/09/2026 (tarde) — Analisador espectral: o ADC passando pela FFT da FPGA

- **Comparador com FFT longa validado na placa** pelo estagiário (o sinal da Internet
  de 262144 pontos, que antes dava `shapes diferentes`).
- **Janela nova, "Analisador espectral (ADC → FFT na FPGA)"** (`analisador_window.py`):
  a cada quadro o ADC captura N amostras, o PC tira o DC e aplica a janela, a FPGA faz
  a FFT (N = 1024, 4096 ou 16384; acima de 1024, quatro passos) e a tela mostra x(t) e
  |X(f)| em dBV de pico, até Parar. Janelas Hann, Blackman-Harris, flat-top e
  retangular; média de 4 ou 16 quadros (potência) e retenção de pico; pico por
  interpolação parabólica; o NumPy refaz a FFT do mesmo x e a tela mostra a
  concordância. O último quadro salva em .mrph e abre no Comparador.
- **Testado em bancada:** senoide sintética quantizada em 1 mV, nos três N e nas quatro
  janelas — frequência certa a 0,1 Hz; a flat-top erra no máximo 0,007 dB em qualquer
  ponto do bin (Hann perde até 1,4 dB, como deve). Médias e o quadro salvo aberto no
  Comparador conferidos.
- **Testado na placa 1, do PC Windows** (CH0, 10 kHz, 1024 pontos): 33 quadros em 6 s
  (5,6 por segundo por esta rede), FFT na FPGA de 30 a 40 ms, **FPGA × NumPy 97,6 dB**
  em todos os quadros. Com 4096 pontos: 97,4 a 97,8 dB.
- **Achado, a investigar:** toda captura do CH0 da placa 1 começa em ~2,42 V e desce ao
  nível estável nas primeiras 40 a 50 amostras; o nível estável depende da fs (1,956 V
  a 10 kHz, 1,839 V a 50 kHz). Isso é o comportamento de uma entrada **sem nada ligado**
  (alta impedância: a conversão drena a carga, que se refaz entre capturas) — mas não
  se sabe o que está ligado no CH0 agora. Conferir com o gerador (baixa impedância): se
  o transitório continuar, é defeito da captura e afeta também a janela Aquisição.

## 30/09/2026 (estação) — Placas achadas pelo nome; as duas preparadas em um comando

- **Broadcast validado na rede do laboratório:** um único pedido `MRPS?` para
  `172.16.255.255:5001`, feito da estação, foi respondido pelas duas placas
  (`172.16.230.24 de1soclinux`, `172.16.230.52 de1soc-02`). O servidor não mudou: a
  porta de estado já escutava em `INADDR_ANY`. Com isso, a reserva de DHCP na TI deixa
  de ser necessária — o IP da placa pode mudar.
- **`descobrir_placas()`** (`b30e6d6`): todas as placas em ~1 s, com IP e hostname. O
  aplicativo tenta o broadcast antes da varredura de sub-redes.
- **Defeito corrigido no `morphe-up.sh`:** sem `--board`, ele ficava com a primeira placa
  que respondesse. Com duas placas e só o `--cable`, a FPGA certa era programada e o
  servidor era reiniciado — e marcado como preparado — na outra. Agora a placa do cabo
  é achada pelo hostname do `placas.conf`, no IP que ela tiver, e um `--board` que não
  seja a placa do cabo é recusado antes de mexer no servidor. Doze situações testadas
  com rede simulada antes de ir à estação.
- **`./morphe-up.sh --todas`, da conta `alunopds`, em `/opt/morphe`:** 2 de 2 placas
  prontas. Nas duas, identidade conferida (`de1soclinux` no cabo `DE-SoC [1-2]`,
  `de1soc-02` no `DE-SoC [1-3]`), tether substituído só no próprio cabo, 4/4 no
  `morphe_ping`: convolução com erro 0 em 214,8 e 213,9 ms; FFT de 1024 plana em 22,6
  e 21,6 ms.
- **Créditos no rodapé do aplicativo** (`ed1e38a`): autor, projeto de origem e
  orientação, com link para o LinkedIn.
- **SSH da estação desligado** pelo estagiário.
- **Defeito no comparador, achado pelo estagiário:** FFT de um sinal longo baixado da
  Internet, comparada com o NumPy, parava em `shapes diferentes: a=(262144,), b=(1024,)`.
  O comparador calculava a referência sempre com N = 1024 (anterior à FFT longa de
  23/09) e cortava o sinal nas primeiras 1024 amostras. Agora N sai do próprio X[k]
  salvo. Testado em bancada com bundles de 700, 1024, 200000 e 262144 amostras (FFT de
  1024 em float32 no papel da placa): todos comparam, SNR ~151 dB; a versão antiga
  reproduz a mensagem exata nos dois longos. **Falta repetir na placa.**
- O aviso `setlocale: LC_ALL: cannot change locale (en_US.UTF-8)` vem da placa, que não
  tem esse idioma instalado e recebe a variável pelo SSH; não afeta nada.

## 28/09/2026 (fim do dia) — O aplicativo em todos os computadores

- **`instala-morphe.sh`** (`308a948`, `3babe17`): clona ou atualiza o `/opt/morphe` na
  principal sem sobrescrever arquivo mexido à mão, dono = quem chamou o `sudo`,
  leitura para todos, `.morphe-estado` aberto; pacotes do Python do sistema e a
  armadilha do `pip --user`; atalho "Morphe" no menu; teste da conta do aluno contra
  as placas. Testado no WSL com uma pasta de teste; `--verificar` só confere.
- **Rodado pelo estagiário em todos os computadores do laboratório: funcionou.**
- **Não há atualização automática:** cada computador precisa de `git pull` (conta
  dona) depois de uma mudança. Proposto: temporizador do sistema instalado pelo
  próprio instalador. Manual (caps. 1, 9, 11 e apêndice B) atualizado.
- O SSH da estação, instalado em 23/09 só para copiar o Quartus, já pode ser desligado.

## 28/09/2026 (estação, noite) — ADC mesclado na principal e levado à turma

- **`morphe-up.sh` pergunta antes de mexer numa placa em uso** (`c8b0137`): consulta a
  porta de estado, mostra operação, cliente e computadores do último minuto, e pede
  confirmação; `--forca` pula.
- **Bitstream com o ADC versionado** (`2bcaf38`, commit feito na estação): `.sof`,
  `.sopcinfo`, `hps_0.h` e o sistema gerado pelo Platform Designer, sem `db/`.
  `gera_proveniencia.sh` regerou a lista (14 arquivos) com a frase de validação.
- **Principal `estagio/v1.1-1024pontos`: `7cb6940` → `2bcaf38`**, por *fast-forward*.
- **`/opt/morphe` (a instalação da turma): `de9bc41` → `2bcaf38`.** `morphe-up --deploy`
  das duas placas a partir dele: 4/4 nas duas (conv 215 e 214 ms, FFT 22 ms).
  **`sha256sum -c PROVENIENCIA.sha256`: 14/14 OK** — a primeira vez sem falha desde
  21/09: o que está nas placas é o que está no repositório.
- **Conta `alunopds`:** o aplicativo abriu do `/opt/morphe` e funcionou.
- **Ainda falta:** a senoide do gerador e o modo "ao vivo" da janela de aquisição.

## 28/09/2026 (estação, tarde) — Lista de placas versionada e painel novo, validados

- **`placas.conf` (`3ac8a8e`, `80db34e`):** um clone novo em `/tmp`, sem lista local,
  achou as duas placas só pela lista versionada (`estado_placas.py` sem argumentos).
  Com a `.52` retirada da lista daquele clone, a varredura de fundo a achou, gravou em
  `.morphe-estado/placas` e o painel avisou; na abertura seguinte ela entrou na
  escolha.
- **Painel "Placas do laboratório" (`88fa78f`):** uma linha por placa com ponto de cor
  e estado pela porta de estado, resumo, "você está aqui" e botão Usar. Testado pelo
  estagiário na estação.
- **Aquisição, modo "gravar por um tempo":** testado na placa pelo estagiário, deu
  certo. Falta a senoide do gerador e o modo "ao vivo".

## 28/09/2026 (estação) — Porta de estado das placas validada nas duas

Branch `estagio/v1.7-adc`, commit `4df101a`. O servidor ganhou uma thread que
responde por UDP, na porta 5001, o que a placa está fazendo (livre ou ocupada,
qual operação, há quanto tempo, de qual computador, quantos computadores no último
minuto), sem tocar a FPGA. O cliente passa a escolher a placa livre e menos usada.

- **`morphe-up --deploy` nas duas placas** (o servidor novo compilou na placa com
  `-lpthread`), 4/4 nas duas. A placa 2 passou a ter o bitstream com o ADC.
- **`testa_porta_estado.py`, TUDO OK nas duas:** resposta em 1,1 ms livre e 1,4 ms
  durante uma captura contínua do ADC, com "ocupada: captura contínua do ADC há
  1,5 s" e o IP da estação como cliente, **enquanto um OP_PING no mesmo instante
  ficava 1 s sem resposta na fila**. Era o que o cliente não sabia distinguir:
  "placa ocupada" de "placa fora do ar". O UDP passa entre 172.16.101.x (estação) e
  172.16.230.x (placas).
- **Nada mudou no que já existia:** `testa_concorrencia --modo mesma --clientes 6`,
  duas vezes: 48/48 conferidas, 8,4 req/s, mediana 684 e 713 ms (22/09: ~8 req/s,
  604 ms).
- **`estado_placas.py --seguir`** mostrou ao vivo a placa 1 "ocupada: convolução /
  FFT, de 172.16.101.237" durante o teste de concorrência, e "livre" depois.
- **Incidente de rede:** a placa 2 subiu com `192.168.0.108`, de outra rede. O cabo
  estava num ponto de outra rede; trocado, voltou à `.52`. O manual ganhou a seção
  "A placa na rede certa" (cap. 9).
- **Ainda não validado na placa:** os modos "gravar por um tempo" e "ao vivo" da
  janela de aquisição (validados só contra o servidor emulado) e a senoide do
  gerador.

## 24/09/2026 (estação) — Bitstream com o ADC compilado; captura contínua acompanha 200 kHz

Branch `estagio/v1.7-adc` na estação (clone de desenvolvimento). Para trocar de
branch foi preciso descartar o `Quartus/.qsys_edit/preferences.xml` local, que saiu
do git na reorganização.

- **Compilação:** Fmax 61,56 MHz (clock_50_1), 12.621/32.070 ALMs (39 %),
  2.220.342/4.065.280 bits de memória (55 %), 30/87 DSP.
- **`morphe-up`**, com o servidor recompilado na placa 1: 4/4.
  `testa_ifft_roundtrip` 0 falhas, `testa_iir_hw` 4/4 bit a bit,
  `testa_blocos --placa` TUDO OK. Nada do que existia quebrou.
- **`testa_adc basico`, TUDO OK:** servidor anuncia o ADC, recusas certas,
  capturas de 1, 1000, 32768 e 100 amostras inteiras. **A captura contínua trouxe
  2.000.000 de 2.000.000 amostras a 200 kHz em 10,0 s, em 4.232 blocos, sem
  perda: o HPS acompanha a fs máxima.**
- Com a entrada solta, o `tensao` lê ~1,88 V, flutuando (não é medida) e sem
  travar em 0 ou 4095; o `senoide` falha, porque não havia gerador.
- **CH0 no terra, lido do PC Windows pela rede do laboratório (`testa_adc canais`):**
  CH0 = **0,0000 V**, desvio de 0,03 mV, sem pico no início; os outros 7 canais,
  soltos, em 1,89 a 1,91 V; o par CH0−CH1 em −1,914 V; os outros pares em ~−0,02 V.
  **A leitura, a numeração dos canais e o modo diferencial estão certos.** Para
  achar o GND, foi preciso medir com o COM na carcaça da USB: o conector estava
  sendo visto girado 180° em relação ao desenho, e uma medida com as pontas
  trocadas confundiu o diagnóstico no meio do caminho.
- Entrada solta: a entrada chaveada do LTC2308 leva o pino para ~1,9 V (perto de
  REFCOMP/2). O "pico" de ~2,45 V no início de cada captura é esse nó se
  descarregando (τ ≈ 1,4 ms). Some com o pino ligado a uma fonte (visto no CH0
  aterrado).
- **CH0 no 3,3 V da placa** (VCC3P3, pino 29 do GPIO JP1): **3,3300 V**, desvio
  de 2,6 mV (ripple da fonte; no terra era 0,03 mV), variação de 0,12 mV entre 5
  leituras; o par CH0−CH1 em +1,41 V. A escala está certa: 3,33 V é o valor nominal
  da fonte, dentro da tolerância. Falta o valor do multímetro no mesmo ponto para
  comparar.
- **Conversor confirmado na placa 1:** o chip ao lado do J15 é marcado "2308"
  (LTC2308), e a FPGA é a 5CSEMA5F31C6N, a mesma do projeto. A placa é da revisão
  F em diante. O manual certo é o de 2016/2019; o "rev E" de 2015 descreve o AD7928
  e não serve.
- **Falta:** senoide do gerador e contínua com a senoide.

## 24/09/2026 — ADC: etapas 1 e 2 escritas e verificadas em simulação

**Conferido no manual da placa** (DE1-SoC User Manual, seção 3.6.12): a pinagem do J15
(pino 1 = 5 V, pinos 2 a 9 = CH0..CH7, pino 10 = terra) e a faixa de 0 a 4,096 V. O
limite absoluto, de −0,3 V a AVDD + 0,3 V, veio da folha de dados do LTC2309, a
versão I²C do mesmo conversor. O manual chama o pino AJ4 de `ADC_CS_N`, nome herdado
de revisões antigas da placa; no LTC2308 ele é o `CONVST`, como o `.qsf` já dizia.
Tudo isso ficou em `docs/ADC.md`.

**Decidido:** controlador próprio, um canal por captura, modos simples (0 a 4,096 V)
e diferencial (±2,048 V), fs de 1 a 200 kHz e até 32768 amostras.

**Escrito:**
- `Quartus/adc_captura.v`: uma conversão por período de `divisor` ciclos, com o
  instante fixado pela subida do CONVST;
- `.qsys`: RAM de 128 KiB e 5 PIOs, clonados dos do IIR; o diff só acrescenta;
- `ghrd_top.v`;
- `.qsf`: entra o `adc_captura.v` e saem dois arquivos sem uso;
- servidor: `OP_ADC` = 7;
- cliente: `aquisicao.py`, janela "Aquisição (ADC da placa)", tipo "Captura do
  ADC" no painel de sinal de todas as janelas;
- `ferramentas/testa_adc.py`, com os testes `basico`, `tensao` e `senoide` para a
  bancada;
- `docs/COMPILAR-ADC.md`.

**Verificado sem placa:**
- `roda_tb_adc.sh`, com um modelo do LTC2308 que confere os tempos da folha de
  dados: 6 casos, incluindo a RAM cheia com 32768 amostras, com período exato,
  canal certo e bits em ordem. **TUDO OK.** O testbench também achou um caso real:
  uma captura logo depois da outra podia ter menos de 240 ns de aquisição no quadro
  descartado. Foi corrigido com uma espera de 16 ciclos antes do primeiro CONVST.
- Servidor C compilado para ARM com `-Wall -Wextra`, sem aviso.
- O **servidor C real** rodando em Linux (WSL) com `/dev/mem` trocado por memória
  e uma thread no papel do `adc_captura.v`. Deu 25 de 25 verificações: códigos
  idênticos ao sinal emulado amostra por amostra, extensão de sinal no modo
  bipolar, recusas, voltímetro, ida e volta por .csv, .npy e .wav. A janela foi
  dirigida pelo mainloop do Tk, e a captura chegou à janela da FFT.
- A SINAD de uma senoide com quantização ideal de 12 bits dá 73,7 dB (ENOB 11,95),
  no valor teórico. Com janela de Hann dava ~53 dB, porque o vazamento mascarava o
  conversor; por isso a métrica usa Blackman-Harris.

**Proteção nova:** o servidor só compila o ADC quando o `hps_0.h` gerado o tem, e
antes de tocar num PIO do ADC confere o timestamp do `sysid` contra o do `hps_0.h`.
Um servidor novo num bitstream antigo recusa, em vez de travar o barramento como
aconteceu com a placa 2 em 21/09. Para isso, o `gen_hps_header.py` passou a emitir
`SYSID_QSYS_ID` e `SYSID_QSYS_TIMESTAMP`. Os dois cenários (bitstream antigo e
servidor sem ADC) foram testados no emulador.

**Captura contínua (pedido do mesmo dia): sinais sem o limite da RAM.** O hardware
ganhou um modo em que a RAM é buffer circular, com um contador de amostras num PIO
novo. O servidor ganhou o `OP_ADC_CONTINUO`, que manda blocos enquanto a captura
segue. Na janela, 0 amostras = sem limite, até clicar em Parar. Verificado:
- testbench com a RAM dando a volta, e o contador coerente a cada amostra;
- no emulador, 100 mil amostras idênticas uma a uma em 29 blocos (sem buraco nem
  repetição) e 2 milhões a 200 kHz em 10 s;
- perda forçada: acusada como "perdeu", com o prefixo intacto.

Os testes acharam, e foi corrigido, que:
- o servidor podia ler o contador da captura anterior logo depois do start (agora
  o contador vale 0 em repouso);
- o `done` do modo contínuo dura um ciclo só (o servidor passou a esperar um
  período);
- **o servidor não ignorava `SIGPIPE`.** Um cliente que fechasse a conexão no meio
  da resposta matava o processo; isso já valia para qualquer operação longa.

**Não verificado:** `qsys-generate`, síntese, timing e o ADC na placa, e se o HPS
acompanha 200 kHz na contínua (a leitura pela ponte nunca foi medida). É o próximo
passo, na estação: `docs/COMPILAR-ADC.md`, branch `estagio/v1.7-adc`.

## 23/09/2026 — O Quartus 20.1 para o aluno, em todos os computadores do laboratório

**O que se queria:** que a conta `alunopds` de **qualquer** computador do laboratório
use o Quartus normalmente — compilar um projeto próprio e programar a FPGA pelo
USB-Blaster ligado naquele computador —, **sempre na versão 20.1**, a mesma que compila
o bitstream do Morphe. Até hoje o aluno só usava o Quartus indiretamente, pelo
`morphe-up.sh`, e só na estação `LABPS-47723`: nem lá ele tinha o Quartus no `PATH`.

**Escrito:** `instala-quartus.sh` (`58e9738`, `73951ab`, `61dfd69`). Numa conta com
sudo, clonar e rodar. Ele lista os Quartus já instalados e escolhe: um 20.1 com suporte
a Cyclone V fora das homes é usado como está; um dentro de uma home (0750, o aluno não
lê) é copiado para `/opt` localmente; sem nenhum dos dois, a 20.1 é copiada **da
estação** por `rsync`, e não do instalador, para a versão ser a mesma em todo lugar.
Depois: leitura para todos, regra udev do USB-Blaster, `libudev.so.0`, `PATH` em
`/etc/profile.d` com a 20.1 na frente, atalho no menu e um teste feito da própria conta
do aluno. Pula o que já estiver feito; `--verificar` só confere.

**Validado na estação.** O script achou três instalações — a 20.1 em `/opt` (usada), a
20.1 original em `/home/coordenador` e uma **22.1std em `/root`**, que ninguém sabia
que existia — e todas são `20.1.0 Build 711 Lite Edition` onde deviam ser. Faltava a
`libudev.so.0` (criada). Da conta `alunopds`, depois de sair e entrar: `quartus_sh`
resolve para `/opt/intelFPGA_lite/20.1`, e o **Programmer do Quartus enxergou o cabo
`DE-SoC [1-2]`**. O aluno programa a FPGA na estação por conta própria.

**Validado em um segundo computador**, sem nenhum aviso. Outros oito estão copiando.

**O que a medição corrigiu:**
- **O SSH da estação estava desligado** — a cópia pela rede não teria funcionado.
  Instalado o `openssh-server`. Ficou aberto com a senha do coordenador, que tem sudo:
  desligar (`systemctl disable --now ssh`) quando os computadores estiverem prontos.
- **Nove cópias simultâneas da mesma estação passam de uma hora.** São ~16 GB por
  máquina saindo de um disco e de uma placa de rede só, com centenas de milhares de
  arquivos pequenos. Para os próximos: lotes de 2 ou 3, ou um HD externo
  (`--origem <pasta>`). Uma cópia interrompida é retomada ao rodar de novo.
- **O atalho do menu não apareceu na estação.** Foi escrito à mão antes do script, com
  um ícone presumido (`quartusii.png`), e o script o dava por pronto porque só olhava o
  `Exec`. `61dfd69` passa a conferir o ícone também — **escrito, ainda não validado.**

**Corrigido, ainda não medido de novo:** o índice correlacionado do
`testa_concorrencia.py` apontado ontem. A operação passa a ser
`ops[(c // n_placas + r) % len(ops)]`: com duas placas, cada uma recebe metade
convoluções e metade FFTs (conferido por enumeração para 2 e 3 placas, de 2 a 6
clientes). Com uma placa só a fórmula é a antiga, então os resultados de 8 e 10
clientes do modo `mesma` continuam comparáveis. Falta rodar o modo `dividir` no
laboratório.

**Reorganização do repositório — escrita, conferida no Windows, falta validar na
estação.** Objetivo: deixar claro o que é produto e o que não é, antes de levar o
Morphe aos outros computadores. As três pastas do produto (`C/`, `Python/`, `Quartus/`)
ficaram onde estavam, porque o `morphe-up.sh`, o `/opt/morphe` e a `PROVENIENCIA.sha256`
dependem delas. Saiu delas o que não roda: ferramentas de teste e desenvolvimento para
`Python/ferramentas/` (acham os módulos do cliente por um `_caminho.py`), bundles de
exemplo para `exemplos/`, documentação para `docs/` (este diário inclusive) e o que o
projeto original tinha e o produto não usa para `legado/`, com um README dizendo o
porquê de cada arquivo. Backups `.bak` e arquivos que o Quartus regenera saíram do git
e entraram no `.gitignore`. Novo `README.md` na raiz, com o mapa.

Conferido: todos os `.py` compilam; cada ferramenta movida importa os módulos do
cliente (as que tratam `--help` como IP chegam a tentar a conexão, como antes da
mudança); o `gera_vetores_iir.py` gera os quatro `.hex`; o aplicativo importa; os
scripts de shell passam no `bash -n`.

**Duas coisas que a reorganização descobriu:**
- **Os `iir_*.v` não estão no `soc_system.qsf`.** O Quartus os encontra por estarem na
  pasta do projeto — movê-los quebraria a compilação. E `fft_impulse_test.v` e
  `spiral_dft_top.v` estão **listados** no projeto sem serem usados; saem junto com a
  próxima compilação do bitstream, não antes.
- **A `PROVENIENCIA.sha256` está desatualizada para o servidor.** `morphe_server.c` e
  `morphe_config.h` mudaram depois de 15/09 (a correção de 21/09) e falham na
  conferência. Precisa ser regerada na estação. De quebra, `fft_wrapper.v`,
  `iir_cascade.v` e `iir_biquad_mac.v` falhavam **só no clone Windows**, por conversão
  de fim de linha: entraram na lista `-text` do `.gitattributes`.

**Reorganização validada na estação** (`/opt/morphe` em `8d88911`), com uma placa só —
a `.52` estava desligada (`No route to host`):
- `testa_iir_hw.py`, agora em `ferramentas/`: os 4 casos **bit a bit iguais** ao modelo.
- `testa_concorrencia.py --modo dividir --clientes 4`: **32/32**, 8,4 req/s. Com uma
  placa o modo `dividir` é igual ao `mesma`; a correção da correlação continua sem
  medida com duas placas.
- `sha256sum -c PROVENIENCIA.sha256`: 11 OK e os 2 FAILED esperados do servidor.
- `morphe-up.sh`: **4/4** (conv 0,00 em 216,6 ms; FFT plana em 24,8 ms).
- No Windows, `roda_tb_iir.sh` (Icarus): os 3 casos bit a bit iguais — o gerador de
  vetores funciona do lugar novo.

**Mas o `morphe-up.sh` do coordenador parou em `Permission denied`** no `.cabo` do
tether, que o aluno tinha gravado dias antes: o `.morphe-estado` é compartilhado pelas
duas contas e cada arquivo nascia `644` com o dono de quem o criou. Defeito anterior à
reorganização, exposto por ela. **O contorno com `sudo` mostrou três problemas a mais:**
como root o script achou a **22.1std** em `/root/intelFPGA_lite` e programou a placa com
ela (funcionou, mas não é a versão do projeto); o tether ficou como processo do root; e
a placa pediu senha três vezes, porque a chave SSH é por conta. **Corrigido no script,
ainda não validado:** pastas do estado `777`, arquivos `666` e apagar antes de gravar; a
20.1 preferida onde quer que esteja; e recusa de rodar como root. A escolha de versão foi
conferida com dois Quartus falsos (PATH na 22.1 e a 20.1 disponível → 20.1; só a 22.1 →
usa com aviso; nenhum → erro), e a gravação por cima de arquivo alheio, com um arquivo
somente leitura.

**Correção das duas contas validada na estação** (`f98248d`): o coordenador, sem
`sudo`, achou a 20.1, não pediu senha e fechou 4/4; depois do `--down` dele, o
`alunopds` fechou 4/4 reescrevendo os arquivos que o coordenador acabara de gravar —
sem `Permission denied`.

**Etapa 0 do ADC: sinal de arquivo e processamento por blocos — validada na placa.**
Até hoje só entravam os cinco sinais gerados; agora o painel de sinal tem o tipo
**Arquivo** (`.csv`, `.txt`, `.npy`, `.wav`; `Python/sinal_arquivo.py`), e a janela de
convolução aceita sinais de qualquer tamanho: acima de 1024 amostras ela divide x e h em
blocos e junta por **overlap-add** (`Python/blocos.py`). Com sinal curto nada muda — é a
mesma requisição de antes, e a descrição continua trazendo o "1024+1024 → 2047" que
serve de diagnóstico. Gráficos com mais de 2048 amostras viram linha em vez de hastes.

Medido, contra a placa `.24`, de um PC Windows do laboratório
(`ferramentas/testa_blocos.py --placa`):

| caso | resultado |
|---|---|
| convolução de 5000 amostras por um passa-baixa de 67 coeficientes | **5 blocos em 1,51 s**, relação sinal-erro **63,5 dB** contra `np.convolve`; o tom de 3 kHz sumiu e o de 300 Hz passou (pico 0,801 para amplitude 0,8) |
| espectrograma de uma varredura de 8192 amostras, FFT da placa | **15 quadros em 1,01 s**, **92,5 dB** contra `np.fft`; o pico de cada quadro no mesmo bin da referência |
| a própria janela de convolução, de ponta a ponta | 16 × 8: uma requisição, 2047 amostras da placa; 5000 × 67: 5 blocos, erro máximo 6,7 × 10⁻⁴ |

Sem placa, o mesmo teste confere a montagem dos blocos contra `np.convolve` para sete
combinações de tamanho — inclusive h maior que 1024, que vira blocos nos dois sinais —,
o espectrograma contra a STFT feita à mão, e cada formato de arquivo (vírgula, ponto e
vírgula com vírgula decimal, coluna de tempo que dá fs, `.npy`, `.wav` estéreo de 16
bits), além de recusar arquivos malformados. **19 de 19.**

**Etapa 0 levada a todas as janelas, no mesmo dia.** Validada pelo estagiário na
estação com os sinais de `exemplos/sinais/` (convolução); depois estendida a gerador,
FFT, IFFT, FIR e IIR. Cada operação pediu uma solução diferente, porque "por blocos"
não significa a mesma coisa em todas:

- **FIR:** overlap-add pela operação FIR da placa, como na convolução. O construtor de
  x[n] ganhou "Carregar x[n] de arquivo…", e o filtro deixou de ter limite de 1024
  coeficientes (h também é dividido).
- **FFT e IFFT:** um espectrograma mudaria o significado da janela. Em vez disso, a
  **FFT de 1024·M pontos pelo algoritmo de quatro passos** (Cooley-Tukey com
  N1 = M, N2 = 1024): M FFTs de 1024 na placa, fatores de giro e DFTs de M pontos no
  PC. É a mesma DFT, exata. A IFFT longa é a mesma decomposição com a IFFT da placa;
  espectros que não são múltiplos de 1024 são recusados (completar um espectro com
  zeros mudaria o sinal). A janela da IFFT passou a abrir `.npy` complexo e `.csv`
  com colunas real e imaginária, além do `.mrph`.
- **IIR:** a realimentação não se decompõe. Blocos com **aquecimento** calculado pelo
  polo de maior módulo (transitório abaixo de meio LSB, com folga), e o modelo em
  Python roda nos **mesmos blocos**, para a conferência bit a bit continuar valendo.
  A distância dos blocos para o filtro rodando sem parar é informada à parte, e em
  ponto fixo ela nem sempre chega a zero: com arredondamento na realimentação,
  estados iniciais diferentes podem não convergir para os mesmos bits. Medido no
  modelo, fs = 8 kHz: Butterworth de ordem 4 em 1 kHz, 0 LSB; de ordem 2 em 100 Hz,
  cai a 8 LSB com o aquecimento da fórmula (327) e estaciona em 4 com qualquer
  aquecimento maior. Polos perto demais do círculo unitário, que pediriam
  aquecimento maior que o bloco, são recusados com explicação.

Medido na placa `.24`, pelas próprias janelas (o `.wav` de 8000 amostras) e pelo
`testa_blocos.py --placa`:

| janela / operação | resultado |
|---|---|
| FFT de 8192 pontos, 8 FFTs da placa | 92,9 dB contra `np.fft` (95,8 dB pela janela) |
| IFFT de 8192 pontos, ida e volta pela placa | 87,2 dB (88,6 dB pela janela da FFT) |
| janela da IFFT com `espectro_8192.npy` | 92,2 dB contra o NumPy |
| FIR, 8000 × 67 | 8 blocos, 8066 amostras, 59,4 dB |
| IIR Butterworth de ordem 4, 8000 amostras | 9 blocos, aquecimento 80, **bit a bit igual ao modelo**, 0 LSB do filtro contínuo |
| FIR curto (N = 64) | o caminho antigo, intocado: uma requisição, 2047 amostras |
| gerador de sinais | carrega o `.wav`, desenha como linha, salva em `.mrph` |

Sem placa, o teste passou a conferir também a FFT/IFFT longa contra `np.fft` (erro
~10⁻¹⁶ para N = 1500 a 8192) e o IIR por blocos contra o modelo contínuo.

**Janela de espectrograma** (`Python/espectrograma_window.py`, no hub): quadros de
1024 janelados (Hann, Hamming, retangular) e sobrepostos (0, 50, 75 %), uma FFT da
placa por quadro, imagem tempo × frequência e espectro médio (Welch) contra o NumPy.
Com `exemplos/sinais/varredura_8k.wav` (varredura de 100 Hz a 3,5 kHz + tom de 1 kHz
na segunda metade), na placa `.24`: 31 quadros a 50 %, 60 a 75 %, 16 sem
sobreposição — **92,9 dB** contra o NumPy e o pico de **todos** os quadros no mesmo
bin da referência. A imagem mostra a rampa e a linha de 1 kHz surgindo em t = 1 s.
**Tirada do menu no mesmo dia, a pedido:** as três linhas do `morphe_app.py` ficam
comentadas (marca `ESPECTROGRAMA`) e o arquivo da janela continua no repositório,
para ligar de novo se for usado.

**Aviso de fs diferente entre o sinal e o filtro (FIR e IIR).** Achado ao responder
uma pergunta sobre de onde vem o fs de um arquivo: se o filtro projetado já tinha
travado o fs, o do arquivo era ignorado **em silêncio** — um `.wav` de 44,1 kHz com um
filtro projetado a 8 kHz passava sem nada. Agora o construtor de x[n] (compartilhado
pelas duas janelas) avisa nas duas ordens (arquivo depois do filtro, filtro depois do
arquivo), com a conta de onde o corte do projeto cai de fato, e marca o campo com
"(fs do filtro ≠ … Hz do arquivo!)". Arquivo sem fs (uma coluna, `.npy`) não tem com o
que comparar e não avisa. Conferido nas duas janelas, nos quatro casos (duas ordens,
mesma fs, arquivo sem fs).

**Como o ADC funciona, lido do código** — registrado em `docs/ADC.md`. O controlador do
University Program converte sem parar e entrega o último valor de cada canal, e foi
gerado com `numch = 1`: **só os canais 0 e 1 são lidos**, não os oito. Entrada unipolar
de 0 a ~4,1 V. A conta a partir do código mostra que **ele não serve para capturar
sinais**: sem instante de amostragem definido, a incerteza de ~6 µs limitaria um tom de
5 kHz a ~25 dB. A captura (etapa 2) precisa de um controlador próprio, que dispare a
conversão exatamente a cada 1/fs.

**Documentos do estágio:** o início passa a **25/09/2026** (sexta), com encerramento
mantido em 04/12/2026 — um dia de 5 h e dez semanas de 25 h dão as mesmas 255 h, e a
semana curta passa a ser a primeira. Formulário, termo e plano refeitos para a
coordenadora de estágio.

---

## 22/09/2026 — A infraestrutura de requisições, documentada e medida

**O que se queria saber:** o que acontece quando duas pessoas, em máquinas diferentes,
pedem coisas às placas ao mesmo tempo. Até hoje isso era conjectura apoiada na leitura
do código.

**Escrito:** `docs/GERENCIAMENTO-PLACAS.md`, que descreve as peças que existem hoje
entre o cliente e a placa — servidor de um cliente por vez (`accept` → atende → `close`,
`listen(4)`), uma conexão TCP por operação, descoberta por lista local e varredura que
para na primeira placa, escolha pela sonda de ocupação (`OP_PING`), marca de FPGA
preparada, tether por cabo JTAG — com o que decorre de cada uma, uma tabela
sintoma → causa e o que falta (a v1.4). E `Python/testa_concorrencia.py`, que dispara N
requisições simultâneas e **confere cada resposta**: convolução com impulso tem que
devolver a própria entrada, FFT de impulso tem que dar espectro plano. Uma resposta
trocada entre conexões concorrentes apareceria como erro de valor, não como lentidão.

**Medido**, com as duas placas preparadas, a estação (`alunopds`) e um notebook Windows
na mesma rede, N = 1024 (convolução ≈ 215 ms, FFT ≈ 21 ms de placa vazia):

| cenário | resultado |
|---|---|
| 4 clientes de uma máquina, uma placa | 32/32 ok, mediana 471 ms contra 120 ms sozinho (3,9×) |
| 6 clientes de uma máquina, uma placa | 24/24 ok, mediana 604 ms (5,1×), pior 1,29 s, **nenhuma recusa** |
| 3 clientes em cada máquina, as duas placas, ao mesmo tempo | **90/90 ok**, ~16 req/s somados |
| dois clientes gráficos, um por máquina | cada um escolheu uma placa **diferente** |

**A infraestrutura aguenta seis clientes simultâneos de duas máquinas sem perder nem
trocar uma resposta.** O preço é latência previsível: ~k vezes a de placa vazia, com k
clientes na mesma placa.

**Uma expectativa corrigida pela medição.** O documento dizia que a 5ª conexão
simultânea seria recusada, por causa do `listen(srv, 4)`. Não é o que acontece: o Linux
guarda `backlog + 1 = 5` conexões esperando e a sexta é a que está sendo atendida — por
isso 6 clientes couberam justo, sem uma falha. E, mesmo estourando, o excesso **não**
vira `ECONNREFUSED`: com `tcp_abort_on_overflow = 0` o kernel descarta o SYN em silêncio
e o cliente retransmite ~1 s depois. O sintoma seria um pico de latência, não um erro.
Falta medir com 8 a 10 clientes.

**Assimetria que vale registro:** na rodada conjunta a estação viu a placa `.52` em
605 ms e a `.24` em 101 ms, enquanto o notebook viu 394 ms e 313 ms. Não é preferência
de máquina — é a fila de cada placa em cada instante, e nenhuma das duas máquinas sabe
da existência da outra. É exatamente o que a falta de alocação produz, e é o argumento
concreto para a v1.4.

**Dois defeitos do próprio teste, achados ao usá-lo e corrigidos** (`4e81045`): a sonda
descartava do teste inteiro uma placa que perdesse um único `OP_PING` de 3 s — aconteceu
com a placa 2 logo depois de a estação ligar, e o primeiro teste do dia rodou sem ela
sem avisar; agora são duas tentativas. E a razão contra a linha de base comparava
medianas de misturas diferentes de convolução e FFT, o que chegou a imprimir "0,3×";
agora só as convoluções entram na conta.

**Preparar o notebook para enxergar as duas placas:** o `.morphe-estado` é por clone, e a
varredura para na primeira placa que acha. Basta escrever a lista uma vez —
`.morphe-estado/placas` com um IP por linha. Não serve usar o `morphe-up.sh` para isso:
mesmo com `--skip-fpga` ele reinicia o servidor da placa e derrubaria quem estivesse no
meio de uma operação.

**O projetista de FIR por especificação rodou na placa, pela primeira vez.** Estava
escrito e conferido contra o MATLAB do Prof. Sanca desde 10/09, mas só em bancada —
nenhum coeficiente projetado por ele tinha ido ao hardware. Caso: passa-baixa
`fp = 50 Hz`, `df = 10 Hz`, `dp = 0,1 dB`, `ds = 50 dB` a `fs = 200 Hz`, que o projetista
resolve com **Hamming e 67 taps**; entrada de 1024 amostras com duas senoides de
amplitude 1, uma em 20 Hz (passa) e outra em 80 Hz (deve morrer). Bundle em
`Python/fir_projetista.mrph`.

| grandeza | float64 no PC | FPGA |
|---|---|---|
| amplitude em 20 Hz | 0,99992 | **0,99996** |
| amplitude em 80 Hz | 0,000684 | **0,000709** |
| rejeição 80 Hz / 20 Hz | 63,3 dB | **63,0 dB** |

Erro máximo contra a convolução em float64, nas 1090 amostras úteis: **2,4 × 10⁻⁴**,
que dá **71 dB** de relação sinal-ruído de quantização — compatível com o passo do
Q15.16 acumulado ao longo de 67 produtos. As 957 amostras além de `nx + nh − 1` vieram
**exatamente zero**, como devem vir. O filtro cumpre a especificação pedida: −0,02 dB em
50 Hz (limite da banda passante, contra 0,1 dB pedidos) e −51,4 dB em 60 Hz (início da
banda de rejeição, contra 50 dB pedidos).

**Um detalhe que valia a pena verificar:** no modo por especificação o projetista **não**
normaliza por `sum(h)`, por decisão de projeto — e mesmo assim o ganho veio unitário
(`sum(h) = 0,99977`, `max|h| = 0,55`), sem chegar perto de saturar o Q15.16. O risco
existe para outros gabaritos, não para este.

**A fila da placa, medida até o fim.** Faltava saber onde o `listen(4)` quebra. Modo
`mesma`, uma placa, N = 1024:

| clientes | ok | mediana | p95 | pior |
|---|---|---|---|---|
| 6 | 24/24 | 604 ms | — | 1,29 s |
| 8 | **64/64** | 517 ms | 1,29 s | **6,39 s** |
| 10 | **80/80** | 519 ms | **4,56 s** | **7,07 s** |

**Nenhuma falha em nenhum dos dois, e nenhuma recusa.** O excesso aparece como cauda de
latência, não como erro: de 8 para 10 clientes a mediana não se move (517 → 519 ms) e o
p95 triplica (1,29 → 4,56 s). É a assinatura do SYN descartado em silêncio com
retransmissão do TCP, exatamente como a leitura do código previa.

**O número que importa para a v1.4:** a vazão travou em **~8 req/s por placa** nos três
cenários — 7,8 com 8 clientes, 8,4 com 10, 8,3 com 2. Não é coincidência: a mistura é
metade convolução (217 ms) e metade FFT (22 ms), média 120 ms, que dá 8,3 req/s. **A
partir de 8 clientes a placa está saturada**, e cliente a mais só acrescenta espera.
Duas placas dão ~16 req/s para a turma inteira.

**Um defeito do próprio teste, achado ao usá-lo e ainda não corrigido.** No modo
`dividir`, `testa_concorrencia.py:228` escolhe a operação com `(c + r) % len(ops)` e
`:348` escolhe a placa com `(c + r) % len(placas)` — o mesmo índice. Com duas operações e
duas placas a correlação é perfeita: uma placa recebe só convoluções e a outra só FFTs,
o que produziu medianas de 1267 ms contra 22,7 ms e não mede balanceamento nenhum. Os
resultados de 8 e 10 clientes acima **não** são afetados: modo `mesma`, uma placa só.

**Decisão do supervisor: a interface está boa.** O Prof. Sanca deu a interface por
aprovada, o que na prática encerra os tópicos 1.3 (biblioteca) e 1.6 (interface
reformulada) do plano. A frente de trabalho passa a ser: deixar a aplicação **e** o
Quartus utilizáveis em todos os computadores do laboratório; levantar o que a placa tem
de ADC e de codec; e escrever o manual do sistema em LaTeX, no Overleaf, com figuras
vetorizadas.

**Levantamento de hardware, primeira volta, feita no repositório.** A DE1-SoC tem o
**LTC2308, 8 canais de 12 bits**, e o IP `adcltc2308_controller` está no projeto — mas a
instância está **comentada** em `ghrd_top.v:571-591`, e o `LEDR` que recebia `CH0` hoje
mostra estado de depuração da FFT e do FIR. Mesmo quando ativa, só `CH0` era ligado. O
**codec de áudio** aparece apenas como declaração de porta (`ghrd_top.v:45-50`, mais o
I2C de controle em `:81-82`): está roteado ao FPGA e o Morphe não o toca. Ou seja, ler do
ADC pelo caminho do Morphe não existe hoje — não há opcode, nem SRAM de captura, nem nada
no servidor.

---

## 21/09/2026 — Primeiro dia oficial: por que a placa 2 não voltava do reboot

**Resultado do dia:** a placa 2 (`172.16.230.52`, `de1soc-02`) volta do reboot com MAC
próprio (`02:00:00:6d:70:02`), responde ao ping e ao SSH, e o console serial tem shell.
Foram **quatro** defeitos empilhados, e o que derrubava a placa era o último — um bug do
próprio Morphe, presente também na placa 1, que **não pode ser reiniciada** até receber
o servidor corrigido.

**1. `allow-hotplug eth0` nunca sobe nesta imagem.** O `printf` do `NOVA-PLACA.md`
reescrevia o `interfaces` com `allow-hotplug`; a imagem é Ubuntu 12.04 com upstart, cujo
`network-interface.conf` roda `ifup --allow auto`. Medido pelo `syslog` do cartão: depois
do reboot de 17/09 13:30 não há uma linha de `dhclient` — a eth0 não era levantada.
Corrigido para `auto eth0`.

**2. O console serial não tinha shell.** O `login:` nunca apareceu porque o autologin do
root roda no `tty1` (`/etc/init/openvt.conf`), inexistente na placa; a serial só
mostrava o eco. Confirmado que o sentido estação→placa funciona parando o U-Boot com
Enter. Getty em `/etc/init/ttyS0.conf` (`start on filesystem`, para subir mesmo que o
resto trave).

**3. MAC no lugar certo: o `ethaddr` do U-Boot.** `printenv` mostrou
`ethaddr=12:34:56:78:90:12` — o kernel recebia o MAC de fábrica e o `pre-up` trocava
depois. `setenv ethaddr 02:00:00:6d:70:02` + `saveenv` (`Writing to MMC(0)... done`).
Teste sem Linux, no próprio U-Boot: `dhcp` → `DHCP client bound to address
172.16.230.52` em 2 s, com o MAC novo. **Isso provou que hardware, cabo, switch e DHCP
aceitavam a placa** — e que o problema estava dentro do Linux.

**4. O servidor no autostart travava o HPS.** Com `init=/bin/bash` (sem upstart) o mesmo
kernel respondia ao ping IPv6 (`fe80::ff:fe6d:7002`) e o `ip -s link` contava RX. Com o
boot normal, o `dhclient` mandava `DHCPDISCOVER` por 5 min sem resposta, o `login`
congelava depois da senha e o diagnóstico no `rc.local` nunca imprimia. Diferença: o
`S20morphe-server`. O `fpga_init()` do servidor zerava quatro PIOs pela ponte lightweight
ao subir — e no boot a FPGA carrega o `soc_system.rbf` de fábrica, em que esses
endereços não existem. No Cyclone V, acesso a endereço sem escravo na ponte HPS→FPGA
trava o barramento L3, sem timeout, e leva junto a Ethernet e o que mais tocar memória
mapeada. Confirmação: renomeando `S20morphe-server` → `K20`, a placa voltou do reboot
com ping, SSH, diag impresso e `login` funcionando.

Em 17/09 o autostart foi instalado com o bitstream do Morphe já programado, então o caso
"servidor + FPGA de fábrica" nunca tinha acontecido. A placa 1 tem o mesmo autostart.

**Validação da correção, à tarde, nas duas placas** (`138ca3e`, de `/opt/morphe`):

| passo | placa 2 (`.52`) | placa 1 (`.24`) |
|---|---|---|
| `morphe-up.sh --deploy` (servidor novo, marca, testes) | 4/4 | 4/4 |
| `reboot` com o autostart ligado | volta; servidor no ar; sem marca | volta; servidor no ar; sem marca |
| `morphe_ping` na placa recém-ligada, sem `morphe-up.sh` | — | [1] [2] passam; [3] `CONV: FPGA nao preparada -- rode ./morphe-up.sh nesta placa` |
| `morphe-up.sh` depois do reboot | marca criada, 4/4 | marca criada, 4/4 |

Os dois cabos JTAG ao mesmo tempo (`DE-SoC [1-2]` = placa 1, `DE-SoC [1-3]` = placa 2),
cada `morphe-up.sh` com o seu `--cable`, e o tether de uma sobreviveu à preparação da
outra. O item "autostart sobrevive ao reboot", pendente desde 14/09, está fechado nas duas.

**Correção (versionada em `138ca3e`, implantada e validada acima):**

- `C/morphe_server.c`: `fpga_init()` não toca mais a FPGA. Os PIOs são zerados em
  `fpga_preparada()`, na primeira operação depois que existe
  `/var/run/morphe-fpga-preparada`. Sem a marca, toda operação devolve o status novo
  `MORPHE_STATUS_FPGA_NAO_PREPARADA` (8) com a mensagem "rode ./morphe-up.sh nesta
  placa"; o `OP_PING` passa a informar `fpga_preparada=0|1`.
- `morphe-up.sh`: depois de `Configuration succeeded`, grava a marca na placa por SSH,
  antes de (re)iniciar o servidor. A marca vive em tmpfs — some no reboot, junto com o
  bitstream. Com `--skip-fpga`, vale a que já estiver lá.
- Cliente: `ServerInfo.preparada`; a escolha automática de placa e a autoconexão ignoram
  placas de fábrica; a janela de descoberta ganhou a coluna FPGA.
- `docs/NOVA-PLACA.md` reescrito no passo 2 (MAC pelo U-Boot, `auto eth0`, hostname nos
  dois arquivos) e com a seção 2.4 (leases herdadas, getty, servidor mínimo para o
  autostart).

**Limpezas feitas na placa 2 durante o diagnóstico, já desfeitas:** o `/etc/morphe-diag.sh`
saiu do `/etc/rc.local` e o `S20morphe-server` voltou nas duas placas depois do servidor
novo. Ficaram, de propósito: o getty na serial (`/etc/init/ttyS0.conf`) e a linha
`source /opt/ros/hydro/setup.bash` comentada no `/root/.bashrc` (herança da imagem; não
era a causa, mas não faz falta).

**Tarde: o aluno sozinho, com duas placas.** Coordenador com `--down` e logout de
verdade; da conta `alunopds`: `--setup-ssh` nas duas placas, `morphe-up.sh` em cada uma
com o seu cabo (`DE-SoC [1-3]` = `.52`, `DE-SoC [1-2]` = `.24`), o tether da primeira
intocado pela segunda, **4/4 nas duas**, cliente aberto. O objetivo de operar a
plataforma só da conta do aluno está cumprido, agora com duas placas. Do coordenador,
em seguida: o cliente abre; e `morphe-up.sh` contra o cabo do aluno para com "o tether
de DE-SoC [1-3] pertence a conta 'alunopds'" sem reprogramar (`44459a9` — antes, o
`kill -0` num processo alheio dava EPERM, o script achava o cabo livre e o Quartus
recusaria o cabo). Não anotado: qual IP cada cliente escolheu; o teste de "cair na
placa parada" com uma convolução em andamento fica para amanhã.

**Miúdos do dia:** `1dc7082` o `--setup-ssh` escreve o bloco `Host <ip>` no
`~/.ssh/config` (ssh e scp avulsos sem senha, medido nas duas contas); `61e3a4d` o
`distribui_ganho()` mede a seção pelo maior `|b|` — o passa-alta 3800/3700 de ordem 13
sai de `recusar` para `ok`, com `|H|` idêntica; o cliente do coordenador quebrou de novo
por um `pip --user` (matplotlib 3.10 exigindo numpy ≥ 1.23), limpo com `pip uninstall`,
e o caso virou seção do PREPARACAO.md.

**Ferramentas que valeram o dia, para a próxima vez:** `screen -L -Logfile` para gravar
a serial; o U-Boot como bancada de teste de rede (`setenv autoload no; dhcp`); o IPv6
link-local (`fe80::` + MAC) como endereço fixo da placa que dispensa DHCP;
`init=/bin/bash` para separar kernel de init; e o `syslog` do cartão montado na estação
como registro do que cada boot fez.

---

## 17/09/2026 — O aluno prepara a placa sozinho; e o tether segura o bitstream inteiro

**Duas medições derrubaram duas crenças anteriores.**

**1. O tether sobrevive ao logout — faltava uma linha.** Em 16/09 ficou registrado que
o tether morria ao encerrar a sessão do coordenador. Hoje, depois de
`sudo loginctl enable-linger coordenador`, o logout foi feito de verdade e o
`pgrep -af quartus_pgm` da conta do aluno ainda mostrava o **PID 5123 — o tether do
próprio `setsid` do `morphe-up.sh`**. Ou seja: o `setsid` nunca foi o problema; o
`logind` é que destruía o escopo do usuário inteiro no logout, e o `linger` impede isso.
O `systemd-run` que se cogitou é desnecessário, e a linha 264 do `morphe-up.sh` fica como
está. A regra "trocar de usuário, nunca encerrar sessão" morreu.

**2. Sem tether para a lógica INTEIRA, não só a FFT.** Depois de desligar a estação (o
que mata o tether — `linger` não sobrevive a um boot), da conta do aluno: a placa
respondia ao `ping` em 1 ms, mas a **convolução dava timeout** e a FFT voltava errada.
Timeout, e não "conexão recusada", é o servidor vivo esperando um `done` que a lógica
parada nunca emite. Um `./morphe-up.sh` devolveu os 4/4. O `.sof` chama-se
`soc_system_time_limited` porque é o bitstream que é time-limited, não o IP da FFT
sozinho. O `INSTALACAO.md` afirmava que "convolução e FIR não são afetados" — corrigido
hoje, no texto da seção 4.3 e na tabela de sintomas.

**O coordenador saiu do caminho crítico.** A premissa de que "programar a FPGA exige
Quartus, logo é sempre do coordenador" não se sustentava: a regra udev do USB-Blaster já
era `MODE="0666"` e o `achar_quartus` do `morphe-up.sh` já procurava em
`/opt/intelFPGA_lite`. O Quartus só estava no lugar errado — dentro de uma home `0750`.
Copiado para `/opt/intelFPGA_lite` (16 GB) com `a+rX`, e o `morphe-up.sh` devolvido ao
grupo. **Validado**: da conta `alunopds`, depois de um desligamento completo da estação e
sem o coordenador entrar, `./morphe-up.sh` achou o Quartus em `/opt`, achou o cabo
`DE-SoC [1-2]`, reprogramou, levantou o tether, reiniciou o servidor e fechou **4/4** —
conv1d com erro 0,00 em 214,0 ms e FFT plana em 21,4 ms. Uma vez por conta é preciso
`./morphe-up.sh --setup-ssh --board <ip>`, porque a chave da placa é por conta.

O preço, registrado porque é real: o `morphe-up.sh` de um aluno reprograma a FPGA e
derruba o tether dos outros. A regra de bolso vira "rodar para começar a aula ou para
consertar uma placa parada, não durante". Se virar problema na prática, a resposta é a
v1.4, não trancar o script.

**Um serviço systemd no boot foi considerado e descartado**, por decisão do estagiário:
ele rodaria ao ligar a estação supondo a placa ligada e na rede, e falharia calado quando
não estivesse. Fica o comando explícito, que uma vez executado não precisa ser repetido —
os outros computadores só abrem o app.

**Fluxo do aluno validado de ponta a ponta**, os seis itens que faltavam de ontem: app
abrindo já conectado (sem digitar IP), convolução, FFT de 1024, IFFT, filtro IIR e
projeto de um **elíptico** (que exercita o scipy do sistema), com bundle salvo na home
dele. `/opt/morphe` continuou só-leitura para o aluno o tempo todo.

**O app do coordenador voltou a abrir.** `numpy 2.2.6` instalado por `pip --user`
sombreava o do sistema e quebrava o scipy com `AttributeError: _ARRAY_API not found`;
`python3 -m pip uninstall -y numpy` devolveu o **1.21.5** de
`/usr/lib/python3/dist-packages`. A conta do aluno tem a mesma armadilha com o
`matplotlib` do `--user`, hoje só um aviso (`Unable to import Axes3D`), ainda não limpa.

**Endurecimento parcial, e por que parcial.** `chmod g-x` no `morphe-up.sh` deixou o modo
`-rwxrw----`: o aluno não executava direto, mas ainda lia e **escrevia** o script —
`bash morphe-up.sh` contornava, e pior, ele podia editar o que o coordenador roda com
sudo. Ficou sem efeito de qualquer forma: com o Quartus em `/opt`, o script foi devolvido
ao grupo de propósito.

**`18531bf` — o comparador mostra as duas referências no bundle IIR.** Veio de uma
pergunta: "por que o erro do IIR é sempre zero?". Porque a referência é o
`filtra_sos_fixo`, que **é a especificação do RTL** — mesma aritmética inteira, mesmo
arredondamento — e num filtro realimentado só serve comparação bit a bit: um LSB de
divergência numa amostra diverge para sempre. Esse zero, porém, esconde a outra pergunta.
`filtra_sos_double()` subiu para o `iir_design.py` (era local do
`compara_professor_fpga.py`, que agora delega) e roda a mesma cascata, com os mesmos
coeficientes já quantizados, em float64. Medido no `iir_lowpass.mrph` de 1024 amostras:
**0 contra o modelo Q15.16 e 1,45e-05 — 0,95 LSB, 103 dB — contra o float64**. A segunda
não mede o custo de quantizar coeficiente: para isso a referência teria de ser o `sos` de
projeto, que o bundle não carrega.

### Tarde: a segunda placa entra em servico, e a v1.4 comeca

**A placa 2 nasceu.** Cartao gravado a partir de `de1soc_sd_20260903.img` com
`dd bs=4M count=1600` — a imagem tem 29,76 GiB e o cartao 29,1 GiB, mas so os primeiros
6,25 GiB carregam dados, entao copiar ate o ultimo setor usado resolve o tamanho e corta
o tempo para um quinto. Procedimento inteiro em `docs/NOVA-PLACA.md`.

**O conflito de MAC era real, e foi medido:** as duas placas mostravam
`12:34:56:78:90:12`. O `.link` do systemd **nao funciona** nesta imagem — quem configura
a rede e o ifupdown. O que resolveu foi `pre-up ip link set dev eth0 address ...` no
`/etc/network/interfaces`. A placa 2 subiu com `02:00:00:6D:70:02` e o DHCP deu
**172.16.230.52**, endereco diferente do da placa 1 — prova de que a troca surtiu efeito.
Os aliases de fabrica `192.168.1.123` e `192.168.0.123` sairam junto: vinham identicos
nas duas e colidiriam por IP tambem.

**`instala-autostart.sh` estreou**, pelo caminho do init.d, depois de meses escrito e
nunca executado. A placa 2 fechou **4/4** (conv1d 0,00 em 213,6 ms; FFT plana em 21,0 ms).

**Uma armadilha que quase passou por boa:** o `git pull` em `/opt/morphe` dizia
`Already up to date` e nao aplicava nada, porque o diretorio estava em outro branch — o
`cp -a` da instalacao copiou o `.git` junto, com o branch que o clone de origem tinha.
Duas preparacoes rodaram com o codigo velho antes de alguem notar. O sintoma que
denunciou foi o `pgrep` mostrando `.morphe-estado/tether.pid`, o arquivo unico que o
commit novo ja tinha substituido.

**`7744287` — um tether por cabo JTAG.** Preparar a placa 2 derrubava o tether da 1, e
sem tether o bitstream inteiro para em 1 h. Nao era limite de hardware: sao dois cabos,
dois `quartus_pgm`, dois tethers independentes; o estado do script e que era um arquivo
so. Agora e `.morphe-estado/tethers/<cabo>.pid`. **Validado na estacao com as duas placas
ligadas**: preparar a segunda imprimiu "1 tether(s) de outras placas seguem vivos,
intocados", o `--status` listou os dois (PGID 13875 no `DE-SoC [1-2]`, 14011 no
`[1-3]`) e o `pgrep` confirmou dois processos. As duas placas responderam 4/4.

**`030d348` — o cliente escolhe a placa sozinho.** Le a lista
`.morphe-estado/placas`, sonda todas em paralelo com um `OP_PING` e fica com a que
responder mais rapido. O tempo do handshake mede ocupacao porque o servidor e um laco
`accept`/atende/fecha sem thread (`morphe_server.c:1091`): placa livre responde em
milissegundos, ocupada responde quando termina os ~200 ms da operacao em curso. Nao e
alocacao — dois alunos que abram no mesmo instante ainda podem cair na mesma placa —,
mas o aluno deixou de precisar saber que existem duas placas, que era o pedido.

**Branch `estagio/v1.2-ifft` apagada**, local e no remoto, depois de confirmado que não
tinha um único commit fora da principal.

---

## 16/09/2026 — A plataforma sai da conta do coordenador; o tether não sobrevive ao logout

**Instalação de turma em `/opt/morphe`, validada.** Até hoje a plataforma só tinha sido
usada da conta `coordenador`. Medido da conta `alunopds`: a home do coordenador é
`drwxr-x---`, então **nada dentro dela é legível pelo aluno** — nem o clone, nem o
`.morphe-estado/placa` que o cliente lê para abrir já conectado. Era o único bloqueio:
`ping` na placa responde (1 ms) e o `python3` **do sistema** já tem `tkinter`, `numpy`,
`matplotlib` e `scipy`, então o aluno não precisa de venv nenhum.

A plataforma foi copiada para `/opt/morphe` (`coordenador:alunopds`, `u+rwX g+rX o-rwx`,
sem `Quartus/db`, sem `incremental_db` e **sem `.venv`**), com `g+s` nos diretórios para
o grupo sobreviver aos `git pull` seguintes. `./morphe-up.sh` rodado de lá fecha
**4/4**: conv1d com erro 0,00 em 424,4 ms e FFT plana em 21,7 ms.

- **O coordenador passa a rodar o `morphe-up.sh` de `/opt/morphe`**, não da home: o
  cliente lê o IP em `<raiz>/.morphe-estado/placa` e as duas pontas precisam da mesma
  raiz. Se divergirem, o aluno não acha placa e o sintoma **parece ser de rede**.
- Na conta do aluno o app **abre**; o roteiro de operação dentro dele ainda não foi
  exercitado.

**Medido: o tether da licença não sobrevive ao logout do coordenador.** Sobrevive à troca
de usuário. O `systemd-logind` destrói o escopo da sessão inteiro, e o `setsid` que o
`morphe-up.sh` usa não protege contra isso — `pgrep -af quartus_pgm` volta vazio depois do
logout. Até existir correção, a regra de operação é **trocar de usuário, nunca encerrar
sessão**. Correção proposta e ainda não implementada: `loginctl enable-linger` mais
`systemd-run --user --unit=morphe-tether`, que sobrevive por ficar sob o `user@.service`
em vez de sob o escopo da sessão.

**Defeito encontrado, na conta do coordenador: o app não abre.** O
`~/.local/lib/python3.10/site-packages` dele tem **numpy 2.2.6** instalado por
`pip --user`, que sombreia o do sistema; o scipy do sistema foi compilado contra numpy 1.x
e quebra com `AttributeError: _ARRAY_API not found`. A conta do aluno não tem o problema.
Contorno imediato: `PYTHONNOUSERSITE=1`.

**Limpeza do git (`742152a`).** `Quartus/db/` e `incremental_db/` estavam **rastreados**
apesar do `.gitignore` — 987 arquivos de banco de dados intermediário do Quartus. Saíram
do índice; nada foi apagado do disco. Com isso some a trava que proibia `git reset --hard`
na estação, que revertia o `db/` para um estado antigo e corrompia o projeto.

**Documentação técnica do bloco IIR** (item 7 do plano), escrita e **ainda não
versionada**: `docs/iir-em-hardware.html`. Organizada pelo fluxo de execução — o que sai
do computador, o que o servidor faz, o que cada módulo da FPGA calcula e o que volta —,
com a derivação de onde vem cada um dos cinco coeficientes de uma seção, incluindo o
ganho, e duas calculadoras interativas: uma seção amostra a amostra e a cascata seção a
seção, ambas com a aritmética inteira do hardware.

**Achado no `distribui_ganho()`, documentado e não corrigido.** A medida usada é o ganho
em DC (`b0+b1+b2`). Num passa-alta os zeros ficam em `z = +1` e essa soma é **zero
exato**, então a guarda de produto nulo dispara e a distribuição **nunca acontece**.
Medidos: HP 3800/3700 Hz (ordem 13), 3900/3800 e 3950/3900 (ordem 8) todos produzem
`b0 = 0` depois de quantizar. Nada errado chega à placa — o `verifica_viabilidade()`
recusa os três —, mas a mensagem manda distribuir o ganho, que já foi tentado. A correção
é trocar a soma dos `b` por uma medida que nunca zere (`max|b|` ou a norma): qualquer
medida positiva preserva o produto, porque `∏(alvo/gᵢ) = alvoˢ/∏gᵢ = 1`.

---

## 15/09/2026 — Caminho crítico identificado; estágio S_SEL no `iir_cascade`

**Fmax medido, build de 14/09:** `clock_50_1` = **49,11 MHz** (`quartus_sta -t
relatorio_timing.tcl`, modelo Slow 1100 mV 85 °C). Primeiro Fmax registrado do projeto;
daqui em diante toda compilação anota o seu.

**O caminho crítico não era o divisor nem o acumulador.** Os 15 piores caminhos são o
mesmo: `iir_cascade:iir_inst|s[2..3]` → `sy1[9][28]`, `sy1[11][16]`, `amostra[15]`,
com **19,7 ns de lógica** em 20 ns. Era o estado `S_MAC` inteiro num ciclo: mux de
MAX_SECOES entradas selecionado por `s` (nove sinais × 32 bits), cinco multiplicações
32×32, soma de 72 bits, arredondamento, saturação e escrita de volta em `sy1[s]`,
decodificada pelo mesmo `s`. O `Div0`/`Mod0` do `c_idx % 5` não aparece entre os
violadores.

**Correção:** novo estado `S_SEL` copia `sx1[s]`…`ca2[s]` para registradores planos
`op_*`; o `S_MAC` calcula a partir deles. O multiplexador sai do caminho crítico e o
Quartus passa a medir as duas metades separadamente. `iir_biquad_mac.v` e `iir_sos.v`
intocados.

- **Testbench (Icarus, Windows): bit a bit igual ao modelo nos 3 casos.**
- Custo: **35 ciclos por amostra** (eram 24), medido no `tb_iir_cascade`. Em 1024
  amostras a 50 MHz: +0,2 ms. Irrelevante.
- **Sintetizado às 10h: `clock_50_1` = 59,81 MHz, 0 caminhos violados, pior slack
  +3,28 ns.** Um estágio de registro, +10,7 MHz. Recursos: 11.140 ALMs (35%), 30/87 DSP
  (o IIR custou 15: cada 32×32 vira três blocos de 27×27), 29% da memória.
- **Programado com `morphe-up.sh`: `morphe_ping` 4/4** — conv1d erro 0,00 em 214 ms,
  FFT plana em 21,4 ms. O remapeamento não quebrou o que existia.

**Dois defeitos encontrados ao validar, nenhum no IIR:**

1. **`--deploy` não recompilava o servidor.** A placa não tem RTC e acorda em 1970; o
   binário datado de 2026 é "do futuro" para o `make`, que responde "up to date". A
   impressão digital `.fontes.sha256` era gravada em seguida e atestava um binário que
   não correspondia às fontes. Corrigido com `make -B` (`acb5423`).
2. **`IFFT: timeout` — e depois `FFT: timeout` em tudo.** A inversa travava o
   `fft_wrapper` em `S_RECV_WAIT` e só reprogramar a FPGA destravava. Causa: o
   `fft_wrapper.v` do git tinha `source_ready` como registrador que cai a cada amostra;
   o de `~/Documentos/morphe/tcc` — origem byte a byte do `.sof` versionado, sha256
   `92a5dc35…` — tem um `[FIX]` que o torna combinacional (`state == S_RECV_WAIT`).
   **O bitstream versionado sempre foi de um RTL que o repositório não tinha**; hoje
   foi a primeira compilação de ponta a ponta a partir do git, e foi ela que expôs
   isso. O `fft_core` é o mesmo (só CRLF/LF). Correção trazida para o git.
   Encerra a validação de 09/09 de forma honesta: o clone reproduzia o *bitstream*,
   não a *compilação*.

**Recompilado com o wrapper corrigido, 11h: `clock_50_1` = 60,99 MHz, 0 violações.**
`morphe_ping` 4/4 (conv1d erro 0,00 em 217,7 ms; FFT plana em 21,3 ms) e
**`testa_ifft_roundtrip.py`: 0 falhas** — delta espectral com erro relativo 3,1e-5, ida e
volta 6,1e-5, ganho residual 0,99995. **Primeira vez que o repositório se prova de ponta
a ponta:** clone → compila → programa → tudo que existia passa. O IIR está na FPGA
(30/87 DSP), sem caminho de software ainda — é o passo 4.

**Passo 4 do IIR, tarde: `MORPHE_OP_IIR` (6), `handle_iir` no servidor, cliente Python
(`857a5ea`, `56d28fe`). `testa_iir_hw.py` contra a placa: 0 falhas em 4 casos, bit a
bit igual ao `filtra_sos_fixo`** — impulso por uma seção (Chebyshev I), cascata de 11
seções com 1024 e com 300 amostras (o hardware roda sempre 1024; o servidor completa
com zeros), e saturação provocada na ressonância com a flag `extra` = 1. Saturação não
é erro no protocolo: o vetor saturado chega ao cliente com o aviso.

Estado do bloco IIR: passos 0 a 4 prontos e validados em hardware. Faltam a tela do
projetista (5) e o comparador reconhecer o bundle `iir_*.mrph` (6) — software só.

**Passo 5, fim da tarde: tela do projetista IIR e janela "Filtro IIR (FPGA)"** —
`iir_designer_window.py` é o porte da `Iir_filter_window.m` do DSPFinal (aproximação,
tipo, fp/fs/δp/δs/Fs; tipo e ordem; polos e zeros + impulso; freqz), mais o que o
hardware exige: polos **depois de quantizar** sobre o mapa, resposta quantizada sobre
a ideal e o veredito de viabilidade antes de deixar aplicar. `iir_window.py` é a gêmea
da FIR: sinal, filtro, "Aplicar IIR (FPGA)", bundle — e confere a saída da placa bit a
bit com o modelo na hora. Botão "Filtro IIR (FPGA)" no hub. **Escrito e ensaiado sem
placa** (fluxo completo com a resposta simulada pelo modelo); falta rodar contra a
placa e o passo 6 (comparador).

**Passo 6: o comparador reconhece o bundle IIR** (título com "iir": tanto o `Morphe IIR`
da janela quanto o `iir server debug dump` do servidor). A referência **não** é o NumPy
em float, é o `filtra_sos_fixo` — o mesmo modelo do testbench e do `testa_iir_hw.py` —
então o erro esperado é exatamente zero e qualquer LSB é defeito. Ensaiado: bundle da
janela dá erro 0; dump do servidor com um LSB plantado em n=7 é apontado em n=7.

Com isso os seis passos do bloco IIR estão escritos; 0–4 validados na placa, 5 e 6
ensaiados sem placa. **Mesclar na principal só depois de testar 5 e 6 na interface**,
por decisão do estagiário.

**Interface testada no PC Windows contra a placa** (15/09, fim do dia): projetar →
aplicar → *Aplicar IIR (FPGA)* → "bit a bit igual ao modelo" → bundle → comparador com
erro 0. Passos 5 e 6 validados na interface.

**O código do professor contra a FPGA** (`compara_professor_fpga.py`, MATLAB R2024b
neste PC, `dsp_iir_filter.m` do DSPFinal; Butterworth 200/300 Hz, 1/40 dB, 8 kHz,
ordem 13, coeficientes **dele** via `tf2sos` enviados à placa):

| comparação | erro máx |
|---|---|
| FPGA × modelo em ponto fixo | **0 amostras diferentes** |
| FPGA × cascata de biquads em double | 1,7e-3 (0,34% do pico) — o custo real do Q15.16 |
| FPGA × `filter(numz,denz)` do MATLAB | 2,1e-2 (4,0% do pico) |
| forma direta em Python × `filter()` do MATLAB, **mesmo polinômio** | 3,1e-2 (6,1%) |

Duas implementações em dupla precisão do polinômio de ordem 13 dele não concordam
entre si: o polinômio é mal condicionado (13 polos em |p| ≈ 0,98; |H(100 Hz)| = 0,962
pelo polinômio, 0,978 pela cascata). **A FPGA em cascata fica mais perto da resposta
certa do que o MATLAB do professor com o polinômio** — o argumento do cabeçalho do
`iir_cascade.v`, medido. E o projeto dele erra a especificação: −3,28 dB em fp para 1 dB
pedido (`Wn` do `buttord` ignorado); o do cliente dá −1,03 dB.

Ambiente: o `.venv` da estação não tem scipy; a elíptica do `iir_design.py` não roda
lá. O teste usa Chebyshev I por isso.

- Se a multiplicação 32×32 mais a soma de 72 bits ainda
  não couber em 20 ns, o próximo estágio é registrar os produtos no
  `iir_biquad_mac.v`, como o `COMPILAR-IIR.md` já previa. Uma mudança por compilação.
  (Não foi preciso.)

---

## 14/09/2026 (tarde) — Primeira compilação do IIR: não fechou timing

Branch `estagio/v1.3-iir-hw`, commit `b46befe`. A v1.2 foi mesclada nesta branch antes
de compilar, para que o `morphe-up.sh` reenviasse o servidor sozinho quando o
`hps_0.h` mudasse.

Compilado pela interface do Quartus, ~10 min. **0 erros — e timing violado:**

```
Critical Warning (332148): Timing requirements not met
Worst-case setup slack is -0.364   clock_50_1   TNS -12.649
```

O `clock_50_1` tem período de 20 ns. Slack de −0,364 ns significa caminho crítico de
20,364 ns: o projeto fecha em **~49,1 MHz, abaixo dos 50 MHz** exigidos. E o TNS de
−12,6 ns mostra que são dezenas de caminhos, não um.

**O bitstream não foi programado.** Projeto fora de timing pode funcionar na bancada e
falhar de forma intermitente, que é o pior resultado possível numa plataforma didática.

**Suspeito identificado no log da síntese**, ainda não confirmado como caminho crítico:

```
Inferred divider/modulo megafunction ("lpm_divide")
    from "iir_cascade:iir_inst|Div0"  e  "|Mod0"
```

Vem de `Quartus/iir_cascade.v:209` — `case (c_idx % 5)` com `cb0[c_idx / 5]`, onde
`c_idx` é contador de 8 bits em tempo de execução. Dividir por 5 não é deslocamento,
então o Quartus sintetizou um divisor inteiro. Escapou no passo 2 porque **o testbench
valida o resultado, não a frequência**: em simulação o divisor acerta, só que devagar.

**Lacuna de método descoberta aqui, e corrigida:** o `.sta.rpt` do fluxo padrão traz só
resumos — diz o slack e o relógio, nunca os nós. Sem os nós não dá para saber o que
corrigir, e cada palpite errado custa uma compilação. Criado
`Quartus/relatorio_timing.tcl` para extrair Fmax e piores caminhos. **Daqui em diante,
anotar o Fmax de toda compilação neste diário.**

**Pergunta em aberto que muda a conclusão:** não se sabe se a v1.1 já falhava timing. O
`COMPILAR-IIR.md` registrou os recursos do build anterior mas nunca o Fmax, e o
`.sta.rpt` é ignorado pelo git. Se a v1.1 já não fechava, a plataforma vem rodando fora
de especificação desde sempre — o que explicaria o `CONV: timeout` intermitente.

**Ruído descartado:** as linhas de slack −0,77 em `HPS_DDR3_DQ[...]` são da DDR3 do
HPS, pré-existentes, e a análise específica de DDR ao fim do log dá tudo positivo
(Write 0,243 / Read Capture 0,234). Nada a ver com o IIR.

**Também em 14/09:** decidido manter a truncação do `conv1d.v` como o autor escreveu,
em vez de aplicar o arredondamento que derrubaria o erro de 521 para 25 LSB. Registrado
no `RESSALVAS.md` item 3 como escolha, não como pendência.

---

## 14/09/2026 — Versão 1.2: preparação da placa em um comando

**Validado em hardware**, placa `172.16.230.24`, estação LABPS-47723.

Resultado final do `morphe_ping`, pelo `./morphe-up.sh`:

| teste | resultado |
|---|---|
| 1 — TCP alcançável | porta 5000 aceita conexões |
| 2 — protocolo Morphe | magic MRPN correto |
| 3 — convolução com impulso | `y == x`, erro `0,00e+00`, 214,1 ms |
| 4 — FFT com impulso | espectro plano (variação 0,0%) em N=1024, 21,2 ms |

Validado em duas etapas. Primeiro as metades separadas; depois **o fluxo completo numa
tacada só**, com `./morphe-up.sh` sem argumento nenhum: achou o Quartus, substituiu o
tether antigo, leu o cabo `DE-SoC [1-2]`, programou a FPGA, achou a placa sem que o IP
fosse informado, conferiu que o servidor dela correspondia às fontes do clone,
reiniciou o servidor e fechou com 4/4. Em seguida o cliente abriu **já conectado**, sem
nenhum endereço digitado.

O que passou a existir:

- **`morphe-up.sh`** — um comando que acha o Quartus, lê o cabo JTAG do `jtagconfig`,
  programa a FPGA mantendo o tether da licença vivo, acha a placa, confere se o
  servidor dela corresponde às fontes do clone, reenvia se não, reinicia o servidor
  e verifica antes de devolver o controle. Também `--setup-ssh`, `--status`, `--down`.
- **Autoconexão do cliente** ao abrir, sem clique. Validada contra placa viva.
- **`C/autostart/`** — servidor no boot da placa, detecta systemd ou init.d.
  **Escrito, ainda não instalado em nenhuma placa.**

**Resultado de usabilidade medido:** a rotina do dia a dia caiu de **9 passos para 3**,
e destes três um é a operação em si — ou seja, a preparação da plataforma saiu de 8
passos para 1. Os sete pontos de conhecimento tácito deixaram de ser do usuário.
Contagem pela mesma regra do "antes", em `LINHA-DE-BASE-PASSOS.md`.

Seis defeitos encontrados e corrigidos no caminho, em ordem de descoberta:

1. **`jtagconfig` escreve por cima da própria barra de progresso.** A linha vira
   `<barra>\r1) DE-SoC [1-2]` e um `^[0-9]` nunca casa. O script dizia "não há cabo"
   com o cabo ali. Cada `\r` passou a virar quebra de linha.
2. **`pkill -f morphe_server` matava o próprio shell remoto**, cuja linha de comando
   continha a string. O `pgrep -f` seguinte tinha o defeito espelhado: daria positivo
   sem servidor nenhum. Passaram a ser `-x`, que casa o nome do processo.
3. **Chave ed25519 não serve para estas placas.** Elas rodam OpenSSH 6.0 (Debian 7);
   ed25519 só existe a partir do 6.5. A chave era gravada e ignorada, sem erro. E a
   recíproca: o OpenSSH 8.9 da estação desabilitou `ssh-rsa`/SHA-1 por padrão, que é
   o único tipo que um sshd 6.0 assina — os dois ajustes só funcionam juntos.
4. **"O binário existe na placa" não prova que ele corresponde às fontes.** O script
   pulava o deploy e rodava contra um servidor de origem desconhecida. Passou a gravar
   na placa o sha256 das seis fontes e comparar. O `RESSALVAS.md` item 1 já avisava.
5. **Recusa educada chegava como queda.** Uma FFT de tamanho errado era recusada com
   `BAD_SIZE`, mas o servidor fechava o socket sem ler o payload já enviado — e fechar
   com dados não lidos faz o kernel mandar **RST em vez de FIN**, descartando a
   resposta de erro. O cliente via `Connection reset by peer`. O `send_error` passou a
   drenar antes de devolver, o que vale para toda operação, não só a FFT.
6. **`morphe_ping` teste 4 mandava 64 amostras fixas**, sobra da época de 128 pontos.
   Passou a perguntar o `fft_n` ao servidor pelo PING, para não envelhecer de novo.

Além disso, a pedido: **teto de 100 bundles `.mrph` por tipo de operação** na placa,
ajustável por `MORPHE_DUMP_MAX`. Antes não havia limite — e cartão SD cheio não falha
na hora, falha na próxima gravação, longe da causa.

**Descoberto e ainda não resolvido:**

- O `PROVENIENCIA.sha256` estava vencido desde 10/09 para `C/morphe_server.c`, e em
  clone Windows falhava nos dez arquivos por causa de CRLF. Corrigido hoje; passou a
  fechar 10/10 nos dois sistemas.
- **A placa mudou de IP sozinha**, de `172.16.103.226` para `172.16.230.24` — DHCP.
  A descoberta automática varria só os `/24` 101/102/103 e não a acharia. Paliativo
  aplicado; a solução real é broadcast UDP no servidor, que é assunto da v1.4.
- **O MAC da placa é `12:34:56:78:90:12`**, o default de fábrica da Terasic. Se as
  cinco placas vieram da mesma imagem, as cinco têm o mesmo MAC e o mesmo hostname
  (`de1soclinux`) — o que **bloqueia a v1.4**, que pressupõe cinco placas vivas ao
  mesmo tempo. **Falta confirmar ligando uma segunda placa**, o que não foi possível
  neste dia. É o primeiro item a resolver antes de começar a v1.4.

---

## 10/09/2026 — IFFT validada, projetista FIR, IIR até o passo 3

- **IFFT validada em hardware.** Sem mudança de RTL: o caminho já existia desligado,
  o IP foi gerado bidirecional e o servidor escrevia zero no PIO `fft_inverse`.
- **Projetista FIR por especificação** publicado e conferido contra o MATLAB.
  **Nunca rodou na placa.**
- **Bloco IIR, passos 0 a 2** — projetista em Python, `iir_sos.v` e `iir_cascade.v`,
  bit a bit iguais ao modelo, validados com 11 seções. Passo 3 (Platform Designer)
  escrito e **não compilado**, na branch `estagio/v1.3-iir-hw`.
- O porte do `dsp_iir_filter.m` revelou **quatro erros no original do professor**,
  todos medidos contra as funções do próprio MATLAB.
- Plano de estágio revisado e preparado para reenvio à Coordenação.

## 09/09/2026 — A plataforma passa a ser reproduzível a partir do repositório

Validado com um **clone limpo do GitHub**, em pasta que nunca existira:
`sha256sum -c PROVENIENCIA.sha256` (10 OK), `gen_hps_header.py --check` (exit 0),
FPGA programada com o `.sof` do próprio clone, servidor recompilado na placa a partir
das fontes do clone, testes passando. conv1d 1024×1024 em ~214 ms, erro 0,00.

Encerra a pendência aberta em 03/09, quando o resultado bom dependia de artefatos
fora do git. Era o objetivo declarado: sair de "funciona só na máquina certa" para
"qualquer pessoa clona e roda".

## 08/09/2026 — Expansão de 128 para 1024 pontos

Concluída, validada e versionada.

## 01/09 a 03/09/2026 — Reprodução da plataforma e linha de base

Reprodução do ambiente como entregue, correções que fazem o servidor compilar, e o
`INSTALACAO.md` reconstituindo o caminho de ligar a placa até a interface gráfica.
As armadilhas encontradas viraram o `RESSALVAS.md`.

**Linha de base de usabilidade medida** (sem métricas de tempo, por decisão do
estagiário): 40 passos na primeira vez, 9 na rotina diária, 4 no melhor caso.
Detalhe em `LINHA-DE-BASE-PASSOS.md`.

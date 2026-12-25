# Lições das revisões (a skill aprende com cada nota)

Regra do usuário (16/11/2026): "a skill tem que se auto aprimorar de acordo com as alterações que vou pedindo, para
a cada edição ficar mais completa e com cada vez menos revisões". **Leia este arquivo inteiro antes de escrever o
plano.txt** e confira o vídeo contra ele antes de entregar. Depois de cada rodada de correções, acrescente aqui o que
virou regra (formato abaixo). Lição que já virou código (script/constante) fica registrada com o nome do ajuste.

Formato: `- **Regra curta** (vídeo, data, nota original resumida) → o que fazer.`

## Enquadramento do Clailton (lote de 7 TD, 14/12/2026) — vale para todos os vídeos

Notas que se repetiram nos 7 reels: "CORTOU A CABEÇA DO CLAILTON" / "CABEÇA DO CLAILTON ESTÁ CORTADA" (quase sempre
em 0,9–2,2 s, no gancho), "CLAILTON A CADA CORTE SUBINDO E DESCENDO, MANTENHA O MESMO ENQUADRAMENTO QUANDO ESTIVER
EM SPLIT SCREEN", "ENQUADRAMENTO DO CLAILTON TÁ ESTRANHO, SOBE E DESCE A CADA CORTE", "O ENQUADRAMENTO TÁ MUDANDO
DE LUGAR, SEM NECESSIDADE", "CLAILTON TÁ MUITO EM CIMA, RESPEITE A SAFE ZONE".

- **Tela dividida = UM enquadramento no vídeo inteiro** → mesmo recorte, mesma escala e mesma altura toda vez que ele
  aparece embaixo da imagem; nada de aberto/fechado nem zoom dentro da dividida. Causa antiga: o `enquadrar_td.py`
  fazia um recorte por tomada pela mediana do rosto daquela tomada (ele se mexe ~400 px no bruto), então cada corte
  trocava a altura e às vezes a escala. Código: `enquadramento_fixo()` no `enquadrar_td.py` (campo `fixo` no
  `enquadramento_td.json`); `TD_ENQ_POR_TOMADA=1` volta ao antigo.
- **Cabeça inteira abaixo da emenda na dividida** → o topo da cabeça no PIOR caso do vídeo (quando ele levanta a
  cabeça) fica abaixo de EMENDA + COSTURA_ALT + 40 = 918 px (`DIVIDIDA_TOPO_MIN`). Antes a cabeça encostava na tarja
  e no desfoque da costura (o rosto ia a 62% da altura sem olhar o topo da cabeça). Se o bruto não deixar a boca
  acima de 1500 px junto com a cabeça inteira, a cabeça vence (aviso no enquadramento).
- **Tela cheia: cabeça nunca cortada e topo abaixo de ~260 px** (cabeçalho do Reels até 250) → `TOPO_CHEIA` 275 px no
  pior caso, boca acima de `BOCA_MAX` 1480 px. Também o aberto é UM só no vídeo inteiro. Bruto fechado (careca perto
  do topo do bruto): o aberto encosta no topo do bruto e APROXIMA até a cabeça descer para 275 px (o "aberto" fica
  com o rosto ~40% da largura). `ZOOM_SEM_FOLGA` (16/11/2026, cortava a careca a 1,25x) está **desligado** (0).
- **Fechado só se couber** → `melhor_fechado()` no `plano_td.py`: topo da cabeça medido no quadro exato a cada
  0,25 s do trecho (as amostras de 0,5 s deixaram passar 254 px), olhos na linha padrão; se nem 1,20x cabe, os olhos
  podem descer até 50 px (`OLHO_TOL`); se nem 1,10x cabe, o trecho fica no aberto. Zoom animado também é achatado
  (`zoom_animado_seguro`). **Com bruto fechado e ele mexendo a cabeça, o vídeo pode sair sem nenhum fechado**
  (Quem Te Faz Perder a Calma e Cansado nas Férias, teste de 14/12/2026): o usuário pôs a cabeça inteira e a altura
  estável acima do zoom ("se for preciso para ficar estável, diminua o zoom"). Não force `FECHADO` nesses vídeos.
- **Olhos estáveis entre cortes em tela cheia** → causas que o código tinha: (1) aberto por tomada (corrigido com o
  aberto fixo); (2) o fechado parado era posicionado pelos olhos do 1º quadro e ele descia ~200 px dentro do trecho,
  então a volta para o aberto pulava (Quem, 40,3 s); agora a referência é a média dos olhos na entrada e na saída do
  trecho (`OLHO_DERIVA_PULO`). 
- **Conferência que reprova** → `scripts/enquadramento_qa.py` (roda no `td.py finalizar`): mede no MP4 a cada 0,33 s
  o topo da cabeça; reprova tela cheia com cabeça cortada ou acima de 260 px, dividida com cabeça acima de 878 px
  (emenda + desfoque) e dividida com mais de um recorte; avisa boca abaixo de 1500 e olhos que pulam > 120 px num
  corte. Folha `qa/enquadramento.jpg` com os piores quadros (linhas em 250, na emenda e em 1500).
- **Legenda com o aberto mais fechado** → com o rosto a ~40% da largura o queixo chega perto da legenda (y 1175).
  Confira legenda × queixo na folha; se encostar, `leg_y` 1370 na `timeline.json` (ver "Não Assista", abaixo).

## Zoom (Clailton)

- **Zoom entre os cortes SEMPRE, no vídeo inteiro** (Fim do Mundo, 16/11/2026; 6 notas "tem que estar com zoom",
  "zoom entre cortes que nem já fizemos") → nas emendas o Clailton alterna aberto/fechado, **desde que a cabeça caiba
  inteira e abaixo de 260 px** (regra de 14/12/2026, acima, que vence esta). O `ZOOM_SEM_FOLGA` que cortava o alto da
  careca com bruto fechado foi desligado em 14/12/2026. Antes do render confira no `timeline.txt`
  `fechado_do_clailton` e `trocas_de_zoom`; se vier 0 por causa da cabeça (aviso "virou aberto"), está certo.
- Frases de fecho, pergunta ao espectador, provocação e a frase final ("é passar a vida inteira...") pedem fechado:
  ponha `FECHADO @a-b` nelas se o automático não pegou.
- Imagem tirada por nota ("retirar e deixar só o Clailton") → no lugar dela, `FECHADO` naquele trecho.
- **Zoom não fica preso por várias frases** ("após esse corte volte o enquadramento para o original") → o fechado
  dura até a emenda seguinte; `FECHADO @a-b` só na frase curta, e `ABERTO @a-b` onde ele pediu o original.

## Imagem certa para a fala

- **Abertura com notícia = recorte de jornal animado** (Fim do Mundo, nota em 0:00: "recorte de uma notícia e uma
  animação destacando os textos importantes") → manchete REAL (texto e fonte) num papel, marca-texto amarelo passando
  nas palavras-chave no tempo da fala. Modelo: `_trabalho/Reels_Clailton_TD_Fim_Do_Mundo/recorte_noticia.py`
  (gera mp4 1080x768 para `TOPO @0 arquivo "..."`). Site com anúncio por cima da manchete: monte o recorte em vez do print.
- **Cena que o espectador reconhece na hora vale mais que vídeo genérico.** Quando a fala cita algo (Simpsons,
  alarme falso, reserva de dinheiro), procure A CENA exata/icônica: alarme falso → "O menino que gritava lobo";
  reserva financeira → Breaking Bad, Walter diante da pilha de dinheiro no depósito; teorias malucas → o "cara dos
  aliens" (Ancient Aliens); ler/estudar → Matilda com pilha de livros; dinheiro na mão → Jordan esticando a nota de
  dólar (WOLF-03 ~85 s). Pergunte "que cena do consciente coletivo é essa?" antes de aceitar um vídeo de banco.
- **Imagem sem relação clara com a frase sai** (notas: "nada a ver com nada", "não entendi essa imagem",
  "entrou no momento errado e sem contexto") → se você não consegue dizer em 3 palavras por que a imagem está ali,
  deixe o Clailton (com zoom).
- **Sequência de exemplos = uma imagem por exemplo** (nota "tem gente passando horas... usar mais imagens") → lista
  falada (podcasts, vídeos, teorias / correr, academia, comer bem) ganha uma cena por item.
- **Saúde = gente se cuidando** (nota "galerinha correndo, se exercitando, comendo bem"), não hospital.
- **Não use imagem que mostra o contrário ou o problema quando a fala é sobre a solução.**

## Enquadramento do B-roll

- **O momento icônico da cena tem que estar no quadro e no tempo** (Jordan: "corta exatamente no momento mais
  icônico, quando ele mostra a nota de dólar") → escolha `t=` para a ação principal cair dentro do trecho usado e
  prefira `cheia` com o assunto centrado; não entre na dividida antes da hora.
- **Cena larga (navio, multidão) em `dividida`**, com o trecho em que a ação aparece inteira (navio vindo na praia).
- **Notícia/print em `dividida` corta o texto** → TV/celular com alerta: use o close do celular em tela cheia.
- Nota "desenquadrado" = recorte pegou parede/canto/meio de rosto. Olhe a folha de candidatos pensando no 9:16 final.
- **ENQUADRAMENTO É O ERRO Nº 1 (v2 do Fim do Mundo: 9 notas "desenquadrado", "ficou uma merda")** → NÃO confie
  no reenquadramento automático nem em `foco=` no escuro (o `foco=0.2` estragou uma cena que estava boa na v1).
  Para toda cena que não é vertical nativa: monte a folha do QUADRO INTEIRO com régua (`scripts/quadros_inteiros.py`),
  decida o centro x do assunto e o segundo exato da ação, e corte com `scripts/recorte_manual.py` (sai já 1080x1920
  ou 1080x768; no plano vira `arquivo "..."`). Regra de largura: na `cheia` cabem só ~32% da largura de um 16:9 —
  assunto mais largo que isso (celular + mão + texto, duas pessoas, mesa com dinheiro, carteira nas duas mãos,
  Forrest + corredores) vai em `dividida` (cabem ~79%). Fonte abaixo de 720p em cheia fica borrada: use dividida.
  Cena com corte no meio (troca de plano) → encurte a linha do plano para caber no plano bom.
- **O momento icônico tem que cair DENTRO do trecho** (Jordan: 2 versões sem mostrar a nota) → olhe o quadro em
  10/50/90% do trecho usado; se a ação está depois, mude o início.
- **Cena que já foi aprovada numa versão não muda na seguinte** ("na v1 estava bem enquadrada, agora você cagou") →
  só mexa no que tem nota.
- **"Momento icônico" = o quadro exato, não o plano** (Jordan, 3 versões: "mostra a cédula com tudo e olha pra
  câmera") → faça tira de quadros a cada 0,2 s, AMPLIADA no assunto, e escolha o trecho em que a ação está no auge
  Não basta a cena certa: tem que ser o segundo certo. **Montagem "Visuals" (acervo) corta as cenas antes do auge**
  (Fim do Mundo, 5 versões: o WOLF-03 termina o plano do Jordan ANTES de ele mostrar a nota; tentar ajustar o tempo
  só congelou a imagem) → quando o usuário pede um momento específico, use a cena ORIGINAL do filme (YouTube,
  "<filme> <cena> scene"), não a montagem. Jordan com a nota: `VXi7kwaXA3w` 29,6–31,0 s (mesa + close da cédula),
  em `dividida`. Clipe mais curto que o trecho da fala CONGELA: confira a duração.
- **Cena com duas pessoas que brigam = as duas aparecem** ("eu quero que o cara apareça também") → se elas estão em
  planos separados, faça DUAS linhas no plano (um recorte para cada um), uma por meia frase.
- **Vídeo fraco não fica muito tempo na tela** ("corta já aqui, não ficou bom para passar tanto tempo") → cena
  genérica no máximo ~1,5 s.
- **Legenda não pode cair no rosto** ("a legenda ficou no rosto do Clailton", v3 e v4) → a causa REAL foi a tela de
  legenda que começa na `dividida` (posição alta, na emenda) e continua depois que a dividida acaba. Antes de
  renderizar rode `scripts/legenda_no_rosto.py T` (sai 1 se achar) e termine a linha da dividida antes da 1ª palavra
  da tela (ex.: `@240-244` → `@240-243`). Fechado (zoom) também desce o rosto: confira o quadro.
- **Simpsons = família/Homer reconhecível**, não a usina ("não fez sentido"; "nenhuma imagem com o Homer?").

## Corte e legenda

- **Pausa antes de frase que começa com silêncio** ("depois de melhorar suas vidas demorou a cortar") → meça a onda e
  use `INICIO n i@t` com t no começo real da voz; `FIM n i@t` no fim real da palavra anterior.
- **Estalo/respiro no começo do corte** ("o começo desse corte ficou estranho") → `INICIO n i@t` depois do estalo.
- **Pontuação errada na legenda** ("Rotina. Não foi uma pergunta") → confira `?` nas telas que não são pergunta.

## Som e final

- **REGRA FIXA (usuário, 22/12/2026): a CTA final nunca corta a música**, em TD, NV e ES. A faixa segue até o último quadro com
  fade só no 1,5 s final. Vídeo pronto com CTA muda: `reels-novela-clailton/scripts/musica_na_cta.py`.
- **Fim sem congelar** (22/12/2026, Cansado v4: "o final ficou esquisito e cortou travado"): nunca segurar quadro parado antes
  da CTA. Use a continuação real do bruto depois da última palavra e escureça em ~7 quadros para a tela preta.
- **B-roll de frase poética** (22/12/2026, Cansado v4): a cena tem de encenar a frase com uma pessoa vivendo aquilo (homem sob a
  fachada que cai em "beijado pela catástrofe", homem dançando sozinho em "dançado com o coração partido"); paisagem genérica foi
  reprovada. Objeto citado aparece literal: "poema com manchas de café" = papel escrito, já manchado, com texto em português.
- **TD sai COM música já na v1** (16/11/2026: "quero que você já coloque a música") → trilha da biblioteca Spotclai,
  `C:/Render/_trabalho/_trilhas/escolher_ini.py` para a virada cair no "mas" forte, `trilha.py` (voz até -0,1 dBTP,
  música 10 dB abaixo, continua na CTA).
- **Trilha de TENSÃO/MISTÉRIO/SUSPENSE e DUAS músicas** (Fim do Mundo v2: "a música não casou bem") → 1ª metade com
  uma faixa tensa (ex.: SoLaTiDo - Suspenseful and Tense Orchestra, Bravokod) até a virada que o usuário marcar,
  transição logo depois da palavra da virada e a 2ª faixa segue até o fim. **Transição = troca GRADUAL entre as
  músicas, sem efeito** (v3: o whoosh foi reprovado, "muito forte, faça mais suave e gradual"): 1ª faixa some em
  ~4 s e a 2ª entra em ~3,5 s, cruzando na palavra. Monte um único wav (cada parte em -20 LUFS, `amix normalize=0`) e passe para `trilha.py`
  com início 0; o `trocar_cta.py --musica` usa o mesmo wav. Modelo: `_trabalho/Reels_Clailton_TD_Fim_Do_Mundo/trilha_duas.wav`.
- **CTA antiga (digitada) não vale mais** ("aqui está a cta antiga") → depois da trilha, troque pela CTA "me segue"
  (`reels-novela-clailton/scripts/trocar_cta.py`), como nas novelas.

## Pegada "tela dividida com legenda da novela" (Os 3 Tipos de Pessoas, v3, 30/11/2026)

- **Referência do Igor: instagram.com/p/DgK8c4hBzoo** ("faça a edição nessa pegada") → TODO B-roll em `dividida`
  (nenhuma imagem em tela cheia), abre com imagem em cima, Clailton em tela cheia no resto, legenda da NOVELA
  (linhas pequenas + palavra-chave grande, âncora tipo "NÍVEL 1"/"TIPO 1") em vez da legenda de 1 linha/tarja.
  Na imagem: bloco colado em cima da emenda (base ~y 746) e âncora parada acima dele; no Clailton: âncora e bloco no
  peito, abaixo do queixo. Bloco que atravessa a troca imagem/Clailton muda de lugar junto com a troca. Modelo
  pronto: `_trabalho/Reels_Clailton_NV_VSM_Os_3_Tipos_De_Pessoas_Que_Vencem/td_v3/legenda_td_novela.py` (roda
  depois do `legenda_td.py` e sobrescreve o legenda.ass) + `medir_queixo.py` / `checar_rosto.py` na mesma pasta.
- **Legenda no rosto no Clailton em tela cheia** (nota 00:09.3, "algumas legendas estão ficando no rosto") → o queixo
  calculado pelo enquadramento erra (ele se inclina para a frente; o fechado é mais justo do que o retângulo diz).
  Meça o queixo NO VÍDEO renderizado (YuNet, percentil 90 por plano), legenda/âncora ≥ 40 px abaixo, e confira com
  o detector depois do render. Frase curta num fechado muito justo (rosto enchendo a tela): troque para `ABERTO`.
- **Bruto com rotação só no metadado (display matrix -90)**: o `enquadrar_td.py` lê 3840x2160 mas o ffmpeg entrega o
  quadro já girado; o rosto "não é achado" e o enquadramento sai lixo ("bruto fechado 115%"). Use o arquivo
  `_deitado` (sem metadado: a rotação automática acha 90°) trocando `arquivo` no `transcricao.json` antes do montar.

## Números grandes e alinhamento (Fórmula Ridiculamente Simples v2, 01/12/2026)

- **NUMERO só cobre o número** (notas "faltou a palavra TEORIAS / PROTÓTIPOS / DE ACERTO / PODE ERRAR") → a legenda some
  enquanto o NUMERO está na tela; `NUMERO @51-53 "3.000"` escondeu "teorias". Faça o NUMERO só nos índices do número
  (`@51-52`) e deixe a palavra seguinte na legenda. "100 pode errar 99" = dois NUMEROs (`@277-277 "100"`, `@280-280 "99"`).
- **O WhisperX erra o tempo de número falado** ("3.000 demora a aparecer", "os números precisam aparecer antes": até
  1,4 s de atraso; "5 .127", "0 ,02%", "50 %" alinhados num ponto só) → antes do plano, confira cada número e a palavra
  depois dele pela energia do áudio (`audio_corte16k.wav`) e por faster-whisper com word_timestamps na janela; corrija
  `inicio`/`fim` em `palavras_corte.json`. "Aproximadamente" antes do número também ganha legenda própria.
- **NUMERO em plano fechado cai na boca** ("texto na cara do Clailton") → `ABERTO` no trecho do NUMERO.
- **Bruto fechado + fechado 1,25x corta a cabeça** ("enquadramento ruim" em 2 planos seguidos) → `ABERTO` nesses planos (desde 14/12/2026 o código já faz isso sozinho: `ZOOM_SEM_FOLGA` desligado).
- **Corte do `apertar.json` comeu o fim da palavra** ("cortou antes dele terminar a frase": "um por cen-") → tire o
  silêncio forçado que começa antes do fim real da voz e remonte com `montar_corte.py --manter-palavras`.
- B-roll trocado por nota: "tentam absurdamente" = skatista que tenta a manobra e cai; "para cedo demais" = a
  ilustração clássica do minerador que desiste perto dos diamantes; "repetir a mesma coisa mil vezes" = hamster na
  rodinha. Forrest parando e Feitiço do Tempo (despertador) foram reprovados como "sem conexão".

## Não Assista + Síndrome de Alice v2 (CTA live, 01/12/2026)
- **"As legendas estão tapando a boca dele"** (legenda a 1175 px no fechado cai na boca/queixo) → `leg_y` 1370 e
  `leg_larg` 660 na `timeline.json` (o `legenda_td.py` lê; `y` numa tela muda só ela). Em B-roll com rosto na altura
  da legenda (pai com o filho no ombro), `y` 1440 só nessas telas. Confira legenda x boca nos planos fechados.
- **"Aqui o B-roll já pode sair"**: a regra da lasca (`MIN_LASCA`) esticou a imagem por cima da frase seguinte ("chega
  no trabalho") até a próxima emenda. A imagem sai na emenda ANTES da frase nova, mesmo que sobre < 1 s de Clailton.
- **"Esse corte ficou estranho, descarte ele"**: a `dividida` terminou 0,23 s depois de uma emenda (dois cortes
  seguidos, com o Clailton cabisbaixo no começo da tomada). A imagem termina na emenda; a cabeça baixa antes da fala
  sai do segmento (tirar quadros do começo no `corte.json` e deslocar `palavras_corte.json`).
- **"B-roll fora de enquadramento"** (Forrest parando cortado na borda e sem cabeça na faixa) → `recorte_manual.py`
  com o cx no personagem. **"Escolha um B-roll que caiba no enquadramento"**: para tela cheia, Pexels vertical
  (`?orientation=portrait`) já vem 9:16 inteiro.
- **"Cortou antes de terminar a frase"** ("movimen-"): o `src_out` ficou antes do fim da voz (−17 dB no corte) →
  estender o segmento até a voz cair (< −40 dB).
- **Música "quase não dá pra ouvir e não é constante"** (Solas Slowed, com quedas) → medir a faixa no trecho usado
  (ebur128 de 3 s: variação p10-p90 ≤ 3 dB e sem queda > 3 dB) antes de escolher.

## Vídeo horizontal nunca com fundo desfocado (usuário, 17/12/2026, O ChatGPT Levou 2 Meses)
"não faça isso de colocar o vídeo e fundo desfocado com o mesmo vídeo, se o vídeo não for vertical, divida a tela como
os outros b-rolls." B-roll horizontal (16:9) vai na faixa de cima da tela dividida (`dividida` no plano); tela cheia só
para vídeo que é vertical de verdade. Nunca o próprio vídeo ampliado e desfocado atrás dele.

## 21/12/2026 (Como Fazer Você Odiar O Que Funciona, v2 -> v3)
- "Muito tempo mostrando apenas o Clailton": nenhum trecho só com ele passa de ~5 s; alterne B-roll em tela cheia
  (vídeo vertical), tela dividida (horizontal) e Clailton no vídeo todo. Na v3: só Clailton 32% do tempo (era 62%).
- "Cortou o final de 'produtos'": confira o fim de cada trecho na onda do som; o "s" final e a sílaba fraca ficam abaixo
  do limite do corte. Estenda até a soltura (na v3 mais 4 finais estavam comidos: barato, pessoas, sociais, Cadillac).

## 25/12/2026 (A Pirâmide de Maslow, v4 -> v5)
- "Deixe somente o vídeo do cara andando sozinho na rua de noite": "chegar em casa são e salvo numa rua deserta" é UMA
  cena só (PES-11 do acervo, tela cheia, sem corte). Não picar a mesma frase em duas imagens.
- "Uma imagem melhor para representar a caridade": caridade = cena de doação que se entende na hora, com rosto (homem
  sorrindo que põe dinheiro no copo da menina, comercial Unsung Hero), nunca close só de mãos.
- "Desenquadrou o rosto do Clailton": em tela cheia, medir a cabeça no trecho INTEIRO (ele inclina para o lado) e
  escolher o x do recorte para o movimento todo caber, mantendo escala e altura.
- "Vídeo épico de alguém chegando no topo": topo/auge = subida até o pico (voo FPV) + pessoa no cume (Pexels 31176031).
- CTA ditada por ele na nota entra como ele escreveu, só com a ortografia certa.
- Correção sem o projeto original (PC de render desligado): refazer só os trechos por cima da versão pronta, com o
  áudio copiado, e comparar quadro a quadro para provar que o resto não mudou.

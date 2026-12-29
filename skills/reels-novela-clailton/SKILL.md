---
name: reels-novela-clailton
description: Edita reels no estilo NOVELA do Instagram do Clailton (Legacy Educação) a partir do bruto 4K horizontal e do roteiro — decupagem das tomadas, faixa de imagem 5:4 com barras pretas, legenda SF Pro Text Black em telas com destaque maior entrando sozinho (desfoque + queda, sombra v3 em camadas, layouts centro/esquerda/escada), âncora em enumerações e CTA final em motion "me segue" (voz gravada do Clailton, lettering com câmera, botão Seguir com mouse e clique; aprovada em 12/11/2026, `assets/cta_me_segue.mp4`) no lugar da antiga CTA digitada. Modo rápido — scripts fazem transcrição (GPU), decupagem, corte, alinhamento de palavras, comparação fala x roteiro, render e conferência; o próprio orquestrador revisa a decupagem e escreve a legenda (agentes só em lote e com prazo). Entrega 1080x1920 em qualidade máxima. Use sempre que o pedido for editar/legendar um reel "NV"/"novela" do Clailton, arquivos Reels_Clailton_NV_*, "edita igual ao reel do PHD", "estilo novela", "legenda com barra preta em cima e embaixo", ou refazer um reel nesse formato.
---

# Reels NOVELA — Clailton

Padrão tirado, quadro a quadro, do reel de referência "Você quer ficar rico? Então torna-te
um PHD" (e conferido em outras duas edições da equipe). **Tudo o que foi medido está em
`referencia/estilo-novela.md`** — leia antes de mexer em qualquer parâmetro. Telas da
referência: `referencia/telas-referencia.jpg`. Legendas de exemplo no formato compacto:
`referencia/legenda-aprovada-video1.txt` (aprovada pelo usuário) e `referencia/legenda-video2.txt`.

## O entregável

| Item | Padrão |
| --- | --- |
| Formato | 1080×1920, 29,97 fps, H.264 High **CRF 18** preset slow (era CRF 10; em 28/09/2026 o usuário achou pesado demais: 1,2 GB em 2:42), yuv420p BT.709, AAC 320k — o usuário pediu **qualidade máxima, sem comprimir** |
| Imagem | faixa 1080×864 (5:4) centrada, barras pretas; recorte fixo tirado direto do 4K (só redução), **altura cheia do bruto: só as laterais saem** |
| Corte | tomadas escolhidas, sem tropeço. **Corte colado, ritmo JUSTO** (usuário, 11/10/2026, nas notas da Sala de Revisão: "os cortes no geral estão estranhos, a versão antiga estava melhor"; pausas de 0,46–0,56 s = "demorou a cortar, ficou um gap"; uma de 0,24 s = "ficou certinho"): pausa voz a voz até 0,30 s fica; maior vira **0,22 s** (`RITMO_JUSTO`, o mesmo da tela dividida). As proteções de borda continuam (`borda_voz.cauda`, `estende`, `quieto`): a palavra não é comida, que era o defeito do corte de 28/09 (toda pausa ≥ 0,12 s saía e a borda cortava a soltura da vogal). A regra de 09/10 (pausa natural até 0,55–0,90 s intacta) foi reprovada; só com `--ritmo-natural`. Música: **já na v1** (regra abaixo, "Trilha na primeira versão") |
| Legenda | SF Pro Text Black, caixa-alta, telas de 1–3 linhas inteiras, **só o destaque entra sozinho e maior**, sombra v3 |
| Final | **CTA nova "me segue" (usuário, 12/11/2026, aprovada como `cta-me-segue-v3`)**: ~0,45 s depois da última palavra, corte seco para a CTA em motion `assets/cta_me_segue.mp4` (5,35 s usados; cópia em `Desktop\RENDER\CTA Me Segue (aprovada)`; projeto em `Motion Designer/videos/cta-me-segue-v3`). Voz gravada do Clailton "Talvez você nunca mais me veja por aqui, mas se você deseja evoluir a cada dia, me segue", lettering palavra a palavra com câmera, botão Seguir + mouse + clique. A música continua por baixo da voz da CTA e some no fim. Entra pelo `trocar_cta.py` (passo 5b). A CTA digitada antiga (tela preta + teclado) só se o card pedir |
| Voz | render da voz em −16 LUFS, pico −1 dBTP, limitador suave só nos picos; **na mixagem com a música a voz sobe por ganho até o pico −0,1 dBTP** (05/11/2026, ver "Trilha na primeira versão"). Ruído externo / gravação "quente" / pedido de "tratar o áudio": **Adobe Podcast** (seção abaixo) |
| Pasta | `Reels Editados/` na raiz do projeto, `<nome do bruto> - EDITADO.mp4` |
| Trabalho | `_trabalho/<slug>/` na raiz do projeto (transcrição, decupagem, legenda, QA) |

## Regras do usuário de 15/12/2026 (valem para TD, NV e ES; ler antes de editar)

Palavras dele: "acabamos tendo que pedir mais uma variação e gastar mais tokens para corrigir um erro que VOCÊ cometeu".
Conferir cada item ANTES de entregar a v1:
1. **Enquadramento não sobe nem desce a cada corte** (mais comum na TD): a altura do Clailton (olhos/cabeça) fica igual
   em todos os planos do mesmo tipo (aberto com aberto, dividida com dividida). Nada de recorte novo por segmento que
   desloque a cabeça. Conferir numa folha com o 1º quadro de cada plano lado a lado.
2. **Respiro de tela: o bruto já vem enquadrado na distância certa.** Não aproximar demais: zoom/crop só o necessário
   (o fechado do zoom nos cortes é leve) e nunca a ponto de cortar o Clailton quando ele se mexe (mãos, cabeça, ombros),
   principalmente na TD. Na dúvida, mais aberto.
3. **Nenhum quadro do Clailton entre dois B-rolls** ("aparece por 1 milissegundo"): B-rolls seguidos encostam no
   quadro exato; buraco menor que ~1 s entre eles vira emenda direta. Conferir quadro a quadro nas trocas.
4. **B-roll com sentido e sem repetir** (TD): cada imagem mostra o que está sendo dito naquela frase; nenhum B-roll
   (nem a mesma cena/fonte) se repete no vídeo, salvo se o roteiro pedir e couber no contexto.
5. **NV enxuto:** B-roll só quando ele cita figura/personalidade relevante, livro, marca/empresa grande, fato histórico,
   filme/série/novela/notícia, ou conta uma historinha/fábula. Fora isso, só o Clailton (ver "POUCO B-ROLL NOS NV").
6. **Sem respiros e silêncios** (nem longos, nem médios): cortar. Única exceção: silêncio que acompanha um gesto que
   combina com a fala (ex.: "silêncio" com o dedo na boca); só nesse momento. Conferir a lista de pausas do corte.
7. **Adobe Podcast: Fala 0%, Música 0%, Fundo 0%** (com o Enhance ligado). Tratamento aplicado sem deixar a voz
   robótica/artificial. Nunca 100% nem os antigos 50/10/10.
8. **Cabeça inteira:** o Clailton nunca tem a cabeça cortada pela legenda nem pelo B-roll que fica acima dele (tela
   dividida: a imagem de cima não pode descer sobre a cabeça; topo da cabeça sempre visível).
9. **Nenhum texto sobre o rosto:** legenda, CTA, aviso ou qualquer texto nunca cobre o rosto do Clailton, nem a boca nem
   o queixo. Se nesse trecho o texto ficaria em cima dele, desça todos os textos do trecho para uma posição fixa mais
   abaixo no vídeo (só nesses casos; respeitando a área segura do Instagram). **No NV, "mais abaixo" continua DENTRO da
   imagem** (regra 15). Vale também para o B-roll: o texto não
   cobre o rosto das pessoas/assuntos que aparecem na imagem. Conferir numa folha de quadros (um a cada ~2 s) antes de entregar.
10. **Música sempre abaixo da voz:** audível, mas nunca no mesmo volume da fala do Clailton, em nenhum trecho
    (trecho em que a música cresce: nivelar a trilha com `reels-novela-clailton/scripts/nivelar_musica.py`, para ficar ~10 dB abaixo da voz o vídeo
    todo). Voz baixa: subir a voz (ganho até -0,1 dBTP), nunca deixar a música competir.
11. **Revisão obrigatória antes de subir em qualquer lugar** (Sala, Drive, Notion, Frame.io): assistir/conferir o vídeo
    final contra TODOS os itens desta lista (folha de quadros a cada ~2 s, trocas de B-roll quadro a quadro, lista de
    pausas, volume voz × música por trecho). Achou erro: corrige antes. O objetivo é não precisar de v2 por erro nosso.
12. **Texto na tela no tempo da fala:** cada palavra/tela de legenda aparece exatamente quando é dita (nem antes, nem
    depois) e sai quando a fala dela termina; a duração vem da fala, não de um tempo fixo. **Nenhuma palavra dita fica
    sem aparecer** (comparar a legenda com a transcrição do vídeo final, palavra por palavra). Conferir sempre ao finalizar.
13. **B-roll entra e sai no começo/fim de uma palavra**, nunca no meio dela.
14. **Corte colado na palavra:** cada corte acontece logo que a palavra termina e o trecho seguinte começa logo no início
    da próxima palavra. Nada de sobra de silêncio antes do corte (nem ~1 s, nem um pedacinho), que deixa o corte estranho.
    Conferir as emendas na onda/transcrição do vídeo final.

15. **(usuário, 18/12/2026) Texto nunca sai do quadro do vídeo para a parte preta.** No NV a imagem é a faixa 1080×864
    (y 528 a 1392 em 1920): toda tela de legenda fica inteira dentro dela (topo ≥ ~548, base ≤ ~1372 com sombra). A saída
    antiga "posição fixa mais baixa" (y 1320-1480) caía na barra preta e foi reprovada. Texto que bateria no rosto vai
    para a área livre da imagem (abaixo do queixo se couber, lateral oposta ao rosto), letra menor ou telas mais curtas.
    Só a tela da CTA final (toda preta) fica fora dessa regra. Mesmas palavras dele: "nenhum texto pode tapar a cara de
    nenhuma pessoa no video" e "as músicas não podem ficar muito altas para não competirem com a voz do Clailton"
    (música 14 dB abaixo no mínimo; abaixar onde chegar a menos de 10 dB da voz).

**Conferência automática (obrigatória antes de subir; usuário 15/12/2026):**
`"$P" ~/.claude/skills/reels-novela-clailton/scripts/conferir_regras.py <T> "<final.mp4>" --voz "<sem_musica.mp4>"`
confere sozinha as regras 1–14 no vídeo PRONTO (olhos entre planos, cabeça cortada, piscada entre B-rolls, B-roll
repetido ou no meio da palavra, silêncios pelo som da voz, sobra nos cortes, Adobe, texto sobre rosto do Clailton e das
pessoas do B-roll, música x voz por segundo, legenda atrasada/adiantada e palavra dita que falta na legenda) e gera
`T/qa/regras.txt` + `folha_regras_NN.jpg` (quadro a cada 2 s, rostos em verde, texto no rosto em vermelho).
Código 3 = REPROVADA: corrige e roda de novo; nunca sobe reprovado. Exceção combinada com o usuário vai em
`T/silencios_ok.txt` (silêncio com gesto) ou `T/regras_ok.txt`. Os itens "CONFERIR" (sentido do B-roll) são olhados por você.

**Portão:** o primeiro vídeo de um lote é sempre mostrado ao usuário para validar e lapidar
ANTES de editar os outros. Regra global do usuário: testar a legenda no trecho de fundo mais
claro e mostrar antes de gerar em lote (`qa/fundo_mais_claro.png` sai da conferência).

**Enquadramento (regra do usuário, 28/09):** o recorte fica **fixo** no vídeo todo. Só
reenquadre um trecho se o rosto do Clailton **sair do quadro ou for cortado** pela borda;
fora isso, qualquer reenquadramento é desnecessário. Mudança de zoom da câmera no bruto é
proposital: não iguale o tamanho do rosto nem ofereça "aproximar o trecho".
O `enquadrar.py` só desliza o recorte de uma tomada (`crops_segmento`) quando o rosto fica a
menos de 3% da borda lateral.

**Nunca cortar em cima nem embaixo (regra do usuário, 30/09/2026):** a faixa usa a **altura
cheia do bruto** (zoom 1; do 4K sai 2700×2160). O que o usuário deixou enquadrado na vertical
é intencional — no "Ou você aumenta o seu sacrifício" o zoom automático (rosto a 23% da faixa)
cortou o caderno com as anotações na mesa e foi reprovado. A skill só escolhe a posição
**horizontal** (Clailton bem enquadrado, rosto a ~54% da largura). `--zoom` só com pedido
explícito de aproximar.

**Nada na nuvem:** Gemini, ElevenLabs, TwelveLabs e afins não foram aprovados (mandariam o
vídeo do cliente para fora). Tudo roda neste PC.

## Entrada: bruto + roteiro

O usuário manda o **bruto** (arquivo do vídeo) e, sempre que possível, o **roteiro** (texto
colado na conversa, `.txt`, `.docx` ou `.md`). Salve o roteiro em `T\roteiro.txt` (ou copie o
arquivo para `T\roteiro.docx`) ANTES do passo 1. Palavras em MAIÚSCULAS ou *entre asteriscos*
no roteiro = destaque sugerido. Não precisa pedir transcrição: a skill gera a sua (literal, com
tempo de cada palavra, 15 s na GPU).

O Clailton às vezes muda frases e termos na gravação. Regras:
- **A legenda segue o que foi FALADO**, nunca texto que não está no áudio.
- Frase fluente diferente do roteiro (reformulou, trocou termo) = improviso: **fica** como falada.
- Recomeço quebrado, frase interrompida = tropeço: **sai**. O roteiro mostra qual é a frase inteira.
- Trecho do roteiro sem nenhuma frase que fica: procure a tomada (pode ter sido descartada por
  engano). Se ele não gravou, avise na entrega.
- Duas tomadas completas e fluentes: fica a última (padrão), salvo se só a outra bate com o roteiro.
- Grafia de nomes, termos e números: a do roteiro (e `referencia/grafias.md`).
- Deslize que muda o sentido ou palavra estranha ("peça comigo" x "pensa comigo"): confira com
  `ctc_candidatos.py` e **pergunte** ao usuário em vez de decidir sozinho.
- Toda diferença entre o corte final e o roteiro vai listada na entrega: "falou X | roteiro Y".

Sem roteiro, tudo funciona igual (a decupagem usa só a fala). `roteiro.py` roda sozinho no
preparar e no montar quando existe roteiro e grava `T\roteiro_x_fala.txt`:
1. cada frase do bruto x roteiro (quanto cobre), frase que FICA fora do roteiro e trecho do
   roteiro sem frase que FICA (com a frase SAI que o cobre, se houver);
2. depois do corte: TROCOU / FALTOU / A MAIS palavra a palavra, com o `@índice` do corte, e
   os destaques sugeridos pelo roteiro com o índice.

## Economia de tempo e tokens (medido no vídeo 2)

- **Uma conversa nova por vídeo** (ou por lote pequeno). Numa conversa longa, cada chamada
  relê todo o histórico: no vídeo 2 foram ~437 mil tokens por chamada (~5,7 milhões de
  tokens-equivalentes no total). Em conversa nova são ~80–150 mil por chamada, cerca de 3×
  menos. A skill e a memória guardam tudo o que importa.
- **Escolha o modelo antes de começar e não troque no meio**: a troca obriga a regravar todo o
  histórico no cache (~21% do custo do vídeo 2).
- O orquestrador faz a revisão da decupagem e a legenda direto. Agentes só em lote e **com
  prazo**: 6 min sem o arquivo esperado = pare o agente e faça você (no vídeo 2 o legendista
  ficou 18 min "rodando" sem gravar nada).
- Agrupe chamadas independentes numa resposta só. Não releia arquivos grandes nem imagens sem
  necessidade.
- Na entrega, relate o **tempo por etapa** (o usuário acompanha e pergunta).

## Ambiente (Windows)

- Python da skill, sempre com `PYTHONUTF8=1`:
  - `P = %LOCALAPPDATA%\reels-novela\venv\Scripts\python.exe` (instalado pelo pacote);
  - na máquina onde a skill nasceu, `P = %LOCALAPPDATA%\corte-viral\venv\Scripts\python.exe`;
  - no bash: `P="$LOCALAPPDATA/reels-novela/venv/Scripts/python.exe"; [ -x "$P" ] || P="$LOCALAPPDATA/corte-viral/venv/Scripts/python.exe"`.

  O Whisper roda na **GPU NVIDIA** (float16): as DLLs do CUDA vêm dos pacotes
  `nvidia-cublas-cu12` / `nvidia-cudnn-cu12` da venv e o `comum.whisper()` registra as pastas.
  Sem GPU, cai sozinho para CPU int8 (~10× mais lento).
- **Alinhador**: venv própria `%LOCALAPPDATA%\reels-novela\venv-align` (WhisperX 3.8, torch
  2.8.0+cu128, modelo `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese` no cache do Hugging
  Face). O `montar_corte.py` chama sozinho. Sem ela tudo funciona, com a legenda no tempo do
  Whisper + heurística (até 0,2 s adiantada).
- ffmpeg no PATH, build completa (gyan.dev: libass, libx264, NVDEC/cuda para decodificar o 4K).
- `S = %USERPROFILE%\.claude\skills\reels-novela-clailton\scripts` (bash:
  `$USERPROFILE/.claude/skills/reels-novela-clailton/scripts`).
- **Antes do 1º vídeo de um lote:** `P S\verificar.py` (módulos, Whisper GPU, alinhador,
  ffmpeg/filtros, fontes, modelo de rosto, agentes).
- Agentes: ficam só em `~/.claude/agents/`, que sincroniza entre os PCs
  (o `verificar.py` confere se estão lá). Se o tipo de agente não estiver disponível na sessão, crie um
  agente general-purpose com o conteúdo do `.md` como instrução (e `model` do cabeçalho).
- **Outro computador:** o pacote fica em `Projetos Edições\SKILLS\reels-novela-clailton\`
  (`reels-novela-clailton.zip` + instruções). Descompacte e rode `INSTALAR.cmd`. Ele copia a skill e
  os agentes, instala Python 3.12 e ffmpeg (winget), cria as duas venvs com as versões travadas
  (`requirements.txt`, `requirements-alinhador.txt`), baixa os modelos e roda o `verificar.py`.
  Ao mudar a skill, gere o pacote de novo.

## Modo rápido (padrão) — ~10–15 min por vídeo

Scripts, medidos no vídeo 2 (bruto de 3min39s → reel de 2:15): preparar 57 s, montar ~1 min,
finalizar 2,5 min (render 92 s + conferência 63 s). O resto é julgamento: revisão da
decupagem (~5 min) e legenda (~5 min). `T = <projeto>\_trabalho\<slug>`.

0. **Roteiro** — se veio, salve em `T\roteiro.txt` (ou `.docx`) antes do passo 1.
1. **Preparar** — `P S\editar.py preparar "<video>" T` (~1 min). Transcrição na GPU
   (`transcricao.txt`; palavra sem energia de voz sai `[sem voz]` = invenção do Whisper) +
   decupagem automática (`decupar_auto.py`). Ela divide o bruto em frases e troca cada tomada
   repetida pela última completa. Também tira a fala para a equipe e faz uma passada literal
   que acusa repetição escondida. Também acha **falso começo escondido**: silêncio dentro de uma
   palavra esticada pelo Whisper, com os dois lados transcritos ("parar al-... Parar alguma
   coisa" saía como "Parar alguma coisa"). Anáfora (palavra repetida 3+ vezes com complementos
   diferentes) sai marcada como intencional. Saída: `decupagem_proposta.txt`, uma linha por
   frase `n [i0-i1] tempo ESTADO (motivo) | texto`, com os avisos `⚠` e o ajuste provável.
   Com roteiro, sai também `roteiro_x_fala.txt` (parte 1).
2. **Revisar a decupagem** — leia `decupagem_proposta.txt` (curto) e, se houver,
   `roteiro_x_fala.txt`. Grave `T\decupagem_ajustes.txt` (vazio se estiver certo) e aplique:
   `P S\decupar_auto.py T --aplicar T\decupagem_ajustes.txt`. Reaplicar sempre parte da
   proposta original. Ajustes possíveis:
   - `SAI n` / `FICA n`;
   - `FIM n i[@t]`: a frase termina na palavra i (e a fala não passa de t s do bruto);
   - `INICIO n i[@t]`: a frase começa na palavra i e a fala não antes de t s;
   - `PARTE n k j[@t]`: falso começo no meio da frase; fica até k e retoma em j. Pode repetir `PARTE` na mesma frase
     (vários falsos começos; desde 05/11/2026).
   - `PARTE n k@t1 j@t2`: idem, e o 1º pedaço não passa de t1 s do bruto. Use quando o tropeço vem colado na
     palavra k ("Você tem ce-... centenas", Pokémon 04/11/2026): o "ce" agudo é tomado como fim do "tem" e fica
     no vídeo. t1 = fim da voz da palavra k (meça a onda: o agudo > 4 kHz começa logo depois).

   Regras:
   - DÚVIDA de conversa com a equipe sai.
   - Falso começo escondido → o ajuste `provável` da proposta, se "depois" repete "antes".
   - "Parece anáfora" → não corte.
   - `⚠ repetição` no começo → `INICIO` depois das palavras repetidas.
   - `⚠ recomeço` (05/11/2026) → aplique o `provável` (fica a ÚLTIMA tentativa). É o erro mais reclamado nas notas da
     Sala: ele erra, para e repete 3+ palavras ("a viagem... a viagem com a família", "Mas o que eles não sabem Mas o
     que eles não sabem é que"). Exceção: paralelismo de propósito ("não é sobre a tua pele, é sobre a tua maneira").
   - Com roteiro: aplique as regras da seção "Entrada: bruto + roteiro".
   - Não encurtar a mensagem; nada de pausa dramática.

   No vídeo 1 a proposta automática + 3 ajustes reproduziu o corte aprovado quadro a quadro.
   No vídeo 2 os 5 falsos começos escondidos foram achados ("Mas que... mas talvez", "torcer
   pra você fracassar" 2×, "ninguém espera a ansia-", "a torcida contra começa" 3×, "Às vezes
   você" 2×).
   - **Palavra que o Whisper ouviu estranho** (ex.: "Peça comigo" em vez de "Pensa comigo"):
     confira com o modelo acústico antes de corrigir a legenda: `S\ctc_candidatos.py` (roda na
     venv do alinhador; menor perda = o que foi dito). Calibre numa palavra certa do mesmo falante.
3. **Montar** — `P S\editar.py montar T` (~1 min; o enquadramento roda junto com a retranscrição
   e o alinhamento).
   - `montar_corte.py` corta colado na voz, encurta pausas > 0,30 s para 0,22 s e retranscreve o áudio
     cortado. Depois faz o **alinhamento forçado** (erro de ~1 quadro por palavra) e gera
     `palavras_legenda.txt`.
   - `enquadrar.py` calcula o crop e o queixo. O 4K é decodificado na GPU, que descarta os
     quadros e só baixa os 2 por segundo da amostra; detector de rosto em 6 segmentos ao mesmo
     tempo, com resultado idêntico ao da CPU.
   - Com roteiro, `roteiro_x_fala.txt` ganha a parte 2: TROCOU / FALTOU / A MAIS com o `@índice`
     e os destaques sugeridos.
   - **Card com `_CTA_` na PAUTA (ex.: `Reels_Clailton_NV_CTA_*`): zoom nos cortes de fala é padrão**
     (usuário, 11/11/2026: "cortes com zoom entre os cortes das falas, mas tem que parecer natural"), a não ser que o
     card diga outra coisa. Depois do montar (e da animação da CTA, se já existir): `P S\zoom_cortes.py T`.
     Ele alterna aberto/fechado a cada corte visível (pulo ≥ 0,35 s no bruto), começando aberto; fechado de 1,22x
     (reduz até a cabeça caber com 3 % de folga; os olhos podem descer até 6 % da faixa; abaixo de 1,12x fica aberto),
     parado o plano inteiro e trocando no quadro da emenda; da CTA em motion em diante fica aberto
     (`motion_cta/motion.json` ou `--ate <s>`). Grava `crops_segmento` no enquadramento.json e refaz o queixo
     (`rosto_corte.json`) com o recorte de cada trecho; o `finalizar` refaz sozinho se o corte mudar numa correção.
     **Zoom centralizado (usuário, 17/12/2026, 5 Perguntas):** "os cortes ficam mudando de um lado para o outro. no máximo
     zoom in e zoom out ... não pode mudar para lateral ou cima e baixo". Use `zoom_cortes.py T --centro`: um único
     recorte fechado para o vídeo todo, no centro do aberto (na altura, o mais perto do centro sem cortar a cabeça); o
     aberto/fechado só aproxima e afasta. Quando o rosto do Clailton se mexe muito entre tomadas, prefira `--centro`.
     Confira a lista de planos que ele imprime e uma folha com o quadro antes/depois de cada troca. Testado no
     "Empresário que montou uma ONG" v4: 6 fechados de 1,18–1,22x em 69 s, conferência aprovada.
     Isso é exceção à regra "nunca cortar em cima nem embaixo": só nos NV_CTA (ou quando o card pedir zoom).
     **Pedido de novo pelo usuário em 16/11/2026** (Porco e o Urso v7, nota na Sala: "Adiciona em todo vídeo entre os
     cortes zoom in"): vale para NV_CTA mesmo quando a versão final é a montagem do editor (Frame.io, com B-rolls e
     legenda já queimados). Como foi feito na v8: `zoom_cortes.py` + `finalizar` no nosso corte (legenda refeita com o
     queixo do zoom), depois cada quadro do vídeo do editor foi casado com o nosso render antigo (diferença média
     < 4 numa miniatura da faixa = quadro do Clailton; offset fixo por trecho, ele encurta/alonga dentro das imagens);
     nos quadros do Clailton entra o render novo, nos de imagem e na CTA fica o do editor. Plano fechado que sobraria
     < 0,5 s colado numa imagem do editor fica aberto (quadro do editor), para não pular duas vezes. Scripts de
     exemplo: `C:\Render\_trabalho\Reels_Clailton_NV_O_Porco_E_O_Urso\scripts_v8\` (`mapear.py`, `plano_mapa.py`,
     `compor_v8.py`). Plano onde a cabeça encosta no topo do bruto continua aberto (o fechado cortaria a cabeça).
     **Nota "não use zoom in nesse vídeo"** (usuário, 16/11/2026, Deus que cobra juros v1): a nota do vídeo manda sobre o
     padrão. `P S\zoom_cortes.py T --desligar` (volta tudo ao aberto e refaz o queixo) e `finalizar`; enquadramento fixo.
     Mesma nota em "Pessoas Educadas" e "Estúpido" (16/11). Objeto da fala na borda do bruto ("tem como aparecer mais o
     celular?"): desloque em X só os trechos dele (`crops_segmento`, altura cheia), nunca zoom.

   Leia `roteiro_corte.txt`: nada de repetição, falso começo ou fala para a equipe. Leia também
   os avisos. "sobra de tomada errada ... sai" = o montar achou e tirou um começo de frase errado (vira
   `T\sobras.json` e ele monta de novo sozinho; ver "Erro de gravação que fica no vídeo").
4. **Legenda** — **escreva você mesmo** (o orquestrador), em uma passada, seguindo
   `~/.claude/agents/novela-legendista-rapido.md`. Leia `palavras_legenda.txt` e o tempo alinhado de
   cada palavra (`palavras_corte.json`), para planejar telas de 0,6–3 s. Grave `legenda.txt` no
   formato compacto e valide com `legenda_novela.py` até zerar os avisos (no vídeo 2: 5,5 min,
   passou de primeira).
   - Com roteiro: a legenda segue a fala; grafia e destaques sugeridos vêm do roteiro.
   - Palavra duvidosa: `correcao | i=... whisper=... legenda=... motivo=...` e pergunte na entrega.
   - Referência de estilo: `referencia/legenda-aprovada-video1.txt`.
   - O agente **novela-legendista-rapido** só para lote em paralelo, e com prazo de 6 min.
   - Tela com destaque d2 largo não cabe em escada: use centro (o validador avisa "escada não
     coube").
5. **Finalizar** — `P S\editar.py finalizar T "<projeto>\Reels Editados\<nome> - EDITADO.mp4"`
   (~2,5 min): legenda `.ass`, render (6 intermediários sem perda por vez + 1 encode CRF 18) e
   `conferir.py --whisper`, que confere:
   - formato, loudness e pico, CTA (colada no fim da imagem e som de teclado com o 1º toque na 1ª letra, ±1 quadro);
   - pausas > 0,33 s;
   - sincronia A/V quadro a quadro;
   - cada emenda em transcrição literal;
   - fundo mais claro sob a legenda;
   - e gera as folhas.

   Código 0 = aprovado, 3 = reprovado (não entregue assim). Repetição **intencional** que a
   revisão manteve (anáfora "continue... continue") vai em `T\repeticoes_ok.txt`, uma palavra
   por linha: a conferência lista, mas não reprova.
5a. **CTA do lançamento (regra do usuário, 02/12/2026: "ISSO VALE PARA TODOS OS REELS: A CTA DEVE SER A DO LANÇAMENTO E NÃO PARA SEGUIR")**:
   enquanto durar o lançamento (live de 16/12/2026), todo reel termina com a CTA genérica da live
   (`Reels Editados\CTA Live 16-12 - 04 Motivacao e uma enganacao (generica).mp4`) no lugar do "me segue": corte 1 quadro antes da
   CTA digitada do SEM MUSICA e `C:\Render\_trabalho\_cta_legacy\finalizar_live.py <sem musica> 04 <corte> <musica> <saida> --ini <s>`
   (atalho: `C:\Render\_trabalho\_lote_dez02_mix\fechar_live.sh <SLUG> <musica> <ini>`). Pule o 5b enquanto valer.
5b. **CTA "me segue"** (regra do usuário, 12/11/2026; vale para todo NV que não é NV_CTA): depois da música
   (`trilha.py`), troque a CTA digitada pela nova:
   `P S\trocar_cta.py "<final com música>.mp4" "<saida>.mp4" [--musica "<faixa da trilha>"]`.
   Ele acha o quadro do corte para a tela preta, acha a música e o ponto exato dela (correlação com a biblioteca
   Spotclai, confirmada nos 12 s antes da CTA; com `--musica` vai direto), emenda a CTA nova com a **transição clean** (aprovada pelo usuário em 12/11/2026 depois de reprovar o corte seco: "a
   transição ficou muito brusca"): 0,5 s (15 quadros) de fusão em que o reel desfoca e escurece de leve e a CTA nasce do
   desfoque, quase sem zoom, sobre o começo vazio da CTA (`--estilo clean`, padrão; `zoom` = a variação com rastro que ele
   achou menos limpa; `--transicao 0` = corte seco). Para mostrar só a transição: `--so-trecho 2.5`. Também continua a música no mesmo volume por baixo da voz da CTA com fade de 1,5 s no fim, deixa a voz da
   CTA no volume da voz do vídeo e limita em -0,1 dBTP. Reencoda em CRF 17. Imprime um JSON: confira `confirmacao_12s`
   (≥ 0,08; abaixo disso ele trata como sem música) e o pico final. Aplicado em 12/11/2026 nos 17 NV em Aprovação/Correções/Publicar. Regra do usuário: mudança de edição em lote primeiro em UM vídeo (só o trecho), aprovação, depois em todos.
   A conferência do `conferir.py` (CTA/teclado) vale para o vídeo ANTES da troca; depois da troca, confira a folha de
   quadros da emenda e transcreva o fim (a CTA tem que sair inteira: "...evoluir a cada dia, me segue").
   O vídeo final que vai para o Drive e para a Sala é o da saída do `trocar_cta.py`.
6. **Olhar** — você mesmo: `qa/folha_blocos_*.jpg`, `qa/folha_cta.jpg`,
   `qa/fundo_mais_claro.png`, `qa/emendas_literal.txt`. Chame o **novela-revisor** só se a
   conferência reprovar por algo real, se algo parecer errado nas folhas ou no 1º vídeo de um lote.
7. **Entregar** — o vídeo e um relatório curto:
   - tempo por etapa;
   - diferenças entre o corte e o roteiro ("falou X | roteiro Y") e o que foi feito;
   - decisões para o usuário confirmar (trecho cortado que pode ter sido intencional, palavra
     duvidosa, repetição mantida).

   No 1º vídeo do lote, pare e espere a aprovação.

Correções depois de pronto:
- **Trocar tomada/trecho**: novo `decupagem_ajustes.txt` → `--aplicar` → `editar.py montar`
  → a legenda precisa ser refeita (os índices mudam) → `finalizar`.
- **Ajuste fino de corte sem mudar o texto**: `P S\montar_corte.py T --manter-palavras` (mesmos
  índices; tempos remapeados pelo bruto, a legenda é aproveitada) → `finalizar` (que mede o rosto de novo sozinho).
  Precisa do bruto no PC (`C:\Render\brutos\<slug>`): se foi apagado na limpeza, copie de novo do Drive.
- **Só legenda**: edite `legenda.txt` → `finalizar`.
- **Fala de outra pessoa na legenda vai entre aspas curvas “ ”, não entre parênteses** (usuário, 16/11/2026, "Não Seja
  Amigo": “EU NÃO GOSTO DE VOCÊ”). Aspas retas " parecem dois tracinhos na SF Pro Black.
- **Fim de palavra comido pelo Adobe** ("cortou a voz dele na palavra feito", Não Seja Amigo v5): a soltura fraca do "o"
  existia no bruto e o Adobe apagou. Devolva ao `audio_tratado.wav` o som do bruto nesse trecho (mesmo nível, fusão de
  15 ms) e estenda o fim do segmento alguns quadros no `corte.json` (palavras com `montar_corte.remapear`). Exemplo:
  `C:\Render\_trabalho\Reels_Clailton_NV_Nao_Seja_Amigo_Do_Teu_Filho\v5\estender_feito.py`.
- **NV_CTA: novela com CTA em motion no final** (usuário, 05/11/2026; modelo aprovado: Flamengo v5). O nome do card/arquivo
  leva `NV_CTA` (ex.: `Reels_Clailton_NV_CTA_Dois_Cavalos_Puxam_Tres_Vezes_Mais`). Novela normal até o ponto da CTA
  (`[CORTE PARA O CTA]`, a pergunta final ou depois da última frase); dali em diante flash branco ~0,2 s, só a voz do
  Clailton com animação em tela cheia (visual dos stories VMLM: fundo azul com grade, cards azuis) e o vídeo **termina no
  card final parado ~1 s, sem o "Me siga"**. Scripts em `C:\Render\_trabalho\_lote_nov04\`: `motion_cta.py <slug> --render`
  (cenas: pergunta/caixa, link da bio tocado, o caminho + Venda Mais, Lucre Mais; deixas = índices do palavras_corte.json)
  e `compor_cta.py <slug> <musica> <saida>` (sobrepõe, corta o "Me siga", efeitos e música até o fim).
  **Corte da decupagem pouco antes do flash** (06/11/2026, "Pior do que treinar": "esse frame não era para aparecer"): 3
  quadros do plano seguinte apareciam antes da animação. O `compor_cta.py` agora congela o último quadro antes do corte até
  o início da animação (corte até 0,6 s antes). O `compor.py` da CTA Motion Legacy (`_cta_legacy`) também pega corte **colado** no flash (até
  +1 quadro): no Preço v2 o corte caiu 0,004 s antes da animação e 1 quadro do plano seguinte apareceu (nota de 16/11/2026). Com `-` no lugar da música ele só monta o composto; mixe depois com
  `mixar_alto.py <composto> <musica> <saida> <ini> 10 cta <inicio da animação>`.
- **POUCO B-ROLL NOS NV (regra do usuário, 15/12/2026, substitui a de 16/11 abaixo sobre "a maioria deve ter"):**
  "OS VIDEOS EM NV USE POUCOS B-ROLLS, SOMENTE QUANDO FOR NECESSÁRIO, QUANDO CITAR UMA PERSONALIDADE HISTORICA OU
  RELEVANTE. OU PRA ILUSTRAR ALGO QUE PRECISA, COMO O VIDEO QUE ELE FALA DA COCA COLA E DA PEPSI. FORA ISSO, NAO É
  NECESSÁRIO." Padrão do NV = Clailton na tela o tempo todo (com o zoom nos cortes). B-roll SÓ quando ele cita (complemento do
  usuário, 15/12/2026: "lembre-se disso, é importante"): **livro** (capa/o livro), **personalidade** (a pessoa: Platão,
  Steve Jobs...), **cena de filme/série** (a cena citada), **evento** ou **evento histórico** (imagem real do fato),
  marca/empresa grande ou relevante, filme/série/**novela**/**notícia**, **historinha/fábula** contada (ilustrar a história),
  ou quando a fala depende de ver a coisa (exemplo concreto como Coca x Pepsi lado a lado). Só o trecho da citação. Frase genérica/emocional ("pagar as contas", "abraço demorado", "o corpo
  mudou") NÃO leva imagem. Em 15/12 os NV Todo Dia Igual e A Fase Mais Perigosa saíram com 15–19 B-rolls e foram
  refeitos sem nenhum. O processo abaixo vale só para esses casos necessários.
- **Processo de B-roll (usuário, 16/11/2026: "a grande maioria dos reels NV devem começar a ter brolls" e
  diminuir as correções; 27% das notas da Sala eram de imagem).** Entrega direto a v1 completa na Sala (sem etapa de
  aprovação de imagens antes: ele preferiu anotar o vídeo todo de uma vez). Antes de escolher, leia
  `referencia/broll_licoes.md` (o que ele já reprovou). Para cada frase:
  1. **Escolha pelo sentido e pelo literal:** primeiro o acervo (`Desktop\B-ROLLS\MAPA DE SITUACOES.md`, depois
     `CATALOGO.md`; cena de filme/série que traduz a frase), depois cena específica no YouTube, depois banco (Pexels)
     para o literal simples. Nada de Freepik nem IA sem pedido. O que a frase diz tem que aparecer na tela.
  2. **Prepare** com `broll_prep.py <saida> <fonte> <ini> <dur> [forca] [cx] [cy]` (cx/cy movem o recorte até o
     sujeito) e grave no `broll.json` também `"origem"` (ex.: `"acervo BB-02 t=10"`, `"Pexels 8201570"`), `"fonte"` e
     `"fonte_t"` (para a conferência pegar repetição).
  3. **Confira antes do render:** `P S\broll_conferir.py T` (código 3 = tem ✗) e olhe `T\qa\folha_broll.jpg`
     (1º/meio/último quadro de cada B-roll com a fala daquele trecho; amarelo = texto, vermelho = rosto na borda).
     Acusa: entra antes de 2 s, curto/longo, perto de corte, sobreposição/piscada, congelado, troca de cena dentro,
     rosto cortado, texto parado, repetição e trechos longos sem imagem. Zere os ✗ e, na folha, confira você mesmo
     se cada imagem mostra literalmente a fala, com o sujeito e o momento-chave dentro do quadro.
  4. **Aprenda:** toda nota de B-roll que ele deixar na Sala vira linha em `referencia/broll_licoes.md`; cena que ele
     pedir pelo nome (filme/série) vai para o acervo e é catalogada ("cataloga os vídeos novos do acervo").
- **B-roll em trechos** (usuário, 04/11/2026, "Pare de agir como uma vaca"): vídeo do **YouTube** (nada de Freepik; `yt-dlp`),
  na **mesma faixa 1080x864** do vídeo (não vira tela cheia) e com o **filtro película da tela dividida**. Prepare cada
  cena com `P S\broll_prep.py <saida.mp4> <fonte> <inicio_fonte> <duracao>` (recorte 5:4 +
  `estilo_td.Estilo`) e liste em `T\broll.json`: `[{"arquivo": "broll/b1.mp4", "inicio": 4.05, "fim": 5.47}]`
  (tempos do vídeo final, nas palavras). O `render_final.py` põe por cima do Clailton e por baixo da legenda.
  **Sempre abrir com o Clailton** (usuário, 11/11/2026, "Dois cavalos" v3: "começar com o Clailton aparecendo"): o 1º B-roll
  nunca começa em 0 s. O vídeo abre com o Clailton falando por ~2 s (a 1ª frase ou o pedaço dela até o 1º corte depois de
  ~1,5 s) e só então entra o B-roll, no quadro de uma emenda. Vale para qualquer B-roll em vídeo com o Clailton (NV, ES).
  **B-roll mostra literalmente a fala** (mesmo vídeo: "formigas carregando um pedaço de nada"): se a frase fala de carregar
  algo muito maior/pesado, a cena tem que mostrar isso na hora (formiga com folha/inseto bem maior que ela), não o grupo
  parado em volta de um pedacinho. Confira o quadro do meio de cada B-roll antes do render.
  **Imagem e corte da decupagem** (usuário, 05/11/2026, Louis Vuitton v2): a imagem/vídeo de apoio **entra e sai junto com um corte** da decupagem (no quadro exato da emenda) **ou longe de corte** (≥ 1 s de qualquer emenda). Imagem que sai 0,1–1 s antes ou depois de um corte dá a sensação de pulo duplo ("saiu um segundo antes do corte, ficou estranho"). Tempos das emendas: soma dos `frames` dos `segmentos` do `corte.json` ÷ 29,97. Antes do render, confira cada `inicio`/`fim` contra essa lista e encoste no corte quando estiver perto. Duas imagens seguidas não podem deixar aparecer nem 1 quadro do Clailton entre elas ("piscada"): o `render_final.py` já casa a janela com a grade de quadros e repete o último quadro do clipe.
- **Áudio estourado / com ruído**: seção "Tratar o áudio no Adobe Podcast".
- **Cor puxada (verde, amarela...)**: `P S\balanco_branco.py T "<vídeo editado>"` mede a parede branca e grava `T\cor.txt` (ganhos R/G/B até o branco quente dos aprovados); o render aplica sozinho. Apague `cor.txt` para voltar.
- **Vídeo que termina com PERGUNTA: a CTA é só "ME CONTA / NOS COMENTÁRIOS"** (Igor, 29/12/2026: "já tá aqui a pergunta e
  que é um gancho perfeito para a gente jogar para os comentários"). Vale para NV e TD e tem prioridade sobre a regra de
  baixo (22/12), que continua para os vídeos que terminam sem pergunta. Exceção: CTA que ele escolher para o vídeo.
- **CTA escrita não repete a última frase dele** (usuário, 22/12/2026: "pense se está só repetindo o que ele fala no final
  ou está mesmo agregando em algo"; vale para NV e TD): antes do render, comparar o `cta.txt` com as últimas palavras do
  corte. Se for a mesma pergunta, trocar por uma ação ligada ao tema: mandar para alguém específico ("MANDE PARA QUEM SÓ VÊ /
  O LADO BOM / DA TUA VIDA"), salvar, ou comentar com as respostas prontas ("COMENTE O TEU NÍVEL: ..."). Vale mesmo quando
  o card pede a CTA repetida: fazer a nova e avisar. CTA ditada por ele numa nota da Sala fica como ele escreveu.
- **CTA diferente num vídeo** (ex.: "ENVIE PARA QUEM TEM / ESSE TIPO DE BELEZA"): `T\cta.txt` com 1–3 linhas em caixa-alta; o `legenda_novela.py` usa no lugar de "ME SIGA PARA MAIS / CONTEÚDOS COMO ESTE". Frase longa (3 linhas, ex.: "FAÇA DE 2027 O MELHOR / ANO DA SUA VIDA / LINK NA BIO", pedido de 10/12/2026 no lugar da animação do lançamento): `T\cta_dur.txt` com os segundos de tela preta (3.6 nesse caso; padrão 2.9). Com CTA própria, o final é só `mixar_alto.py` com a música, sem `trocar_cta_p25.py`.
- **Legendas separadas em fundo verde** (pedido do usuário para o editor montar por cima, 06/11 e 11/11/2026): depois do
  `finalizar`, `P S\legenda_verde.py T "<Reels Editados>\<PAUTA> - LEGENDAS FUNDO VERDE.mov"` (mesmo legenda.ass do vídeo,
  verde #00FF00, codec Animation, .mov). NV_CTA: `--ate <início da animação> --sem-cta`. Vai para o Drive ao lado do EDITADO
  e o link entra em MATERIAL FINALIZADO.
- **Ver um quadro sem renderizar**: `P S\previa_quadro.py T 12.5,40.2 T\qa\previa.png [--faixa]`.
- **Correção pontual de corte num NV já entregue** (23/11/2026, "cortou o final do filhos", "não corta o estalar de
  dedos"): sem refazer decupagem/legenda/B-roll, `P S\ajustar_corte.py T estender <k> <quadros>` (fim do trecho k avança
  no bruto; meça antes onde a cauda da voz chega a ~-70 dB) ou `juntar <k>` (k e k+1 viram um trecho só, sem o corte).
  Empurra legenda.ass, broll.json, palavras_corte.json e layout.json; depois `render_final.py T <sem música>` e música/CTA.
  Bruto apagado do PC: copie de novo da pasta BRUTO do mês no G: antes do render. "Bug" numa emenda costuma ser emenda
  entre duas tentativas da mesma frase: confira com `ctc_candidatos.py` qual trecho tem a frase inteira e use só ela.

## Trilha na primeira versão (regra do usuário, 04/11/2026)

Todo NV sai **com música já na v1**. Estilo: a linha `Trilha: ...` da copy (corpo do card ou, se não estiver lá, o bloco
da copy no documento "2. JÁ GRAVADOS", `1iQPGvM9Ntgwa0Bqws3UyZQPZJi-pzOI5p5WcZ0ouK8Y`); sem sugestão, decida pela copy.
- **Favoritas do Clailton primeiro** (pedido do usuário, 23/11/2026: o Clailton marcou no Spotclai as músicas preferidas
  dele): antes de escolher a trilha, rode `P S\favoritas.py` (lê a lista na hora; ela muda quando ele marca ou desmarca)
  e escolha **entre as favoritas instrumentais** a que casa com o estilo do vídeo. Só vá para o resto da biblioteca se
  nenhuma favorita combinar (ex.: card pede energia/rock e as favoritas são todas calmas) e diga no comentário por quê.
  Em 23/11/2026 eram 8 instrumentais: Max Richter "On The Nature Of Daylight", Sparky Deathcap "September", Emile
  Mosseri "Jacob and the Stone", M83/Felsmann + Tiley "Solitude", Gibran Alcocer "Solas (Slowed + Reverb)", ViOLiNiA
  "Lovely (Instrumental)", noel.smt "Experience (Slowed)", Danilo Stankovic "Stories 2"; e 3 com letra cantada
  ("Je te laisserai des mots", "Beanie", "The Night We Met"), que só entram em versão instrumental. Com poucas
  favoritas, **pode repetir** (usuário, 23/11/2026: "não existe problema em repetir músicas contanto que seja a melhor
  escolha"): escolha a que melhor encaixa na narrativa de cada reel, mesmo que outro da semana use a mesma.
  Aprovado na troca de 23/11/2026: "Como Você Trata Seus Irmãos" com "Lovely" ("ficou muito bom").
- Biblioteca: `~/Music/Spotclai/<Emoção>/` (pastas por clima: Melancolia - Saudade, Reflexão - Calma, Inspiração - Esperança,
  Superação - Resiliência, Energia - Confiança, Tensão - Mistério, Épico - Cinematográfico; lista em `_catalogo.csv`).
  Escolha a faixa que casa com o estilo descrito e não repita a mesma faixa em reels da mesma semana.
  **Só dessa pasta** (usuário, 11/11/2026: "você está escolhendo as músicas daquela pasta lá?"): o lote de 10/11 baixou
  faixas do YouTube (`_trabalho/_musicas_yt`) e uma saiu numa versão ruim. Nunca baixar trilha de fora; se a faixa
  existir na Spotclai, use o arquivo de lá (mesmo nome de música = use o da pasta).
  **Trilha sem voz cantada** (usuário, 16/11/2026, "Os 3 Tipos de Amigos": "tem que usar uma versão instrumental dessa
  música" e "no final a música fica muito alta"): use faixa instrumental (ex.: "M83 - Solitude (instrumental)", não a com
  letra) e que não cresça até o fim; meça o volume a cada 4 s antes e prefira faixa plana (ou `nivelar_musica.py`).
- **Volume (usuário, 05/11/2026: "voz muito baixa, no limite de não estourar no -0,1")**: a mixagem final sobe a voz só por
  ganho (sem compressor) até o pico real do vídeo chegar a ~-0,1 dBTP (fica -0,1 a -0,4 depois do AAC; dá ~-14,5 LUFS) e a
  música fica **10 dB abaixo da voz** (antes 12). Script: `C:/Render/_trabalho/_trilhas/trilha.py` (chama `mixar_alto.py`;
  a versão antiga é `trilha_antiga_16lufs.py`). NV_CTA: passe o início da animação como 7º argumento do `mixar_alto.py`
  (os efeitos da animação têm picos maiores e travavam o ganho). Confira no fim: pico real ≤ -0,1. Se o estilo pede "crescer no
  final", use um trecho da faixa que cresce.
- **A música continua na CTA** (usuário, 06/11/2026; com a CTA "me segue" de 12/11/2026 o `trocar_cta.py` continua a mesma faixa por baixo da voz dela): segue no mesmo volume por baixo do
  teclado até o fim do vídeo e só some num fade-out de 1,5 s no final (antes acabava junto com a fala e a CTA ficava muda).
  O `mixar_alto.py` já faz sempre (`ate_fim = True`, `FADE_FIM`); a versão anterior ficou em `mixar_alto_antes_cta_com_musica.py`.
  Confira: nos 2,9 s da CTA a música tem que estar presente (~-23 dB), não silêncio.
- **REGRA FIXA (usuário, 22/12/2026: "coloque como padrão a cta final não cortar a música")**: em TD, NV, ES e qualquer reel
  com música, a música NUNCA para quando entra a CTA final. A mesma faixa segue no mesmo volume, por baixo do teclado, até o
  último quadro, com fade-out só no 1,5 s final. "CTA muda, só com a digitação" (feito de 15 a 17/12/2026) está proibido.
  Confira antes de entregar: nível do som de 0,5 em 0,5 s nos últimos 4 s; trecho abaixo de -60 dB antes do fade = reprovado.
  Vídeo já pronto com a CTA muda: `scripts/musica_na_cta.py` desta skill continua a mesma faixa sem reeditar.
- **Onde a música entra** (notas de 06/11/2026 em 5 reels: "música com mais energia", "começo muito parado", "aqui tem
  que vir a virada", "não quero essa parte da música"). Antes de mixar, meça a faixa (energia a cada 0,25–4 s,
  `librosa` para batidas e viradas) e decida o `inicio_musica` de propósito, nunca 0 por padrão:
  - **comece na parte que já tem corpo** (ou logo antes dela), não na introdução parada. Ex.: Una Mattina em 82 s
    (parte forte) no "A Vida Não É um Livro"; em 53 s (frase de piano) no "Avós";
  - **virada (drop) no ponto de virada da fala**: a 1ª pergunta, revelação ou "mas" forte do roteiro. Calcule
    `inicio = t_virada_na_faixa - t_fim_da_frase_no_vídeo` (Urso: virada da faixa 24,85 s logo depois de "mesma
    coisa?" em 16,7 s → início 8,15; ONG: 16,70 s logo depois de "ainda nem percebeu" em 3,3 s → 13,35);
  - **trecho que não pode entrar** (quebra, parte calma depois do drop): faça a parte boa repetir em loop, emendando
    numa batida onde o que vem DEPOIS dos dois pontos é igual (semelhança de acordes ≥ 0,99, ajuste fino por
    correlação, cruzamento de 40 ms). Script de exemplo: ONG, 06/11/2026 (`_lote_nov05/ong_trilha_loop.wav`,
    loop 20,90 → 41,61 s da Blade Runner 2049);
  - card que pede "mais energia" e a faixa é calma: troque a faixa (Feijão: The Night We Met → ICARUS, Tony Ann).
- No comentário de entrega: nome da música e artista.
- **Faixa que cresce muito** (notas de 16/11/2026 no Phelps e no Fé: "no final a música ficou muito alta"; No Time for
  Caution e Experience crescem 11-13 dB do trecho usado até o fim): meça o volume de curto prazo da faixa (`ebur128`, S a
  cada 5 s) no trecho que vai entrar. Se subir mais de ~6 dB, nivele antes de mixar:
  `nivelar_musica.py <musica> <ini> <dur> <saida.wav> -20 0.9` (em `_trabalho\Reels_Clailton_NV_Pior_Do_Que_Treinar_E_Ver_Sair`)
  e mixe o wav com `ini 0` e 12 dB abaixo da voz.


Testado e aprovado no lote de 08/10/2026 (5 vídeos): ruído nas pausas caiu 15–20 dB (de −46/−50 para −65 dB
abaixo da voz), picos colados no teto caíram pela metade, linha do tempo idêntica (atraso 0 ms, correlação 0,97).
O Adobe **limpa ruído**; distorção de gravação muito quente ele só disfarça (usuário, 09/10/2026) — então avise a
equipe para baixar o ganho. Use quando: o usuário pedir ("tratar o áudio", "tirar o ruído", "usar o Adobe"), o
card falar em ruído/barulho externo/áudio estourado, ou `tratar_audio.py medir` disser QUENTE.

1. `P S\tratar_audio.py medir T` — QUENTE = RMS > −24 dBFS ou > 100 amostras acima de −1 dBFS (normal do
   Clailton: RMS −30). Se QUENTE, diga no comentário do card: "gravação com ganho alto; baixar ~10 dB o ganho do
   microfone/câmera".
2. `P S\tratar_audio.py exportar T` → `T\adobe\<slug>.mp3` (mono, 320k, < 10 MB). **Copie o MP3 para a pasta da
   sessão** (ex.: `<pasta da conversa>\_adobe_envio\`): o envio pelo Chrome só aceita arquivos que a sessão lê.
3. Chrome do PC de render: o navegador conectado chamado **"ELM-157"**, perfil **Legacy Educação** (avatar azul com
   "A", favorito "Aprimorar fala da A..." na barra). Regra do usuário (10/12/2026): os "Browser 1", "Browser 2"... da
   lista são de OUTROS PCs; abrir o Adobe neles foi reprovado ("você está abrindo no pc errado"). Se o "ELM-157" não
   estiver em `list_connected_browsers`, chame `switch_browser` e peça ao usuário para clicar em Conectar nesse
   Chrome. Conta grátis: um arquivo por vez (sem upload em massa). Confira na tela que está logado ("Meus projetos").
   Abrir: `podcast.adobe.com/pt/enhance` → `find` "file input" → `file_upload` com o MP3 (dá para mandar vários,
   um por chamada; processam juntos, ~30–60 s cada). Ajustes padrão (usuário, 15/12/2026): modelo v2, **Fala 0%, Música 0%, Fundo 0%** (a voz não fica robótica; antes era 50/10/10). Regra repetida pelo usuário em 18/12/2026: "tratamento de áudio no Adobe Podcast é tudo em 0%". Como pôr: clicar no arquivo da lista, clicar em cada barra (Fala, Música, Fundo) e apertar a tecla End (vai a 0%; Home leva a 100%); conferir os três "0%" na tela antes de Baixar. Vale para qualquer vídeo de qualquer skill.
4. Baixar **100% automático** (usuário, 09/10/2026: "automatize 100%"). O Chrome dessa conta abre "Salvar como" no
   fim de cada download; a extensão não alcança essa janela, então ANTES de baixar deixe rodando em segundo plano:
   `powershell -NoProfile -ExecutionPolicy Bypass -File S\salvar_downloads.ps1 -Esperar 120`
   Ele acha só as janelas "Salvar como" **do Chrome** (o Premiere da equipe também abre "Salvar como": nunca mexe
   nela), põe no campo do nome do arquivo (Edit id 1001 dentro do ComboBox — NÃO o "Nome" da lista de arquivos, que
   renomeia arquivo) `C:\Render\adobe_baixados\<nome que o Adobe sugeriu>` e aperta Salvar. Depois, no Adobe: clicar
   no arquivo na lista → **Baixar**, um por vez (~8 s entre eles). Sai `<slug>-esv2-....mp3` (o nome traz os ajustes; com 0/0/0 muda o sufixo)
   (MP3 mono **64 kbps**, o único formato que o Adobe dá; vai até 16 kHz, suficiente para voz). Testado com 3
   downloads seguidos sem ninguém tocar no PC.
5. `P S\tratar_audio.py alinhar T` (acha sozinho `<slug>-esv2*.mp3` em `C:\Render\adobe_baixados`) →
   `T\audio_tratado.wav` + `T\adobe\relatorio.json`. Reprova se o arquivo não casar com o bruto (vídeo trocado).
6. **Remonte o corte** com o áudio limpo: `P S\montar_corte.py T --manter-palavras` (o `borda_voz` passa a medir a voz
   no `audio_tratado.wav`; sem isso o respiro que o Adobe tirou vira silêncio e sobram pausas de 0,4–0,5 s). A legenda
   continua valendo (mesmos índices). Depois `editar.py finalizar` (o render usa o `audio_tratado.wav` sozinho e
   escreve "usando audio_tratado.wav"). Para voltar ao som original: apague `audio_tratado.wav` e remonte.

## Modo completo (material difícil)

Se a decupagem automática errar muito (muitas DÚVIDAs, tomadas embaralhadas, improviso),
use os agentes completos:
- **novela-decupador** escreve `decupagem.json` direto e roda `montar_corte.py`.
- **novela-legendista** escreve `legenda.json`, em várias passadas.

O `legenda_novela.py` e o `editar.py finalizar` aceitam os dois formatos (usam `legenda.txt`
se existir, senão `legenda.json`).

## Onde ajustar cada coisa

| Quero mudar | Onde |
| --- | --- |
| tamanho/espaçamento/entrelinha da legenda, níveis d1/d2/d3 | `legenda_novela.py` (bloco de constantes no topo) |
| posição vertical (centro do bloco), margens, alinhamento à esquerda, passo da escada | `legenda_novela.py` (`Y_CENTRO`, `X_*`, `PASSO_ESCADA`) |
| animação de entrada (queda, desfoque, curva) | `legenda_novela.py` (`QUEDA`, `R_POS`, `R_BLUR`, `blur_inicial`) |
| sombra | `legenda_novela.py` (`SOMBRA`) — padrão v3 aprovado pelo usuário; não trocar sem pedir |
| tempo da legenda x fala | alinhamento (`alinhar.py`); sem ele, `legenda_novela.py` (`ATRASO_FALA_CORRIDA`, `PAUSA_CORRIDA`) |
| CTA (texto, fonte, velocidade, duração) | `legenda_novela.py` (bloco CTA) |
| som de teclado da CTA (arquivo, volume, sincronia) | `render_final.py` (`TECLADO`, `TECLADO_GANHO_DB`, `mixar_teclado`); vale para novela, tela dividida e edição simples. A rajada do arquivo dura o mesmo que a digitação (0,75 s x `CTA_DIGITACAO` 0,76 s): mudou a velocidade da CTA, confira a sincronia. `--sem-teclado` desliga |
| ritmo do corte (silêncio entre frases, pausas, respiro final) | `montar_corte.py` (`medir_ritmo` -> `RITMO` teto/típica, gravado em `corte.json` "ritmo"; `aparar`; `--sem-aparar` desliga), `comum.py` (`PAUSA_TETO_MIN/MAX`, `FIM_RESPIRO`), `borda_voz.py` (limiar pela voz, `cauda`) |
| ver a onda sonora das pausas e emendas | `ondas.py T [--min 0.15]` → `qa/ondas.txt` + `qa/ondas_01.jpg` (onda + espectro, caixa amarela = silêncio, vermelho = emenda) |
| decupagem automática (frase, tomada repetida, fala para a equipe, dúvida, anáfora) | `decupar_auto.py` (`PAUSA_FRASE`, `SIMIL*`, `META`, regras de DÚVIDA e anáfora) |
| comparação com o roteiro | `roteiro.py` |
| grafia de nomes/termos | roteiro do vídeo e `referencia/grafias.md` |
| enquadramento-alvo | posição horizontal do rosto: `comum.py` (`ROSTO_CX`); altura sempre cheia (`enquadrar.py`, `--zoom` só a pedido) |
| qualidade/áudio | `comum.py` (`CRF`, `PRESET`, `AUDIO_BR`, `LUFS`) |

## Armadilhas já resolvidas (não repetir)

- **Câmera balançando no próprio bruto** (20/10/2026, "corte todo bugado" no "O pobre dorme"): estabilize SÓ o trecho
  (`vidstabdetect` + `vidstabtransform=smoothing=20:zoom=6:optzoom=0`, "tripod" deixa faixa preta quando a câmera
  desce muito) num arquivo à parte e aponte o segmento para ele no `corte.json`: `"fonte_video": <arquivo>`,
  `"fonte_t0": <segundo do bruto em que o arquivo começa>` (`render_final.py` lê). Picote de 0,5 s dentro do
  movimento piora: junte os dois pedaços num plano só.
- **Bruto com marca de rotação de -90°** (Gente Morna, 20/10/2026: "crop ... Invalid too big"): o ffmpeg gira sozinho.
  Remuxe sem a marca: `ffmpeg -display_rotation:v:0 0 -i in -map 0:v -map 0:a -c copy -f mov out` (mesmos tempos).
- **Rosto não detectado (carro, perfil)**: o `rosto_corte.json` fica vazio e a legenda cai na boca. Meça o queixo nos
  quadros e grave um valor fixo (`[{"t":..,"queixo":1070},...]` a cada 0,25 s) depois do corte.

- **libass desliga o kerning quando há `\fsp`.** Com espaçamento negativo, "VA/TA/AT" se
  atropelavam. O `texto.py` aplica o kerning à mão: um `\fsp` por letra (espaçamento +
  kerning do par, via HarfBuzz). Não troque por `\fsp` único.
- `\fsp` vale para o espaço DEPOIS da letra; o campo Spacing do estilo é ignorado.
- Fonte no libass: nome PostScript `SFProText-Black` (o nome "SF Pro Text Black" cai em Arial);
  CTA: família `Inter 28pt ExtraBold`. Sempre `fontsdir=fonts` com caminho relativo e
  `cwd` = pasta de trabalho (o filtro `ass` não aceita bem caminho com espaço/acento).
- O Whisper marca a palavra cedo demais na fala corrida (mediana 0,09 s, até 0,3 s) e
  **estica palavra por cima da pausa** ("se", "que", "um" começando no silêncio). O
  alinhamento forçado resolve (`palavras_corte.json` com `"alinhado": true`; a legenda então
  não soma atraso). Sem alinhador: `refinar_inicios` pela energia + `ATRASO_FALA_CORRIDA`.
- `pip install whisperx` troca o torch CUDA pelo de CPU (o whisperx 3.8 fixa torch 2.8.0).
  Depois dele: `pip install --no-deps --force-reinstall torch==2.8.0 torchaudio==2.8.0
  torchvision==0.23.0 --index-url https://download.pytorch.org/whl/cu128` (o instalador já faz).
- No app Claude Desktop (MSIX) o `%LOCALAPPDATA%` do app é virtualizado
  (`AppData\Local\Packages\Claude_*\LocalCache\Local`). O que o app grava fica lá; o que o
  instalador grava por fora vai para a pasta real, que o app também enxerga.
- Caminho relativo do bruto quebrava o enquadramento (ele roda dentro da pasta de trabalho):
  o `transcrever.py` grava o caminho absoluto.
- Respiração x voz: testados Silero VAD e parselmouth. O Silero dá 0,5–0,8 de "fala" para
  respiração, então não separa melhor que o detector de energia em duas faixas do
  `montar_corte`. Não troque.
- Whisper com `condition_on_previous_text=False` (com tomadas repetidas o modelo pula texto).
- `ffmpeg drawtext` dá segfault: rotular quadros com Pillow. OpenCV não abre caminho com
  acento: frames vão por pipe do ffmpeg.
- Extrair quadro: com o ASS aplicado NA extração, `-ss` depois do `-i` (senão a legenda recomeça
  do zero). Do vídeo final (legenda já queimada), `-ss` ANTES do `-i`: mesmo quadro (md5
  conferido), sem decodificar o vídeo desde o início. Só isso levou a conferência de 480 s a 84 s.
- **loudnorm "linear" vira compressor dinâmico sem avisar** quando o ganho estoura o teto de
  pico (os brutos vêm a −21/−23 LUFS: +7 a +9,5 dB). O render usa ganho linear + limitador
  só nos picos (`alimiter`, `level=false`, `latency=true`) e registra o modo.
- `ebur128` só imprime o pico real com `peak=true`.
- Whisper de conferência só na parte falada e com VAD: no silêncio da CTA ele inventa texto.
- **O Whisper engole repetição** ("dá aquela... dá aquela" vira uma vez só). O `decupar_auto`
  e o `conferir.py` fazem passadas literais (prompt neutro de gaguejo, janela curta) e acusam
  palavra repetida. Anáfora aprovada vai em `T\repeticoes_ok.txt`.
- Corte sobrando no fim do trecho ("demorou para ele começar a falar") e pausa longa ("talvez
  seja") foram reprovados pelo usuário: margens de 0,05 s, borda estendida no máximo 0,10 s,
  toda pausa interna > 0,30 s encurtada para 0,16 s.
- Acento de linha grande embaixo de outra linha some dentro da letra de cima (L, E, T): o
  vão entre linhas é calculado letra a letra (`vao_entre`) e o contato da sombra fica abaixo
  de todas as linhas. Nunca volte o contato para cima da linha de baixo.
- Nunca cortar com `-c copy` (pega o quadro-chave errado); o render sempre recodifica.
- **Nunca `-r` no intermediário de cada segmento**: a busca cai meio quadro antes e o `-r`
  duplicava o 1º quadro e descartava o último (imagem 33 ms atrás do áudio em metade dos
  segmentos). O intermediário usa `-fps_mode passthrough`; o encode final refaz o tempo pelo
  número do quadro (`setpts=N*1001/30000/TB`). A busca `-ss` antes do `-i` é exata.
  O `conferir.py` compara quadros do final com o bruto e acusa qualquer desvio de sincronia.
- O bruto Sony vem marcado xvYCC (iec61966-2-4): o render marca BT.709 (`setparams`).
- Render existir não é render certo: `conferir.py` + olhar as folhas antes de mostrar.
- Paralelismo validado bit a bit: intermediários (6 por vez), extrações da conferência (8) e
  enquadramento (NVDEC + 6 detectores). A imagem e o áudio saem com o mesmo md5 do modo serial.
- Agente em segundo plano pode travar sem gravar nada (vídeo 2: 18 min): sempre com prazo.
- **Última palavra da frase sumia** ("comenta GPS" cortado, 2 vezes): o Whisper marcou o fim cedo e a
  fala real passava da janela de busca (`w1 + 0,45 s`), então o `acha_fala` descartava o pedaço
  inteiro. Agora estende até 1,2 s, sem invadir a próxima palavra do bruto (28/09/2026).
- **Gaguejo colado na emenda** ("E... e você sabe", "mas... mas sem destino"): o Whisper estica UMA
  palavra por cima da pausa e o corte emenda as duas. `emendas_literal.py` (roda no `montar` da TD/ES)
  transcreve cada emenda em modo literal e acha "pedaço curto dentro de uma palavra que continua no
  pedaço seguinte"; sugere o `INICIO`/`PARTE`. A conferência da TD/ES não tinha passada literal.
- O `seg` de cada palavra do `palavras_corte.json` vinha do tempo do Whisper; o `alinhar.py` agora
  recalcula pelo tempo alinhado (o zoom por emenda dependia disso).
- Frase paralela tomada por "tomada refeita" (começa com as mesmas 4 palavras e segue diferente): a
  proposta agora marca DÚVIDA em vez de tirar a frase.
- **Espacinho em branco nos cortes** (28/09/2026, "dá para deduzir que ele está lendo"): o envelope de 30 ms
  com limiar pelo piso do bruto (−51 dB) tratava ruído de sala e respiro (−49 dB) como voz, e pausas < 0,30 s
  dentro da frase nunca eram cortadas (17 s de silêncio num reel de 2:36). Agora `borda_voz.py`: 48 kHz,
  5 ms, limiar pela VOZ (−26 dB do volume típico dele), voz = volume OU tom (autocorrelação 70–450 Hz);
  pedaço só de chiado e sem tom sai (respiro/estalo), salvo colado ≤ 30 ms numa palavra (o "s" final).
  Regra só por tom comeu voz fraca ("a partir" → "tir"): não use. Depois de mexer nisso, confira que
  nenhuma palavra sumiu (Whisper no `audio_corte16k.wav` × `palavras_corte.json`).
- **Fim/começo de palavra cortado** (v3, 29/09/2026: "certo", "a rota", "informações", "escolhido", "perguntas"):
  o Clailton solta o "s" final e a soltura da vogal SEPARADOS, fracos (−35 a −45 dB) e sem tom — a regra do
  respiro jogava fora. Diferença física medida: final de palavra = chiado AGUDO (40–97% da energia > 4 kHz);
  respiro/estalo = grave (1–13%). Regras (`borda_voz.py`): pedaço agudo até 0,35 s depois de uma palavra é
  dela; as bordas seguem a ONDA FRACA (`estende`: agudo acima de piso+10 ou som acima de piso+16, sem pular
  buraco > 80 ms, até 0,10 s antes / 0,12 s depois) — é o que o usuário circulou em amarelo na onda;
  o fim da frase pode passar do corte original até 0,40 s se a voz continua (`FIM_EXTRA`), sem chegar na
  próxima palavra do bruto; e cada borda só vai até a METADE da pausa (senão as duas se cruzam e o trecho
  do meio toca duas vezes — pausa maior que a original, 0:15 da v3).
- **Áudio "estourado"** (v3): o bruto já vem com picos no teto (0 dBFS, 3 pontos estourados na gravação);
  subir para −14 LUFS fazia o limitador achatar 4,7% do vídeo em até 4 dB. Padrão agora: **−16 LUFS** e
  limitador suave (attack 7 ms, release 200 ms) só nos raros picos. Dica de gravação: ganho do microfone 3–6 dB
  mais baixo.
- **Legenda "quebrada"** (09/10/2026, 4 vídeos): (a) escada com linha curta ("A", "SE", "AÍ VAI") deixava a
  linha solta, longe das outras — agora linha < 200 px na escada vira **esquerda** sozinha (`ESCADA_LINHA_MIN`,
  aviso "escada com linha curta"); (b) "direita" alinhava a última linha só com a penúltima e ficavam duas bordas
  direitas ("TORCENDO / PARA QUE ELE / NÃO ACONTEÇA") — agora fecha na borda da linha MAIS LARGA. Ao escrever a
  legenda, evite escada com palavra curta solta na 1ª linha (junte "A RESPONSABILIDADE" ou use esquerda).
- **Pausa natural cortada = palavra "comida"** (09/10/2026, 2ª rodada: "escuta", "tempo", "feito", "respeito" e a fala final do "Tem gente escrota" picotada): o problema não era só a borda, era cortar TODA pausa ≥ 0,12 s. Pontuação do roteiro/Whisper NÃO serve para decidir (o usuário: "pelo roteiro vai ficar difícil de acertar"; o Whisper do bruto pontua ~7% das palavras).
- **Pausa natural de até 0,9 s = "gap estranho"** (11/10/2026): a correção de 09/10 deixou pausas de 0,5–0,75 s e o reel de 1:07 foi para 1:17; o usuário reprovou nos 11 vídeos. Ficou o meio-termo: ritmo justo (até 0,30 s fica, maior vira 0,22 s) + as proteções de borda. Não volte nem ao corte de 28/09 nem ao ritmo natural.
- **Corte em cima de estalo/respiro soa como palavra cortada** ("feito" do Palhaço, 09/10/2026: a palavra acabava limpa, mas a borda caía no meio de um estalo de boca 150 ms depois). A borda agora vai para o quadro mais silencioso entre o fim da voz e a borda calculada (`borda_voz.nivel/quieto`, em `aparar`).
- **Trecho sem palavra** (0,5 s de vento antes de "Elas"; "vo-" antes de "Você tenta"): a conferência reprova "trecho sem palavra". Corrija com `INICIO n i@t` (t = começo da palavra certa).
- **Erro de gravação que fica no vídeo = SOBRA DE TOMADA ERRADA** (05/11/2026; padrão de ~20 notas da Sala: "aqui
  ficou um erro de gravação", "repetiu duas vezes", "engasgou", "você manteve a versão do erro"). Ele começa a frase,
  erra, para e fala de novo. Dois jeitos de sobrar:
  1. **frase inteira dita 2x**: a decupagem agora avisa `⚠ recomeço` (sequência de 3+ palavras que volta em até 12
     palavras, dentro da frase ou na passagem para a seguinte) com o ajuste provável;
  2. **pedacinho do começo errado (0,2–0,7 s) colado antes da tomada boa** ("Mas... Mas o que eles não sabem", "pode
     até. Pode até aumentar", "E... E mesmo assim"): o Whisper estica a 1ª palavra da tomada boa por cima do erro, o
     `INICIO`/`PARTE` sem `@t` começa no tempo esticado e o corte leva o erro junto. Depois do alinhamento o pedaço
     fica sem nenhuma palavra. O `montar_corte.py` agora acha esses pedaços (`achar_sobras`), grava `T\sobras.json` e
     monta de novo sem eles, mantendo as palavras (só com o alinhamento forçado feito). Fica só o pedaço em que o bruto
     tem uma palavra inteira que não se repete logo depois (palavra que a legenda perdeu: "Assustadora." no Tome
     Cuidado), com aviso. Calibrado em 21 pedaços de 16 reels: todos os começos errados saem.
  - **Nunca aceite "trecho sem palavra" como pausa natural.** No lote de 05/11 os 5 avisos que deixei passar eram
    sobra de tomada (Feijão 2, Jogo da Vida 2, Deu Ruim 1) e o usuário achou o do Feijão. Ouça só o pedaço isolado:
    som de voz ali = sobra, sai.
  3. **tentativa escondida dentro do pedaço** (06/11/2026, Saudades voltou 3 vezes): "Hoje você... Hoje você pode até
     voltar" saiu na transcrição como uma tentativa só, sem palavra repetida e sem pedaço órfão. Sinal: depois do
     alinhamento, duas palavras seguidas no mesmo pedaço com mais de 0,85 s entre elas; a conferência agora reprova.
     Corrija com `INICIO`/`PARTE` com `@t` no silêncio entre as tentativas (meça a energia em passos de 0,1 s).
  - Fim de frase com começo errado colado ("dólares... mas | Mas não existe"): `FIM n i@t` (novo, 06/11/2026).
  - Para desfazer uma sobra tirada por engano: apague a linha dela em `sobras.json` e rode `montar` de novo com
    `--sem-sobras`.
- **Tirar palavra de apoio no meio da frase quebra a emenda** ("acostumou, [então,] a se abandonar" soou estranho): se a palavra está colada na mesma tomada, deixe no áudio e só tire da legenda.
- **Palavra "cortada" antes da emenda** (09/10/2026: "circo", "manda", "escuta", "grupo"): o corte parava ~37 dB
  abaixo do pico, no meio da soltura da vogal, com saída de 8 ms. Agora `borda_voz.cauda` segue a vogal até o
  silêncio (piso + 6 dB, até `CAUDA_MAX` 0,10 s, parando antes de novo ataque) e o render faz saída suave de 25 ms
  (`FADE_FIM`). As emendas ficam com ~0,10–0,20 s (dentro do 0,10–0,26 s da referência).
- **Soltura TARDIA da última vogal cortada** (13/10/2026, 7 palavras em 2 vídeos: "crescimento", "certo", "escuta",
  "grupo" 3x, "desrespeito"): ele solta o "o"/"a" final DEPOIS de um vão de 60–120 ms, fraco (piso+8 a +24) e curto
  (0,1–0,25 s); o `estende` desistia no vão (> 80 ms) e o corte caía no meio dele. Agora `borda_voz.soltura` acha esse
  pedaço (começa até 0,15 s depois da voz, dura <= 0,25 s, abaixo de lim+6, silêncio de 40 ms depois) e o `aparar` o
  inclui. No áudio do Adobe vale sempre (respiro já saiu); no bruto só se tiver tom (vogal; respiro/estalo não têm).
  Testado em 35 vídeos: pega as 7, e no Palhaço só mexeu no "circo" (reclamado em 09/10). Conferência rápida depois
  de qualquer corte: nenhum fim de trecho com voz acima de piso+6 nos 0,15 s seguintes.
- **Legenda em cima do rosto depois de refazer o corte** (13/10/2026, "Comece um negócio" 1:42): o `rosto_corte.json`
  era do corte de 08/10 e o corte mudou (v3, v4...), então o queixo era lido no tempo errado. Agora o `finalizar`
  mede o queixo de novo (`enquadrar.py --so-rosto`, mantém o recorte aprovado) sempre que o corte é mais novo
  que o `rosto_corte.json`. Bloco de 3 linhas que não cabe abaixo do queixo: divida em duas telas.
- **Falso começo escondido NA PAUSA** ("populi-... popularidade", 09/10/2026): o Whisper juntou tudo numa palavra e o
  `aparar` manteve o pedaço de voz da pausa antes da frase. Sinal: no alinhamento a palavra atravessa a emenda
  (+0,73 s). O `conferir.py` agora reprova "palavra X atravessa a emenda" (> 0,4 s): ouça/olhe e corrija com
  `INICIO n i@t` (t = começo da palavra certa).
- **Palavra do roteiro x Whisper com a terminação diferente** ("comece" x roteiro "começa"; o usuário confirmou
  "começa"): quando só a flexão muda e o som é parecido, confira com `ctc_candidatos.py`; empate → vale o roteiro.
- **Conferência com "E E" na emenda** quando ele fala "e é aí": o Whisper literal tira o acento. É falso alarme:
  ponha `E` em `T\repeticoes_ok.txt`.
- Editar arquivo da skill por script Python dentro do bash: a barra invertida de caminho vira
  caractere de controle (o `\r` de `T\repeticoes` virou quebra de linha). Use as ferramentas de
  edição do Claude ou `chr(92)`, e confira em bytes (modo texto converte CR em LF e esconde o erro).

---
name: reels-tela-dividida-clailton
description: Edita reels no formato TELA DIVIDIDA do Instagram do Clailton (Legacy Educação) a partir do bruto (4K, câmera deitada ou não) e do roteiro — decupagem e corte colado na voz (da skill novela), gancho em tela dividida com imagem em cima e tarja preta na emenda, Clailton em aberto/fechado (zoom seco só na emenda, zoom animado fora dela, olhos sempre na mesma altura), cenas de filme/série/desenho (cultura pop) em tela cheia entrando na palavra que ilustram (busca automática em YouTube/TikTok/DuckDuckGo, ranking por CLIP, filtros de marca d'água, texto queimado e logo), foto só para fato, cartão para print, legenda pequena SF Pro Text Black com sombra v3, flash na saída do gancho, CTA digitada e camada de estilo "película" (textura de papel e retícula fixas, grão, poeira, cor contida, vinheta). Entrega 1080x1920 em qualidade máxima e, se pedido, pacote para o Premiere (XML FCP7 + mídia + legenda com transparência). Use sempre que o pedido for editar/finalizar um reel "TD"/"tela dividida" do Clailton, arquivos Reels_Clailton_TD_*, "edita com imagens", "reel com imagem em cima", "igual ao Não confie no ser humano", ou exportar esse reel para o Premiere.
---

# Reels TELA DIVIDIDA — Clailton

Padrão medido nos 6 reels da equipe (Não confie no ser humano 1,81 mi · Me mostra teu quarto 561 mil ·
Fórmula 316 mil · Duty Free · STF · 6 tipos). **Números e regras: `referencia/estilo-tela-dividida.md`.
Como decidir as imagens: `referencia/regras-plano-visual.md`** (leia antes de escrever o plano).

**A skill aprende com cada revisão (regra do usuário, 16/11/2026):** antes do plano, leia
`referencia/licoes_revisao.md` (o que o usuário já corrigiu: zoom, imagem certa, enquadramento, corte, som). Ao
fazer uma v2, v3..., para cada nota pergunte "isso vale para os próximos vídeos?"; se sim, escreva a regra lá (ou no
código, e registre lá) ANTES de entregar. O objetivo é cada vídeo novo chegar com menos notas que o anterior.

## O entregável

| Item | Padrão |
|---|---|
| Formato | 1080×1920, 29,97 fps, H.264 High CRF 18 slow, BT.709, AAC 320k (era CRF 10, ~75 Mb/s: pesado demais para o usuário); voz −16 LUFS / −1 dBTP (limitador suave) |
| Gancho (0–3/8 s) | tela dividida: imagem em y 0–768, Clailton embaixo; legenda vira **tarja preta** na emenda; saída com **flash** |
| Clailton na tela dividida | **UM recorte só no vídeo inteiro** (mesma escala e mesma altura em toda dividida, gancho e linhas `dividida`; nada de aberto/fechado nem zoom ali) e **cabeça inteira abaixo da emenda + desfoque** (topo ≥ 918 px no pior caso, quando ele levanta a cabeça). Usuário, 14/12/2026: "CLAILTON A CADA CORTE SUBINDO E DESCENDO, MANTENHA O MESMO ENQUADRAMENTO QUANDO ESTIVER EM SPLIT SCREEN", "CABEÇA DO CLAILTON ESTÁ CORTADA". Código: `enquadramento_fixo()` no `enquadrar_td.py` |
| Clailton | parado; **aberto** (rosto 30% da largura) e **fechado** (1,5×) por corte seco; fechado nos fechos de frase e depois de emenda de tomada (automático). **Regras de zoom do usuário (28/09/2026), padrão:** zoom seco (aberto ↔ fechado) **só na emenda**; fora da emenda só **zoom animado** (keyframes, entrada/saída suaves, ~18% em 0,55 s no rabo da frase, segura até a emenda); **olhos na linha padrão no corte**: enquadramento padrão = aberto; no 1º quadro depois do corte que entra no zoom, o fechado é posicionado só na altura para os olhos caírem na linha padrão do aberto (lateral centrada, fechado parado). Zoom só em corte visível (≥ 0,35 s de pulo). **Enquadramento (usuário, 14/12/2026: "CORTOU A CABEÇA DO CLAILTON", "A CADA CORTE SUBINDO E DESCENDO, MANTENHA O MESMO ENQUADRAMENTO", "RESPEITE A SAFE ZONE"):** UM aberto para o vídeo inteiro (câmera parada, sem recorte por tomada); **cabeça inteira e topo abaixo de ~260 px em tela cheia** no pior caso (`TOPO_CHEIA` 275), boca acima de 1500; o fechado só entra se couber (cabeça medida a cada 0,25 s), senão fica no aberto; `ZOOM_SEM_FOLGA` **desligado** (cortava a careca). Com bruto fechado o vídeo pode sair sem fechado: está certo. Detalhes: `referencia/licoes_revisao.md`, "Enquadramento do Clailton" |
| Imagem | ~30–40% do tempo, entra no início da palavra que ilustra; **padrão = cena de cultura pop em vídeo** (filme, série, desenho) que mostra o que ele fala; foto só para fato (pessoa, marca, livro, notícia), com zoom-out ~5%/s; vídeo sem zoom e sem som; cartão para print; `dividida` quando ele comenta a imagem |
| Emenda da tela dividida | **degradê de desfoque** entre o B-roll e o Clailton, sem linha seca (`costura` no `render_td.py`, `COSTURA_ALT`/`COSTURA_BLUR` no `td_comum.py`; usuário 26/10/2026) |
| B-roll (usuário, 26/10/2026) | **nada de vídeo de banco gerado por IA** (no Freepik, filtro `ai=excluded`; imagem de IA só quando ele pedir, ex.: Google Flow), **nenhum B-roll repetido** no mesmo vídeo e estética **mais sombria/escura**, mas legível no celular; trecho mais curto que o uso congela: confira a duração |
| Tempo mínimo na tela | **nada pisca**: imagem/cena ≥ 1,0 s; Clailton entre duas imagens ≥ 1,0 s (menos que isso a imagem emenda na próxima); sobra do Clailton colada numa emenda de tomada (< 0,5 s) vira imagem. Automático em `plano_td.py`; exceção só com `rapido` na linha (lista, ≥ 0,6 s) |
| Enquadramento do B-roll | recorte no ASSUNTO, por plano da cena: o reenquadramento testa 9 posições do 9:16 (e 5 da faixa de cima) e fica com a que mostra a ação E o personagem, sem cortar rosto ao meio; entrada do trecho sem pedaço de outra cena nas pontas |
| Estilo "película" | **só no B-roll** (tela cheia de imagem: o quadro todo; tela dividida: só a faixa de cima; o Clailton fica limpo), antes da legenda: textura de papel + retícula de pontinhos (4,43 px, 14°) FIXAS na tela, grão animado leve, poeira de 1–2 quadros, saturação 0,85, curva em S leve, vinheta. Medido na referência do usuário (instagram.com/p/Dc1tvV3sTO-) e calibrado para sobreviver à recompressão do Instagram. Força por vídeo: `ESTILO 0.7` no plano (0 desliga) |
| Legenda | 1–4 palavras, SF Pro Text Black maiúscula 34 px, y=1175, sombra v3, troca seca na palavra |
| Final | **desde 16/11/2026: música + CTA "me segue"** (depois do `finalizar`: `trilha.py` e `trocar_cta.py`, ver `referencia/licoes_revisao.md`, "Som e final"). O render ainda gera a CTA preta digitada (a da novela) com o **som de teclado padrão** da novela (`reels-novela-clailton/assets/cta_teclado.mp3`, usuário 30/09/2026) sincronizado com a digitação (1º toque na 1ª letra; `conferir_td.py` reprova se sair mais de 1 quadro); `SEMCTA` no reel de salvamento |
| Pasta | `Reels Editados/<nome> - EDITADO.mp4` na raiz do projeto; trabalho em `_trabalho/<slug>/` |
| Premiere (opcional) | `Reels Editados/<nome> - PREMIERE/` (XML + mídia + legenda_alpha.mov + legenda.srt) |

## Regras do usuário de 15/12/2026 (valem para TD, NV e ES; ler antes de editar)

- **Música até o fim (22/12/2026, regra fixa):** havendo música, a CTA final nunca a corta; ela segue até o último quadro, com fade só no 1,5 s final. Nunca congelar quadro antes da CTA.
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
   abaixo no vídeo (só nesses casos; respeitando a área segura do Instagram). Vale também para o B-roll: o texto não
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

**Conferência automática (obrigatória antes de subir; usuário 15/12/2026):**
`"$P" ~/.claude/skills/reels-novela-clailton/scripts/conferir_regras.py <T> "<final.mp4>" --voz "<sem_musica.mp4>"`
confere sozinha as regras 1–14 no vídeo PRONTO (olhos entre planos, cabeça cortada, piscada entre B-rolls, B-roll
repetido ou no meio da palavra, silêncios pelo som da voz, sobra nos cortes, Adobe, texto sobre rosto do Clailton e das
pessoas do B-roll, música x voz por segundo, legenda atrasada/adiantada e palavra dita que falta na legenda) e gera
`T/qa/regras.txt` + `folha_regras_NN.jpg` (quadro a cada 2 s, rostos em verde, texto no rosto em vermelho).
Código 3 = REPROVADA: corrige e roda de novo; nunca sobe reprovado. Exceção combinada com o usuário vai em
`T/silencios_ok.txt` (silêncio com gesto) ou `T/regras_ok.txt`. Os itens "CONFERIR" (sentido do B-roll) são olhados por você.

**Portão:** o 1º vídeo de um lote é mostrado ao usuário antes dos outros (com `--geral`), incluindo
`qa/fundo_mais_claro.png` (regra global: legenda testada no fundo mais claro).

**Música já na v1 (16/11/2026; antes a música entrava depois, pelo usuário)**, escolhida **primeiro entre as favoritas
do Clailton no Spotclai** (23/11/2026; `reels-novela-clailton/scripts/favoritas.py`, regra completa na skill
`reels-novela-clailton`, "Trilha na primeira versão"). **Nada na nuvem:** Gemini (plugin /watch)
foi testado em 27/09 e descartado "por enquanto" (lento, falhou com 503, e manda o vídeo
para fora); não propor de novo sem ele pedir. Lacuna que o teste mostrou e as folhas de
revisão não pegam: imagem que contradiz a fala, legenda branca sobre imagem branca e
palavra faltando no áudio — confira isso a olho na revisão.

## Ambiente (Windows)

- `P = %LOCALAPPDATA%\reels-novela\venv\Scripts\python.exe` (ou `...\corte-viral\venv\...`), sempre com
  `PYTHONUTF8=1`. `S = %USERPROFILE%\.claude\skills\reels-tela-dividida-clailton\scripts`.
- Depende da skill **reels-novela-clailton** instalada (transcrição, decupagem, corte, alinhamento,
  fonte/kerning, CTA, áudio) e da venv do alinhador (`venv-align`: torch CUDA; roda o CLIP).
- Extras: `yt-dlp`, `ddgs` e `curl_cffi` (TikTok) na venv principal, `timm` na venv-align (detector de
  marca d'água), Node (JS do YouTube), modelo `openai/clip-vit-large-patch14` no cache do Hugging Face
  (1,6 GB); `models/` da skill: detector de marca d'água (LAION) e de texto (PP-OCRv3), baixados sozinhos.
  `P S\verificar_td.py` confere tudo antes do 1º vídeo.
- **Acervo local de B-roll** (seção própria abaixo): pasta com cenas já baixadas e catalogadas. O caminho
  muda por PC e fica em `%LOCALAPPDATA%\reels-novela\acervo.txt`; `P S\acervo_td.py onde` mostra.

## Modo rápido — ~10–15 min por vídeo (medido: teste de 1:44)

`T = <projeto>\_trabalho\<slug>`.

0. **Roteiro** — `P S\td.py roteiro "<roteiro.md|.docx|.txt>" T`: separa a fala (`T\roteiro.txt`, que a
   decupagem compara) do 1º FRAME + MAPA DE ÂNCORAS (`T\ancoras.txt`, base do plano visual). Colado na
   conversa: grave o texto em um .md e rode o mesmo comando.
1. **Preparar** — `P S\td.py preparar "<bruto>" T` (~15 s–1 min). Igual à novela.
2. **Revisar a decupagem** — como na novela (`decupagem_proposta.txt` → `decupagem_ajustes.txt` →
   `P <novela>\scripts\decupar_auto.py T --aplicar T\decupagem_ajustes.txt`). Regras: SKILL da novela.
   **Erro de gravação (05/11/2026):** `⚠ recomeço` na proposta = frase dita 2x, aplique o provável; o pedacinho do
   começo errado colado antes da tomada boa o `montar_corte.py` tira sozinho (`sobras.json`). Nunca aceite "trecho
   sem palavra" como pausa natural. Detalhes: SKILL da novela, "Erro de gravação que fica no vídeo".
3. **Montar** — `P S\td.py montar T` (~20 s–1 min): corte colado na voz + alinhamento e, junto,
   **rotação automática** (câmera deitada) + recortes aberto/fechado/dividida por tomada.
   Aviso "bruto fechado" = rosto já grande no quadro: o aberto fica o mais aberto possível.
   No fim roda `emendas_literal.py` (skill novela): transcrição literal de cada emenda. **"REPETIÇÃO NA
   EMENDA"** = gaguejo colado no corte ("E... e você sabe", "mas... mas sem destino"): junte o ajuste
   sugerido de `T\emendas_literal.txt` ao `decupagem_ajustes.txt`, `--aplicar` e `montar` de novo.
4. **Plano visual (você)** — leia `T\palavras_legenda.txt` (+ `T\ancoras.txt`, se houver) e escreva
   `T\plano.txt` seguindo `referencia/regras-plano-visual.md`: **para cada trecho, a cena famosa que
   mostra aquilo** (cultura pop em vídeo; foto só para fato). Uma linha por imagem; o resto é
   automático. `P S\td.py plano T` → confira `T\timeline.txt` (ritmo, % de imagem, avisos).
   **Acervo primeiro:** para cada frase que pede imagem, ache a situação em `referencia/mapa_situacoes.md`
   (70 situações tiradas dos reels do Clailton, cada uma com as cenas do acervo que a traduzem: o que
   mostra, **o que significa**, frases em que entra, quando NÃO usar, força ★, se funciona na vertical).
   Escolha pelo SENTIDO da frase, não pela palavra; frase fora do mapa → Grep pelo sentido em
   `referencia/acervo_catalogo.md`. Evite cena que está em `referencia/acervo_uso.tsv` nos últimos reels
   (o `finalizar` registra sozinho o que entrou). Achou → `acervo=<código> t=<segundo>` na linha (mantenha
   a busca e o `en:`: sem o acervo no PC, a linha cai na busca online). A cena exata está na folha
   `<acervo>\_catalogo\folhas\<código>_p1.jpg`.
5. **Buscar** — `P S\td.py buscar T` (~2–4 min com 15 cenas; 1 item com `--so`: ~30 s): filme/vídeo
   pelo YouTube (2 vídeos por item, canal oficial primeiro) + TikTok (1; cena já na vertical — o TikTok
   às vezes bloqueia o IP: segue só com o YouTube); o CLIP acha a janela da cena na prévia de 1 quadro/s
   e só as 2 melhores janelas descem em HD. Somam-se aos candidatos, sem download: os **2 vídeos do
   acervo local** mais parecidos com o `en:` (índice CLIP pronto; obra citada na busca pesa) e, se a
   busca cita um filme/série que tem **montagem só de imagem** nos canais @theclipof ("Visuals - X (4K)")
   ou @TheBeautyOf ("The Beauty Of X"), essa montagem inteira (`referencia/montagens_youtube.tsv`).
   Na folha, a origem aparece como "acervo SUC-01 t=95". Imagem pelo DuckDuckGo (PT + EN; troca de backend sozinho
   quando volta lixo). Filtros: marca d'água, texto queimado (legenda/crédito/legenda de TikTok), logo
   escrito no canto, PNG falso, tarja. Depois do HD, o **reenquadramento** (`reenquadrar_td.py`) refaz a
   nota de cada trecho pelo que APARECE no recorte (ação + nome do filme + nitidez/luz + rosto inteiro).
   A resolução conta pelo quanto o recorte é ampliado: em tela cheia, abaixo de 720p fica borrado.
   Folhas `T\qa\candidatos_NN.jpg` (até 4 candidatos por item, já no recorte escolhido). Etiqueta
   vermelha:
   - MARCA?, TEXTO, LOGO?;
   - **LARGA** — no 9:16 a cena perde o sentido. `LARGA→div` = na faixa de cima funciona: troque a
     linha para `dividida` e rode `td.py plano`, sem buscar de novo;
   - **ESCURO**;
   - **BAIXA** — resolução baixa para tela cheia;
   - **PISCA** — pedaço de outra cena de menos de 0,6 s, ou corte a cada menos de 0,9 s (edição de fã,
     trailer): evite; é o "piscou" que o usuário reprovou.

   Olhe as folhas como o espectador ("dá para entender em 1 s?"), inclusive **logo de streaming
   desenhado (hulu, Netflix, FOX)**, que o detector de texto não pega. Escreva só as trocas em
   `T\escolhas.txt` (`b03 2`, `b14 igual b07`) e `P S\td.py escolher T`.
   Item sem candidato bom: melhore a busca no plano, `td.py plano T` e `td.py buscar T --so b05`.
   Ilustração gerada: salve em `T\midia\<id>.png` (tipo `ia`).
6. **Prévia (opcional)** — `P S\td.py previa T 20` (render rápido dos 20 s iniciais).
6b. **Legenda no rosto** — `P S\legenda_no_rosto.py T` (16/11/2026): nenhuma tela de legenda pode atravessar o fim
   de uma `dividida`; se acusar, ajuste a linha no plano e rode `td.py plano` de novo.
7. **Finalizar** — `P S\td.py finalizar T "<projeto>\Reels Editados\<nome> - EDITADO.mp4" [--premiere] [--geral]`
   (medido no teste de 1:44: legenda 1 s, render com estilo 153 s, conferência ~50 s, Premiere 30 s).
   Código 0 = aprovado. `--estilo 0` no render = sem a camada película (render ~95 s).
8. **Olhar** — `T\qa\folha_imagens.jpg` (cada imagem com a fala: a correlação está certa?),
   `T\qa\fundo_mais_claro.png`, `T\qa\zoom_olhos.jpg` (olhos na mesma altura nas trocas de zoom),
   `T\qa\relatorio.txt` (avisos, **fontes das imagens**), `T\qa\enquadramento.txt` (+ `enquadramento.jpg` se reprovar:
   cabeça cortada, no cabeçalho do Reels ou na emenda da dividida). No 1º do lote, também `folha_geral_NN.jpg`.
9. **Entregar** — vídeo (+ pasta PREMIERE) e relatório curto: tempo por etapa, diferenças fala × roteiro,
   imagens com possível direito autoral (trecho de filme) ou marcadas "MARCA?", decisões a confirmar.

Correções: trocar imagem → `escolhas.txt` + `td.py escolher` + `finalizar`; mudar tempo/imagem →
`plano.txt` + `td.py plano` (+ `buscar --so`) + `finalizar`; trocar tomada → decupagem → `montar` →
refazer o plano (os índices mudam).

## Economia de tokens e tempo

- Uma conversa por vídeo (ou lote pequeno); modelo escolhido antes, sem trocar no meio.
- O que custa token é olhar imagem: **folhas de candidatos (1–3) + folha de imagens + fundo mais claro**.
  Não abra imagem por imagem. `folha_geral` só no 1º vídeo do lote.
- O plano é curto (15–30 linhas). Não escreva legenda nem zoom: saem por regra.
- Lote: o agente `td-planejador` escreve o plano de outro vídeo em paralelo (com prazo de 6 min).

## Onde ajustar

| Quero mudar | Onde |
|---|---|
| altura da emenda, enquadramento aberto/fechado, zoom da foto, cartão, flash | `td_comum.py` (bloco de constantes) |
| tempo mínimo na tela (imagem, Clailton entre imagens, lista rápida) | `plano_td.py` (`MIN_IMAGEM`, `MIN_CLAILTON`, `MIN_RAPIDO`, `MIN_LASCA`) |
| recorte do B-roll no assunto, entrada do trecho, LARGA/ESCURO | `reenquadrar_td.py` (`N_POS`, `MIN_PLANO`, `MARGEM`, `ESCURO`) |
| tamanho/posição/espaçamento da legenda, tarja, número grande, etiqueta | `td_comum.py` (`LEG_*`, `TARJA_*`, `NUMERO_*`, `ETIQUETA_*`) e `legenda_td.py` |
| quebra das telas de legenda, trocas "tô→ESTOU", censura (EST*PRO) | `plano_td.py` (`custo_tela`, `TROCAS`, `CENSURA`, `FRACAS`) |
| regra do aberto/fechado e do zoom animado | `plano_td.py` (`auto_zoom_cortes`) e `td_comum.py` (`ZOOM_SUAVE*`, `PLANO_MIN`, `FECHADO_MAX`, `ABERTO_MAX`); `ZOOMLIVRE` no plano volta ao `auto_fechado` antigo (zoom seco no meio da fala — o usuário reprovou) |
| olhos na linha padrão | `plano_td.py` (`olhos_na_linha`: linha padrão = mediana dos olhos no aberto; fechado só na altura, pelos olhos médios da entrada e da saída do trecho, medidos no bruto por `Olhos`; `melhor_fechado`, `zoom_animado_seguro`); `td_comum.py` (`rect_zoom`, `rect_plano`); conferência `olhos_qa.py` |
| enquadramento fixo, área segura, cabeça inteira (14/12/2026) | `td_comum.py` (`TOPO_CHEIA`, `BOCA_MAX`, `DIVIDIDA_TOPO_MIN`, `DIVIDIDA_BOCA_MAX`, `OLHO_TOL`, `ZOOM_BOM`, `ZOOM_SEM_FOLGA` = 0); `enquadrar_td.py` (`enquadramento_fixo`; `TD_ENQ_POR_TOMADA=1` volta ao recorte por tomada); conferência que reprova: `enquadramento_qa.py` (no `td.py finalizar`, folha `qa/enquadramento.jpg`) |
| acervo local (vídeos por item, peso da obra citada, onde fica) | `acervo_td.py` (`K_VIDEOS`, `+3.0` da obra, `CONFIG`) |
| canais de montagem (lista de obras) | `referencia/montagens_youtube.tsv` (atualizar: yt-dlp `--flat-playlist` nos 2 canais) |
| fontes de imagem, filtros, marca d'água, ranking | `buscar_td.py` (`BLOQUEADOS`, `LIMITE_MARCA`, `prior`, `CANAIS_OFICIAIS`) e `clip_rank.py` |
| quantos vídeos por cena, prévia, HD | `buscar_td.py` (`N_YOUTUBE`, `N_TIKTOK`, `QPS`, `HD_POR_ITEM`, `ITENS_JUNTOS`) |
| camada película (textura, retícula, grão, poeira, cor, vinheta) | `estilo_td.py` (constantes no topo); força geral `ESTILO_FORCA` em `td_comum.py`; por vídeo `ESTILO 0.7` no plano ou `--estilo` no render |
| corte/ritmo/áudio/CTA | skill novela (`comum.py`, `montar_corte.py`, `legenda_novela.py`) |

## Imagem e corte da decupagem (05/11/2026)

**Imagem e corte da decupagem** (usuário, 05/11/2026, Louis Vuitton v2): a imagem/vídeo de apoio **entra e sai junto com um corte** da decupagem (no quadro exato da emenda) **ou longe de corte** (≥ 1 s de qualquer emenda). Imagem que sai 0,1–1 s antes ou depois de um corte dá a sensação de pulo duplo ("saiu um segundo antes do corte, ficou estranho"). Tempos das emendas: soma dos `frames` dos `segmentos` do `corte.json` ÷ 29,97. Antes do render, confira cada `inicio`/`fim` contra essa lista e encoste no corte quando estiver perto. Duas imagens seguidas não podem deixar aparecer nem 1 quadro do Clailton entre elas ("piscada"): o `render_final.py` já casa a janela com a grade de quadros e repete o último quadro do clipe. Vale para cenas, fotos e cartões em tela cheia ou em cima.

## Acervo local de B-roll (cenas já baixadas)

Pasta com 158 vídeos (620 cenas com ficha no `mapa_situacoes.md`) (Succession, The Office, Breaking Bad, Better Call Saul, O Lobo de Wall Street,
O Poderoso Chefão, montagens "Visuals" 4K...) organizada em 08/10/2026: `1 SERIES/<obra>`, `2 FILMES/<obra>`,
`3 DESENHOS`, `4 VARIOS FILMES`, `5 GENERICOS/<assunto>`, `6 EFEITOS`, `7 NAO USAR` (marca d'água/texto/
baixa resolução; `evitar` no catálogo, nunca entra), `_catalogo` (folhas de cenas, quadros 1/s, índice
CLIP `clip_acervo.npz`, `mudancas.tsv`), `_extras`. Cada vídeo tem código (`SUC-01`, `BB-06`, `WOLF-03`).
Na raiz: `acervo.json` (catálogo: obra, cenas com tempo/descrição/temas, problemas, nota) e `CATALOGO.md`
(cópia em `referencia/acervo_catalogo.md`, que sincroniza entre os PCs).

- **Onde está:** muda por PC. `P S\acervo_td.py onde`; sem `acervo.txt`, procura `acervo.json` nas raízes
  dos discos (2 níveis) e grava. PC onde foi montado: `E:\B-ROLLS`. PC de render (ELM-157):
  `%USERPROFILE%\Desktop\B-ROLLS` (08/10/2026). Em PC novo, quando o usuário disser onde ficou: `P S\acervo_td.py definir "<pasta>"` e `verificar_td.py`. O índice
  CLIP e os quadros vão dentro da pasta (não precisa reindexar).
- **Vídeo novo** ("cataloga os vídeos novos do acervo"): `P S\acervo_td.py novos` (folhas em
  `_catalogo\novos\N001_p1.jpg` + `novos.json`) → olhe TODAS as páginas (cada miniatura é um plano do
  vídeo inteiro, com o tempo) → mova o arquivo para a pasta da obra com o próximo código livre e nome curto
  → acrescente a entrada no `acervo.json` (mesmos campos dos outros, inclusive `fichas` das cenas boas:
  ini, fim, mostra, significa, use_quando, nao_usar_para, situacoes [ids de `referencia/situacoes_clailton.json`],
  emocao, forca 1–5, vertical sim|dividida|nao; folhas renomeadas para `_catalogo\folhas\<código>_pN.jpg`)
  → `acervo_td.py catalogo` (refaz CATALOGO.md e o mapa de situações) → `"<venv-align>" S\acervo_td.py indexar`.
  Marca d'água, texto em inglês ou resolução baixa → pasta `7 NAO USAR` e `"evitar": true`.
- **Cópia no Drive (usuário, 16/11/2026: "coloca esse banco de broll no drive e vai atualizando por lá também"):**
  `G:\Meu Drive\02. Captação de Vídeos\B-ROLLS (ACERVO)` é a cópia do acervo. Depois de catalogar vídeo novo (ou
  baixar cena nova para o acervo), atualize no PowerShell (só acrescenta/atualiza, nunca apaga no Drive):
  `robocopy "<acervo local>" "G:\Meu Drive\02. Captação de Vídeos\B-ROLLS (ACERVO)" /E /J /R:3 /W:10 /NP /NFL /NDL`
  (no Git Bash o robocopy entende `/E` como caminho: rode pelo PowerShell). PC sem acervo local e com o G::
  `acervo_td.py definir` na pasta local copiada do Drive (o Drive baixa sob demanda; copie antes de usar).
- Não mover/renomear à mão: o catálogo guarda o caminho. Montagens "Visuals" abrem com cartão em inglês
  ("This video is available in 4K"): o catálogo marca o trecho; o filtro de texto também pega.

## Premiere

`--premiere` gera o XML (Final Cut 7) que o Premiere abre em **Arquivo > Importar**: V1 = bruto 4K por
plano com Movimento (escala/posição/rotação; entrada/saída exatas, com sobra para ajustar o corte);
V2 = imagens/vídeos já recortados (foto com zoom-out em quadros-chave); V3 = `legenda_alpha.mov`;
A1/A2 = voz do bruto por trecho com o ganho; A3 = áudio final (desligado). `legenda.srt` para editar o
texto. Fica só no MP4: o flash da abertura, o limitador de pico e a camada película — a textura fixa
vai em `estilo_textura.png` (arraste para uma trilha acima de tudo, modo **Sobrepor**; a cor e a vinheta
dá para chegar perto com Lumetri). A conta do Movimento foi conferida contra o render; a importação em
si ainda não foi aberta no Premiere (confira o 1º projeto).

## Armadilhas já resolvidas (não repetir)

- **Cenas guardadas pela POSIÇÃO (b01, b02...)** (16/11/2026, Fim do Mundo v2): `midia/candidatos.json` e
  `escolhas.json` são por id. Tirar ou pôr uma linha de imagem no plano renumera tudo depois dela e o `buscar` acha que
  já está pronto (folha com cena velha na legenda nova). Na correção: anote o 1º id que mudou e rode
  `td.py buscar T --so bNN,...,bFIM` de lá até o fim (ou mova os dois arquivos para outra pasta e busque tudo).
  Prefira trocar a linha no mesmo lugar a apagar/inserir. `escolhas.txt` também tem que ser refeito.
- **Trecho do YouTube com 403** ("trecho ... falhou: ...%3D%3D"): baixe o vídeo inteiro em HD com
  `python -m yt_dlp --js-runtimes node -f "bv*[height<=1080]"`, recorte com ffmpeg e use `arquivo "...mp4"`.
- **Desenho infantil no YouTube ("This video is not available")**: vídeo marcado "para crianças" não baixa; procure
  outro upload da mesma história (ex.: canal de animação antiga).

- **Bing sem navegador devolve lixo** depois de algumas buscas ("balde furado" → jogador Balde do
  Barcelona; "leaking bucket" → streamer preso). Busca principal = DuckDuckGo (`ddgs`), PT + EN.
- **Marca d'água**: prévia de banco (Freepik premium = mosaico "Magnific", Unsplash+, Designi, pngtree,
  Westend61, dreamstime re-hospedado no Pinterest) passa pelo domínio. Filtro de domínio + detector da
  LAION (`models/watermark_model_v1.pt`, EfficientNet-B3 via timm; `LIMITE_MARCA` 0,6) + o "cara de
  banco" do CLIP só quando destoa dos outros candidatos do item. O CLIP zero-shot sozinho NÃO serve:
  foto de banco limpa (aperto de mão, balde em fundo branco) pontua tão alto quanto a com marca.
  "MARCA?" na folha = conferir em tamanho real.
- PNG "transparente" com quadriculado gravado: `xadrez()` descarta.
- **Tarja preta de filme** (2,39:1 dentro de 16:9 no YouTube): `cropdetect` antes do recorte.
- **Legenda sobre RGB fica cinza** (branco 235): com "YCbCr Matrix: TV.709" o libass comprime a cor.
  A legenda entra DEPOIS da conversão para YUV; na camada transparente do Premiere o .ass vai com
  "YCbCr Matrix: None".
- **Saída rawvideo sem `-fps_mode passthrough` duplica o 1º quadro** quando a busca cai entre quadros
  (plano inteiro 1 quadro atrasado; a conferência de sincronia pegou). Toda decodificação usa passthrough.
- Corte a até 6 quadros de uma emenda de tomada vai para a emenda (senão sobra plano de 1–5 quadros).
- Bruto da tela dividida vem com a câmera deitada e sem metadado: rotação por detecção de rosto.
- Miniatura do YouTube (`i.ytimg.com`) tem texto/cara de youtuber: penalizada no ranking.
- **Texto queimado** (legenda do YouTube, crédito de abertura de filme, legenda de TikTok): detector de
  texto só dentro do recorte que vai aparecer; a janela do trecho foge do texto (Delírios de Consumo:
  créditos em 96–102 s, janela escolhida em 101 s sem crédito no 9:16).
- **TikTok** bloqueia o yt-dlp puro: `--impersonate chrome` (pacote `curl_cffi`). Busca de TikTok = busca
  de texto do DuckDuckGo "tiktok <cena>" (acha as contas oficiais, ex. @breakingbad, em 1080x1920).
- Link de qualquer site no plano (`url=` TikTok, Instagram, X...) é baixado inteiro e cortado aqui.
- Agente em segundo plano pode travar: sempre com prazo (lição da novela).
- **Grão que muda a cada quadro some no Instagram** (recompressão ~2,8 Mb/s) e só engorda o arquivo
  (1,5 GB e render 3,8× mais lento na 1ª versão). O que a referência tem — e sobrevive — é textura
  FIXA na tela (correlação 0,84–1,00 entre quadros vizinhos). Calibre o estilo pelo resultado depois do
  Instagram simulado (VP9 2,8 Mb/s), nunca só pelo master.
- **Logo de streaming** (hulu, Netflix): não é texto para o PP-OCR; olhe o canto na folha de candidatos.
- **B-roll ilegível** (reprovado no v2): recorte 9:16 no centro de cena 16:9 (O Lobo de Wall Street
  virou "nada"), trecho de 272 px de altura ampliado 7× em tela cheia, cena escura, e cenas de 0,7 s
  que "piscaram". Resolvido com reenquadramento por plano, nota pela ampliação, ESCURO/LARGA na folha
  e tempo mínimo de 1 s. O CLIP recorta o CENTRO da imagem: para dar nota ao recorte vertical, ele vai
  inteiro dentro de um quadrado cinza (senão o CLIP vê só o meio do 9:16).
- Repetição (`igual`) mais longa que o trecho original congelava no fim: a busca baixa a duração do
  maior uso, e a conferência compara quadros em miniatura (o grão da película muda todo quadro).
- **Trecho velho passando por novo:** o download em HD falhou (403 do YouTube) e ficou o arquivo de
  mesmo nome da busca anterior. Agora o arquivo é apagado antes de baixar.
- **Entrada escolhida para a duração errada:** o uso real é mais curto que o trecho baixado, e o fim
  do uso caía num pedaço de 0,17 s de outra cena. A entrada é escolhida para TODAS as durações de uso
  da mídia (o item e as repetições começam no mesmo ponto).
- Fantasia/Disney: quase todo upload no YouTube é bloqueado, e o TikTok bloqueia o IP às vezes. Com
  `url=` de um vídeo que funciona, dá para usar momentos diferentes do MESMO vídeo em itens
  diferentes (balde, água, inundação), cada um com a sua janela.
  Cortina/cena escura no topo não é tarja: a conferência só avisa quando há degrau preto → imagem.
- Zoom animado: o plano é decodificado no recorte aberto em resolução maior e ampliado quadro a quadro
  em volta dos olhos (`render_td.quadro_zoom`); a conferência de sincronia pula esses planos. No pacote
  do Premiere ele vai já pronto (`midia/clailton_zoom_NNN.mp4`), sem o bruto por baixo.
- O `seg` das palavras vinha do tempo do Whisper (antes do alinhamento): o zoom por emenda caía no
  pedaço errado. O `alinhar.py` recalcula e o `plano_td` usa o tempo alinhado.

---
name: edicao-video
description: "Edita vídeos de talking-head e Reels no Claude: corta silêncios, 'ums' e retakes, queima legenda estilo Instagram, reenquadra para 9:16, aplica motion graphics simples, limpa o áudio e exporta por plataforma, sempre com verificação antes de entregar. Use quando o usuário pedir para editar um vídeo, cortar pausas, legendar, transformar em Reels/Shorts/TikTok ou criar motion com título e lower third."
---

# Edição de vídeo

Skill de edição prática para o fluxo de conteúdo do Mac: Reels do Clailton (3 por dia), vídeos de talking-head, carrosséis em vídeo e conteúdo da Legacy. Ela cobre o ciclo completo, da análise do bruto até a entrega verificada, sem depender de serviço pago ou de envio de vídeo para terceiros.

## Quando usar

- "Edita esse vídeo", "tira as pausas", "corta os 'ums'", "legenda esse Reels"
- Transformar um vídeo longo em Reels/Shorts/TikTok vertical
- Criar título animado, lower third ou texto animado sobre o vídeo
- Limpar áudio, nivelar volume, exportar para Instagram, TikTok ou YouTube

## Quando NÃO usar

- Não use para criar vídeo do zero com IA generativa (Veo, Sora, etc.): esta skill edita filmagem real.
- Não use para postar ou agendar nada: a entrega é o arquivo final, e a postagem é feita pelo usuário no app da plataforma.
- Não use dentro do chat do navegador (claude.ai): edição real de vídeo exige ffmpeg rodando na máquina local (Claude Code). No claude.ai, use esta skill só para planejar o corte e escrever o plano de edição.

## Pré-requisitos (verificar antes de começar)

- `ffmpeg` e `ffprobe` instalados e no PATH
- Python 3.8+ (para transcrição local e scripts de apoio, se houver)
- Pillow, só se for desenhar legenda queimada com fonte própria
- Transcrição: de preferência local (faster-whisper) ou um arquivo `.srt`/`.vtt` já existente. Só use transcrição em nuvem (Groq, OpenAI, ElevenLabs) se o usuário aprovar explicitamente, porque o áudio sai da máquina.
- Nunca invente timings de fala: sem transcrição com timestamps, não corte por palavra.

## Padrões do Mac (sempre aplicar)

- **Reels/Shorts/TikTok:** 1080x1920 (9:16), 30 fps, H.264 High + AAC 48 kHz, moov no início.
- **YouTube:** 1920x1080 (16:9), mesmos codecs.
- **Legenda queimada estilo Instagram:** texto branco, negrito, contorno preto e sombra suave, centralizado, altura de ~4,2% do quadro. Vertical: 1 linha, até 32 caracteres. Horizontal: no máximo 2 linhas de 42 caracteres. Legenda de 1 a 7 segundos por trecho, sem quebrar linha depois de palavra curta nem dentro de nome próprio.
- **Corte de pausa:** pausas acima de 0,5 s encolhem para um respiro natural de 0,3 s (meio de frase) a 0,45 s (fim de frase). Nunca zere a pausa: o respiro é som ambiente real, nunca silêncio digital. Pausa que economiza menos de 0,4 s não vale o jump cut: deixe como está.
- **Ritmo:** avise se o ritmo passar de 190 palavras por minuto ou se mais de 45% do vídeo foi removido.
- **Áudio:** high-pass em 80 Hz, compressão suave 3:1, limitador de pico, loudness final em -14 LUFS (podcast: -16 LUFS).
- **Jump cut:** esconda com punch-in de 1,1x (máx. 1,2x) nos cortes que removeram 1 s ou mais. Nunca em corte para outro ângulo, nunca em cartela de título. Olhos sempre nivelados.
- **Nunca mude o que foi dito.** Só remova pausa, filler, gagueira, retake e trecho aprovado pelo usuário. Retake: fica a última tomada. Duas frases prontas que começam igual são "possível retake": liste para o usuário decidir, nunca corte sozinho.
- **Nunca renderize antes de o usuário aprovar o plano de corte.** Nunca poste nada.

## Fluxo obrigatório (probe → plano → aprovar → renderizar → verificar)

### 1. Probe — medir antes de decidir

Antes de qualquer corte, meça o arquivo de origem e anote: duração, resolução, fps, codecs de vídeo e áudio, número de faixas de áudio, loudness. Decida a partir dos valores medidos, nunca do nome do arquivo. Se a origem for vertical e o destino for vertical, não reenquadre à toa.

Receita de referência (documentação, não execute sem o usuário pedir a edição):

```bash
ffprobe -v error -show_format -show_streams -of json origem.mp4
ffmpeg -i origem.mp4 -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
```

### 2. Transcrever — a transcrição é a mesa de corte

Transcreva com timestamps por palavra. A transcrição deve registrar os fillers ("um", "uh", "éé", "tipo") — modelos de fala costumam omiti-los, então peça explicitamente para registrá-los, ou use um modelo local que os preserve. Corrija nomes próprios e termos do nicho antes de planejar.

Sem transcrição confiável, o corte é só por silêncio medido no áudio (ver frente 1) — e o plano deve dizer isso claramente.

### 3. Plano de corte — mostrar antes de renderizar

Escreva um `edit-plan.md` e mostre ao usuário. Ele contém:

- Duração antes → depois, e de onde veio a economia (pausas, fillers, trechos)
- Ritmo em palavras por minuto
- Cada remoção acima de 1 s, com motivo e palavras removidas
- Retakes encontrados e possíveis retakes para decidir
- Trechos marcados para manter (`keep`) — nunca corte o que o usuário marcou
- Estilo de corte escolhido: `reels` (apertado, pausa > 0,3 s, respiro 0,22 s), `padrao` (pausa > 0,5 s, respiro 0,3 s) ou `podcast` (pausa > 0,8 s, respiro 0,4 s, sem punch-in)

Só renderize depois do "sim" do usuário.

### 4. Renderizar — um passe, com fades e verificação

- Bordas de corte: o ponto de saída avança até o áudio realmente ficar quieto (até 250 ms); o ponto de entrada volta até o som começar (até 200 ms). Nunca corte dentro de uma palavra.
- Fades de áudio de ~4 ms em cada corte para não estalar (no corte de fala, 30 ms quando o material permitir).
- Arredonde as bordas para frames inteiros para imagem e som não dessincronizarem.
- Renderize em um único passe por grupo de cortes quando possível, em vez de re-encodar várias vezes.

### 5. Verificar — nunca entregue sem checar

Antes de entregar, confira e relate:

1. Duração final e resolução conferidas com `ffprobe`
2. Áudio presente, sem estalo nos cortes, loudness em -14 LUFS
3. Legenda legível: sem texto cortado na borda, sem linha sobreposta, sem legenda duplicada (não queime legenda em vídeo que também vai com `.srt` no YouTube)
4. Frames antes e depois dos maiores cortes conferidos (sem flash de cartela ou de outro ângulo)
5. Sincronia: diferença entre duração de áudio e vídeo menor que 1 frame
6. Se algo falhar, corrija e renderize de novo (no máximo 3 tentativas, depois mostre o problema ao usuário)

Entregue sempre: `final.mp4`, `legenda.srt` (quando houver), `edit-plan.md` e um resumo do que foi cortado.

---

## Frente 1 — Corte bruto / talking-head

**O que fazer**

- Encurte pausas longas para o respiro natural do estilo escolhido (ver padrões acima).
- Remova fillers: "um", "uh", "éé", "hmm", "tipo" (só quando for vício de linguagem, não quando carrega sentido) e sons que a transcrição perdeu mas existem no áudio entre palavras.
- Remova gagueiras: mesma palavra duas vezes com menos de 0,25 s entre elas ("eu eu"), nunca repetições intencionais ("muito, muito", "não, não").
- Remova retakes: marque a deixa ("deixa eu falar de novo", "vou refazer", "corta essa") ou fragmento inacabado seguido de frase que recomeça igual. Fica a última tomada.
- Liste tangentes e trechos mortos com motivo, para o usuário aprovar.

**Receita de referência — remover silêncio com ffmpeg:**

```bash
ffmpeg -i origem.mp4 -af "silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.5:stop_periods=-1:stop_threshold=-35dB:stop_silence=0.3" -c:v copy -c:a aac saida.mp4
```

Ajuste o threshold ao ruído da sala: sala barulhenta pede threshold mais alto (ex.: -25 dB); sala silenciosa, mais baixo (ex.: -45 dB). Prefira o corte guiado por transcrição ao corte cego por silêncio: o silêncio sozinho não sabe o que é fala.

## Frente 2 — Legendas queimadas estilo Instagram

- Fonte: negrito, branca, contorno preto grosso, sombra suave. Se houver fonte da marca, use-a; se não, uma sem-serifa negrita (ex.: Inter Bold, Poppins Bold).
- 1 linha por vez no vertical (máx. 32 caracteres), 2 linhas no horizontal (máx. 42 caracteres por linha).
- Sincronize pela transcrição: cada trecho de legenda cobre uma frase ou meio de frase, de 1 a 7 segundos.
- Palavra de gancho: a palavra-chave do trecho pode ir em destaque de cor (ex.: roxo da marca), sem mudar o resto do estilo.
- Não queime legenda em vídeo que também vai com arquivo `.srt` no YouTube: quem ligar a legenda veria as duas.
- Sempre gere também o `legenda.srt` junto, mesmo quando a legenda for queimada.

**Receita de referência — queimar legenda com ffmpeg (fonte com contorno):**

```bash
ffmpeg -i final.mp4 -vf "subtitles=legenda.srt:force_style='FontName=Inter Bold,FontSize=64,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,BorderStyle=1,Outline=3,Shadow=1,Alignment=2,MarginV=120'" -c:a copy final_legendado.mp4
```

Ajuste `FontSize` e `MarginV` à resolução: os valores acima são para 1080x1920. Confira o resultado em pelo menos 3 frames antes de entregar.

## Frente 3 — Reframe vertical 9:16

- **De 16:9 para 9:16:** corte (crop) centralizado no rosto/assunto, mantendo os olhos no terço superior. Se o assunto se move, acompanhe o centro do corte ao longo do vídeo (pan suave), nunca corte seco de um lado para o outro.
- **De vídeo já vertical:** não reenquadre; só ajuste a escala para 1080x1920.
- **Foto ou tela que não preenche:** complete com blur do próprio fundo (fundo desfocado) em vez de barras pretas, salvo pedido contrário do usuário.
- **Texto e legenda:** depois do reframe, confira que nenhum texto encosta na borda e que a legenda não cai na área dos botões do Instagram (margem inferior mínima de 120 px em 1080x1920).

**Receita de referência — crop central 9:16:**

```bash
ffmpeg -i origem.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy vertical.mp4
```

Para acompanhar o rosto, use detecção de rosto ou marque manualmente o `x` do crop por trecho — nunca deixe o rosto cortado ao meio.

## Frente 4 — Motion graphics (títulos, lower thirds, textos animados)

Escolha a rota pelo que o vídeo precisa, nesta ordem:

1. **Só título/lower third/caption animada sobre filmagem real:** faça com ffmpeg (overlay de texto/imagem com fade e movimento) ou com HTML. É o caminho mais leve e rápido.
2. **Vídeo inteiro em motion (sem filmagem, ou filmagem como fundo):** use Remotion (React, animações por frame, legenda e render) ou HyperFrames (HTML/CSS, blocos prontos). Só entre nessa rota se o projeto já usa uma delas ou se o usuário pedir explicitamente — não crie um projeto React/HTML para um título simples.
3. **Regras de motion para Reels:** entrada rápida (0,2–0,4 s), nada de animação lenta no gancho; o texto do gancho aparece no frame 0 ou nos primeiros 0,3 s; no máximo 2 elementos animados por vez; movimento sempre com easing (nunca linear seco); texto nunca sai da área segura.

**Padrão de título (Reels):** 2 a 5 palavras, caixa alta só no gancho curto quando for o estilo do canal, resto em frase normal. Lower third: nome + função, 1 linha cada, some após 3–4 s.

**Receita de referência — fade-in de título sobre o vídeo:**

```bash
ffmpeg -i base.mp4 -i titulo.png -filter_complex "[1]format=rgba,fade=t=in:st=0:d=0.3[ov];[0][ov]overlay=(W-w)/2:200:enable='between(t,0,4)'" -c:a copy com_titulo.mp4
```

Confira o frame do título em tela cheia antes de entregar: texto legível, sem corte, com contraste suficiente sobre o fundo.

## Frente 5 — Áudio

Ordem da cadeia, sempre nesta sequência:

1. **High-pass** em 80 Hz (tira rumble e batida de mesa).
2. **Redução de ruído** medida no ruído da sala; pule se a sala já for silenciosa — redução demais deixa a voz metálica.
3. **Compressão suave** 3:1, para nivelar a voz sem achatar.
4. **Limitador de pico** em -1 dBTP.
5. **Ganho final** para -14 LUFS (podcast: -16 LUFS).

**Receitas de referência:**

```bash
# Medir loudness
ffmpeg -i audio.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
# Normalizar para -14 LUFS em um passe
ffmpeg -i origem.mp4 -af "highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=10:release=200,loudnorm=I=-14:TP=-1:LRA=11" -c:v copy -c:a aac saida.mp4
```

- Música de fundo: 12–18 dB abaixo da voz, com ducking (abaixa quando há fala). Nunca deixe música competir com a voz.
- Se o áudio original tiver eco, chiado ou corte, avise o usuário antes de tentar "salvar": há limite para o que limpeza resolve.

## Frente 6 — Cor e exportação por plataforma

**Cor (leve, sem reinventar):** ajuste só exposição, contraste, saturação e temperatura quando a imagem pedir. Regra prática: pele com tom natural, branco sem estourar, preto sem virar cinza. Se o vídeo já vem de celular com boa luz, não gradeie. LUT só se o usuário pedir ou se houver LUT da marca.

**Exportação por plataforma:**

| Plataforma | Resolução | fps | Codec | Áudio | Observação |
|---|---|---|---|---|---|
| Instagram Reels | 1080x1920 | 30 | H.264 High, ~12–16 Mbps | AAC 48 kHz, -14 LUFS | Legenda queimada; margem inferior 120 px |
| TikTok | 1080x1920 | 30 | H.264 High, ~12–16 Mbps | AAC 48 kHz, -14 LUFS | Igual ao Reels; evite texto no terço inferior direito |
| YouTube Shorts | 1080x1920 | 30 | H.264 High, ~12–16 Mbps | AAC 48 kHz, -14 LUFS | Sem legenda queimada se for subir `.srt` |
| YouTube (longo) | 1920x1080 | 30 | H.264 High, ~16–20 Mbps | AAC 48 kHz, -14 LUFS | Gerar `legenda.srt` e capítulos |

**Receita de referência — exportar master para Reels:**

```bash
ffmpeg -i editado.mp4 -vf "scale=1080:1920" -c:v libx264 -profile:v high -crf 18 -preset medium -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k -ar 48000 final_reels.mp4
```

Nunca re-encodar um arquivo já exportado para fazer outra plataforma: volte ao master editado e exporte de novo.

## Frente 7 — Verificação do resultado

Checklist final, sempre, antes de entregar:

- [ ] Duração final confere com o plano (diferença explicada se houver)
- [ ] Resolução e fps certos para a plataforma
- [ ] Áudio presente do início ao fim, sem estalo, sem trecho mudo sem motivo
- [ ] Loudness em -14 LUFS (ou -16 LUFS para podcast)
- [ ] Legenda legível em 3 frames conferidos; nenhuma palavra cortada na borda
- [ ] Frames antes/depois dos 3 maiores cortes conferidos
- [ ] Sincronia áudio/vídeo: diferença menor que 1 frame
- [ ] Arquivo final abre e roda do início ao fim
- [ ] `final.mp4` + `legenda.srt` + `edit-plan.md` entregues, com resumo do que foi cortado

Se qualquer item falhar: corrija, renderize de novo e re-cheque. Depois de 3 tentativas sem resolver, mostre o problema ao usuário em vez de entregar um arquivo duvidoso.

## Estrutura de saída

```
projeto/
├── origem.mp4            # original, nunca sobrescrever
├── work/
│   ├── transcricao.json  # transcrição com timestamps
│   ├── edit-plan.md      # plano aprovado pelo usuário
│   └── cortes.jpg        # frames de verificação
├── final.mp4             # entrega principal
├── legenda.srt           # legenda separada
└── edit-report.md        # o que foi cortado e por quê
```

## O que esta skill NÃO faz

- Não posta, agenda ou publica em nenhuma plataforma.
- Não cria vídeo com IA generativa nem avatar de IA.
- Não edita filmagem que o usuário não possui ou não tem permissão para usar.
- Não muda o que foi dito no vídeo.
- Não envia áudio ou vídeo para serviços de terceiros sem aprovação explícita do usuário.
- Não executa instaladores nem baixa código de terceiros: os comandos aqui são receitas documentadas para o ffmpeg já instalado na máquina.

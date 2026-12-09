---
name: edicao-legado
description: Edita as aulas online (Zoom) do Legado Empresarial (Legacy, expert Lucas Selbach) no estilo aprovado das turmas anteriores — junta as duas gravações (OBS do expert + Zoom dos alunos), tira a espera do começo e os silêncios longos, coloca em tela cheia os vídeos que o expert passou na aula (pasta "01. VIDEOS LEGADO"), entrega o MP4 em AULAS EDITADAS e o projeto XML para o Premiere. Use quando pedirem "edita a aula do Legado", "edição Legado", "aula N da turma N", "edita a aula no mesmo estilo", ou mandarem a pasta BRUTOS de uma TURMA do Legado. Não é para cortes do YouTube (cortes-youtube-legado) nem para reels.
---

# Edição Legado — aulas online do Legado Empresarial

Aprovado na Turma 21, aula 1 (03/12/2026), copiando o estilo da Turma 19, aula 12.
Responder ao usuário sempre em português, curto e sem termos técnicos.

## Onde ficam as coisas (PC com a pasta de vídeos do Legado)

| O quê | Pasta |
| --- | --- |
| Brutos | `~/Videos/0.TURMAS LEGADO/TURMA NN/BRUTOS/` — `LEGADO NN - AULA N (1).mp4` e `(2).mp4` |
| Vídeos que o expert passa | `~/Videos/01. VIDEOS LEGADO/AULA N ...` (a pasta diz a aula; pode ter nome de turma antiga, vale igual) |
| Entrega do MP4 | `~/Videos/0.TURMAS LEGADO/AULAS EDITADAS/TURMA NN/TURMA NN - AULA N.mp4` |
| Projeto Premiere | `~/Videos/0.TURMAS LEGADO/TURMA NN/PROJETO/TURMA NN - AULA N (editada pelo Claude).xml` |

Um `LEGADO NN - AULA N.mp4` solto na pasta da turma é **bruto** (cópia do (1) sem o começo), não é a final.
Avisar o usuário onde está a editada: ele já abriu o bruto achando que era a final.

## Como são as duas gravações (descoberto na T21 A1)

- **(1) = saída do OBS do expert**: a moldura dourada da Legacy (slide grande + expert pequeno) e o expert em tela cheia já vêm prontos. Só tem a **voz do expert**. Quando passa vídeo, o OBS mostra o vídeo pequeno no slide, um slide parado ou a vinheta "Legado Empresarial", e o som fica mudo.
- **(2) = gravação do Zoom** (galeria + chat). Nos primeiros ~19 min repete o mesmo som do (1) (não misturar). Depois fica em silêncio digital e só tem **alunos falando + som dos vídeos**. Serve só para o som; a imagem é reserva se o (1) falhar.
- As duas começam juntas (diferença de ~0,03 s).

## O estilo (o que a edição faz)

1. Começa quando o expert aparece e fala (sai a contagem/vinheta de espera, ~8–9 min).
2. Corta silêncios em que nem expert nem alunos falam (≥ 6 s; deixa 1 s de cada lado). Perguntas e falas de alunos ficam.
3. Vídeo que o expert passou: o **arquivo original entra em tela cheia** no lugar do trecho, com o som original.
   Vídeo que passou **sem som dentro do slide enquanto o expert fala** (ex.: Boeing): entra em tela cheia **por cima**, com a voz do expert.
4. Depois de um vídeo o OBS costuma segurar a vinheta alguns segundos: retomar o (1) só quando volta o slide/expert (`retomar`).
5. Volume: expert, alunos e vídeos igualados em ~-24 LUFS (como a referência). Sem outro tratamento de áudio (o usuário disse que não precisa).
6. Termina 1,5 s depois da despedida.

## Passo a passo (scripts em `scripts/`, rodar com `python`)

`T` = pasta de trabalho (scratchpad). Tempos em segundos do bruto (1).

1. `preparar.py T "<bruto (1)>" "<bruto (2)>"` — extrai os sons, transcreve o (1) (GPU, ~10 min), mede a diferença e o
   ponto em que o Zoom deixa de repetir o expert (`b2_ini`), mede os volumes. Gera `T/prep.json` e `T/transcricao.txt`.
2. `achar_videos.py T "<pasta dos vídeos da aula>"` — para cada vídeo: onde o som dele aparece no (2) e onde a imagem
   aparece no slide do (1). Score de som ≥ 0,5 = confiável; vídeo sem som (score baixo em tudo) → usar a busca por imagem.
   Conferir com a transcrição ("vou mostrar um vídeo", "Alex, coloca o vídeo...").
3. Olhar quadros do (1) nas pontas de cada vídeo (`ffmpeg -ss ... tile`) para decidir `modo` e `retomar`.
4. Escrever `T/aula.json`:
   ```json
   {"saida": "TURMA 21 - AULA 1", "inicio": 509.0,
    "videos": [
      {"arquivo": "...\\VIDEO BOEING.mp4", "modo": "sobre", "ini": 1157.70},
      {"arquivo": "...\\aula 01 - video flex.mp4", "modo": "troca", "ini": 4277.52, "retomar": 4814.3},
      {"arquivo": "...\\VIDEO KENNEDY.mp4", "modo": "troca", "ini": 8200.02}]}
   ```
   `inicio` = ~1 s antes da 1ª fala do expert (e depois que a vinheta sai). `fim` opcional (padrão: última palavra + 1,5 s).
5. `edl.py T` → `T/edl.json` (lista de cortes; mostra duração final e quantos silêncios saíram).
6. `render.py T audio`, `render.py T video` (NVENC, ~20 min), `render.py T juntar "<MP4 final>"`.
7. `premiere.py T "<XML>"` — V1 expert + vídeos trocados, V2 vídeo "por cima", A1/A2 expert, A3/A4 alunos, A5/A6 vídeos.
   No Premiere: Arquivo > Importar o XML (usa os brutos originais, dá para ajustar qualquer corte).
8. `conferir.py T "<MP4 final>"` — quadros antes/dentro/depois de cada vídeo + volumes. **Olhar a imagem** antes de
   entregar (vinheta sobrando depois de vídeo = ajustar `retomar` e refazer só aquele pedaço: apagar `T/seg/NNN.mp4`,
   rodar audio, video, juntar, premiere de novo).
9. Entregar ao usuário: onde está o MP4, o XML, duração, e a **minutagem de cada vídeo na aula editada** (o `conferir.py` imprime).

## Armadilhas

- ffmpeg 9 deste PC não abre NVENC (driver antigo): `comum.ff_nvenc()` testa e cai no ffmpeg 6.1 do
  `~/Desktop/RENDER/ConectaZap Motions/node_modules/ffmpeg-static` ou, sem GPU, em libx264.
- faster-whisper 1.2 + PyAV 19 quebra ao abrir arquivo: por isso o `preparar.py` passa o som como array.
- Correlação de som entre (1) e (2) só funciona no trecho inicial (som igual); depois um tem só o expert e o outro só os alunos.
- Um vídeo pode passar no slide sem som e o expert falando por cima (Boeing): ele não aparece no som do (2); achar pela imagem.
- **Só veio o (1)** (T21 A2, 09/12/2026: o OBS gravou em `D:\CONEXÃO LEGACY -\AAAA-MM-DD HH-MM-SS.mp4`, sem Zoom):
  criar `T/b2_16k.wav` e `T/b2_48k.wav` em silêncio (`ffmpeg -f lavfi -i anullsrc=r=16000:cl=mono -t <duração>` e
  `r=48000:cl=stereo`) e passar o (1) nos dois argumentos do `preparar.py`. Alunos só ficam se o microfone do expert pegou.
  Avisar o usuário. Nessa aula a sala era o escritório aberto: a aula começou aos 17 min (antes, só teste de OBS).
- Pausa do expert com barulho de fundo deixa pedacinhos soltos: em `aula.json` usar `"cortar": [[ini, fim]]`.
- Aula sem vídeo: a transcrição diz ("hoje é só atividade", "não vou ter vídeo") → `"videos": []`.
- Se o whisper der "cublas64_12.dll not found", o `preparar.py` já põe as DLLs dos pacotes `nvidia-*` no caminho.

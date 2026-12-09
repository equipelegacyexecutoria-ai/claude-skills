---
name: conectazap-video
description: Produz e edita os vídeos do ConectaZap nesta máquina, sem serviço pago. Fotos e animações 3D no Blender por Python, cenas em HyperFrames com as telas reais do app, vozes da ElevenLabs, trilha e efeitos mixados com ffmpeg em −14 LUFS, e re-render só do trecho que mudou. Use sempre que o usuário pedir um vídeo, comercial, anúncio, reels ou animação do ConectaZap ou da Nina, ou quiser mexer num vídeo que já existe em Documents\conectazap-video. Isso inclui incluir uma integração ou ícone, mudar uma fala, voz, música, cena ou duração, re-renderizar, saber quanto falta do render, salvar o vídeo na área de trabalho, e também quando ele não disser "Blender" nem "HyperFrames".
---

# Vídeos do ConectaZap

Os vídeos são feitos aqui, por scripts Python que montam tudo de novo a cada rodada: as cenas, as fotos 3D, as
vozes e a mixagem. Esta skill guarda o jeito de trabalhar que deu certo em dois projetos, `conectazap-cheguei` e
`conectazap-faz-o-que-for-preciso`. Guarda também as regras que o usuário já deu, para ele não precisar repetir.

## Onde fica cada coisa

| O quê | Onde |
| --- | --- |
| Os projetos de vídeo | `~\Documents\conectazap-video\<projeto>\` |
| O código do app, onde se confere o que o produto tem | `~\Documents\conectazap-saas\` (`src/routes/_app/*`, `src/components/*`, `src/components/Logo.tsx`) |
| Blender 5.2.3 | `~\tools\blender-5.2.3-windows-x64\blender.exe` |
| HyperFrames | `npx -y hyperframes@0.10.10 <comando>` (versão fixa, a mesma em que os projetos foram feitos) |
| Chave da ElevenLabs | `conectazap-video\.env`, na linha `ELEVENLABS_API_KEY=` |
| Efeitos sonoros | `~\.claude\skills\media-use\audio\assets\sfx\` (Pixabay; créditos em `CREDITS.md`) |
| Músicas já licenciadas | `<projeto>\assets\music\`, com `LICENCA.txt` |
| Logos de serviços (SVG oficial) | `conectazap-cheguei\assets\logos\` |
| Estilos de referência (só estudo) | `ref-kitlangton\ESTILO.md`, `ref-dougbot-reverse\ESTILO.md` |

## Regras do usuário (valem para todo vídeo)

- **Nada pago.** O usuário não quer pagar plano nem computação. Então ficam de fora:
  - o Modal (o `modal_render.py` do Cheguei fica parado);
  - os recursos Pro do HyperFrames (`reverse`, `style-sampling`, `cloud render`);
  - qualquer comando `billing`.

  Quando um caminho pede plano, siga pelo local e diga quanto tempo ele custa. A ElevenLabs é a exceção, porque a
  conta e a chave já existem.
- **Só o que o produto tem.** O vídeo é anúncio: mostrar um recurso que não existe vira reclamação de cliente.
  - Antes de desenhar uma tela, confira no código do app os textos, placeholders e botões exatos.
  - Se o pedido mostra algo que ainda não existe, pergunte antes se mostra mesmo assim. No Cheguei foi o caso de
    "Pesquisa no Google" e "Marca na agenda", e o usuário escolheu mostrar.
- **Na tela:**
  - sem emoji e sem travessão;
  - sem a interface do WhatsApp: a conversa no celular é um chat genérico ou a tela do próprio ConectaZap;
  - Gmail e YouTube podem aparecer com a interface deles, porque o usuário pediu essa exceção;
  - a Nina só marca horário dentro da grade da agenda;
  - pessoas aparecem de costas, do alto ou em macro, nunca de rosto.
- **Tom.** Nos comerciais, o usuário quer humor sarcástico, para a pessoa assistir até o fim e compartilhar. Ajudam:
  - uma piada que volta;
  - um punch-in no momento cômico;
  - uma situação que todo mundo reconhece, como a mãe que manda áudio perguntando "Tá gravando?".
- **A chave da ElevenLabs** nunca aparece em saída, log, commit ou arquivo novo. O `eleven.py` lê o `.env` direto.
- **Não feche programas do usuário.** Se o render ficar lento por falta de memória, diga qual programa está pesando
  e deixe a decisão com ele.
- **Vídeos de terceiros** baixados para estudo nunca entram no vídeo e nunca são publicados.

## Os dois tipos de projeto

### Filme em HyperFrames com fotos do Blender

O modelo é `conectazap-faz-o-que-for-preciso`.

| Script | O que faz |
| --- | --- |
| `scripts/cenas.py` | Escreve todas as `compositions/*.html`, o `index.html` e o `assets/som/marcas.json` a partir de `DURACOES`. Os HTML nunca são editados à mão: a próxima execução apaga a mudança. |
| `scripts/kit.py` | As peças comuns: o celular, os ícones Lucide do app, o logo tirado do `Logo.tsx` e os componentes no tema claro, em Urbanist. |
| `scripts/horizontes.py` | As fotos do Blender (Cycles). Cada foto é uma função, registrada em `FOTOS`. |
| `scripts/telas_blender.py` | As telas dos celulares que aparecem dentro das fotos, desenhadas com PIL. |
| `scripts/eleven.py` e `scripts/tempos_voz.py` | As vozes e o tempo de cada palavra. |
| `scripts/som.py` | A trilha, as vozes e os efeitos, mixados em `assets/som/mix.wav`. O `index.html` toca esse arquivo. |

### Animação inteira no Blender

O modelo é `conectazap-cheguei`.

| Script | O que faz |
| --- | --- |
| `scripts/animacao.py` | Monta a cena e grava uma chave por quadro. Usa as peças `cena_base.py`, `personagem.py`, `cartoes.py` e `marca.py`. |
| `scripts/layout_textos.py` | Mede os textos para posicionar as palavras em 3D. Rode de novo quando entrar texto novo. |
| `scripts/som.py` | Junta a trilha e os efeitos ao vídeo mudo. |
| `ROTEIRO.md` | A tabela quadro a quadro: emoção, câmera, texto e som. |

O render sai em PNG, um por quadro (`q0000.png`). Depois vem o ffmpeg e, por fim, o `som.py`.

### Vídeo novo

Copie a pasta `scripts/` do modelo mais parecido e adapte. Os scripts acham os caminhos a partir da própria pasta.
Antes de escrever composições, leia a skill `/hyperframes`, que tem o contrato de render.

## Ciclo de trabalho

1. **Ler o estado.** Leia `SPEC.md` ou `ROTEIRO.md`, e o `REVIEW.md`. Eles dizem os tempos, as cenas e o que já foi
   aprovado, e evitam desfazer algo que o usuário já aceitou.
2. **Achar o script dono da mudança.** Cada coisa vem de um script só (veja as tabelas acima). Mude ali, com o
   mínimo possível. Antes de mexer num script de render grande, guarde uma cópia `.bak`, como
   `animacao-v1-4icones.py.bak`. A cópia serve para voltar e para comparar.
3. **Prévia barata primeiro.**
   - No Blender: `--previa`, `--lista` ou resolução baixa.
   - No HyperFrames: `snapshot --at`.

   Junte as imagens numa folha de contato com `python <skill>/scripts/folha.py <pasta>` e olhe antes do render
   final. Os erros de enquadramento, escala e cor já aparecem na prévia, e custam minutos em vez de horas.
4. **Render final em segundo plano**, com o Blender em prioridade BelowNormal, para o computador continuar usável.
   Meça os primeiros quadros e diga ao usuário quanto tempo falta.
5. **Conferir.**
   - `hyperframes check` sem erros;
   - snapshots nos momentos do QA do `SPEC.md`;
   - no re-render parcial, emenda invisível;
   - `python <skill>/scripts/conferir_video.py <arquivo.mp4>`: o volume tem que ficar perto de −14 LUFS e, quando o
     filme termina em silêncio, o último segundo tem que ficar baixo.

   `<skill>` é `~\.claude\skills\conectazap-video`.
6. **Atualizar a documentação** com o que mudou e a data: `SPEC.md` ou `ROTEIRO.md`, `REVIEW.md` e `LICENCA.txt`.
7. **Entregar**, como descrito em "Entrega", mais abaixo.

## Re-render parcial

Quando a mudança fica num trecho do filme, renderize só esse trecho. No Cheguei, passar de 4 para 7 ícones mexeu
nos quadros 430 a 603 de 750, e o re-render levou cerca de 25 minutos, em vez de horas.

1. **Ache o intervalo.** Ele vai do primeiro quadro que muda até o último antes de tudo voltar a ser igual.
   Planeje a mudança para não mexer no resto. No Cheguei, o centro da fileira (`XC`) ficou no mesmo lugar
   justamente para o final escuro não mudar.
2. **Renderize só o intervalo**, numa pasta nova e sem tocar na versão final:
   ```
   blender.exe -b --factory-startup -P scripts/animacao.py -- --saida render_v2 --res 1920x1080 --amostras 12 --fios 250000 --quadros 430-603
   ```
   Use os mesmos parâmetros do render final (resolução, amostras e fios), senão a emenda aparece.
3. **Junte e confira a emenda:**
   ```
   python <skill>/scripts/juntar_quadros.py --base render_final --novo render_v2 --saida render_final_v2
   ```
   O script faz três coisas:
   - aponta quadros faltando ou vazios;
   - compara as pontas do trecho novo com os mesmos quadros da versão anterior;
   - copia tudo para a pasta nova.

   Para a emenda não aparecer, cada ponta precisa dar diferença perto de 0 ou cair num corte de cena.
4. **Codifique e junte o som.** Se os eventos de som mudaram (um pop novo para cada ícone, por exemplo), atualize o
   `som.py` antes:
   ```
   ffmpeg -framerate 30 -i render_final_v2/q%04d.png -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p render_final_v2/mudo.mp4
   python scripts/som.py render_final_v2/mudo.mp4 render_final_v2/<nome>.mp4
   ```
5. **Guarde a versão anterior** (`render_final/`) até o usuário aprovar a nova.

O HyperFrames não tem render parcial: o filme sai sempre inteiro. O check e os snapshots, porém, são por momento.

## Logos de serviços

Use o logo oficial, nunca desenhado à mão. As fontes são o Wikimedia Commons e o Simple Icons.

Antes de usar, abra o SVG:
- tire os paths com `fill="none"`, porque o importador do Blender os vira em preenchimento preto;
- ponha a cor da marca quando o arquivo vier sem cor (a Meta é `#0866FF`).

Guarde o arquivo em `assets/logos/`, com o nome do serviço.

## Entrega

- **HyperFrames.**
  1. Abra o preview: `npx -y hyperframes@0.10.10 preview --background --no-open .`.
  2. Dê o link ao usuário: `http://localhost:3002/#project/<pasta>`.
  3. Espere a aprovação antes do render final: `npx -y hyperframes@0.10.10 render`, sempre local.
- **Arquivo pronto.** Quando o usuário pedir, copie para `~\Desktop\conectazap-<nome>.mp4`
  e abra no player com `Invoke-Item`. Substitua o arquivo da área de trabalho só quando for a mesma peça atualizada.
- **Resumo em poucas linhas:**
  - a duração;
  - o tamanho do arquivo;
  - o volume em LUFS;
  - o que mudou;
  - onde ficou a versão anterior.

## Quando ler as referências

- `references/blender.md`: as fotos e a animação no Blender. Tem:
  - os ajudantes de modelagem já prontos: cabeça, cabelo, mão, tronco e celular com tela;
  - a câmera e a luz;
  - a prévia e o final;
  - a prioridade, a memória e os tempos medidos por quadro.
- `references/hyperframes.md`: o padrão do `cenas.py` e do `kit.py`, os erros do `check` que já apareceram, os
  snapshots, o preview e o render.
- `references/som.md`: o som. Tem:
  - as vozes da ElevenLabs;
  - o filtro de voz de telefone;
  - o tempo de cada palavra;
  - as trilhas e as licenças;
  - os efeitos e a mixagem em −14 LUFS.

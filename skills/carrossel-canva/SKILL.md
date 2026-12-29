---
name: carrossel-canva
description: Monta no Canva, já diagramado e com as imagens colocadas, um carrossel de Instagram nos três modelos do usuário — LEGACY (1080×1440, escuro, foto por card, capa com manchete Bebas em 3 linhas de mesma largura e 3ª linha azul, CTA em fundo claro), LEGACY + CLAILTON (o mesmo visual com assinatura @legacyexecutoria & @clailtonluiz) e TWITTER do Clailton (1080×1350, post estilo X em fundo branco com avatar, @clailtonluiz e contador NN/NN) — a partir da copy card a card. No LEGACY, busca e coloca sozinha a imagem de cada card (foto real de notícia/marca, banco Freepik ou IA, conforme o card), ajusta fonte, posição e degradê ao tamanho de cada texto e quebra as linhas sem deixar palavra de ligação no fim. Use sempre que o usuário mandar a copy de um carrossel e pedir para "montar/diagramar no Canva", "fazer o carrossel no Canva", "passa pro Canva", "carrossel LEGACY", "carrossel do Clailton", ou colar slides (SLIDE 1, Card 1…) pedindo o projeto no Canva. Não use para escrever a copy (legacy-carrossel-copy) nem para HTML/Figma (carrossel-legacy-html).
---

# Carrossel no Canva — padrão LEGACY e CLAILTON

Entrega: **um design novo no Canva**, com todos os cards na ordem, textos nas fontes/cores/posições
dos carrosséis reais do usuário e, no LEGACY, **a imagem certa em cada card** (capa, círculo e
corpos), com o degradê posicionado para o texto ficar legível. O ganho está na
diagramação e na escolha das imagens: não improvisar layout nem pegar a primeira foto que aparecer.

**Meta: no máximo 10 minutos por carrossel, imagens incluídas.** Tudo o que precisa ser decidido já
está nas referências e nos scripts: não medir fonte na hora, não abrir carrosséis de referência, não
abrir o editor do Canva. As buscas e gerações de imagem rodam **em paralelo** com a montagem.

Requisitos: conector do **Canva** (conta com os templates-mestre) e, para banco e IA, o conector do
**Magnific** (é o do Freepik: banco de imagens, IA, ampliação); busca na web ligada. Funciona no Claude Code e no Claude do navegador
(claude.ai, com execução de código ligada; com acesso à rede liberado, a coleta de fotos é mais
rápida). Sem as ferramentas do Canva (`merge-designs`, `read-design`, `edit-design`) na conversa,
pedir ao usuário para ligar o conector antes de começar. Sem o Magnific, seguir só com fotos reais
(`imagens.md` §10).

Referências (ler só quando precisar):
- `references/template.md` — IDs, mapa de páginas/elementos (foto, degradê, círculo) e **o que a API
  do Canva faz e não faz**. Ler antes da 1ª execução da sessão.
- `references/copy.md` — classificar os cards, o que vai em cada marcador, regra da capa, textos de
  tamanhos diferentes, quebra de linha sem conector no fim, rodapé (só o @).
- `references/imagens.md` — de onde vem cada imagem, briefing, busca, escolha, crédito, custos.
- `scripts/medir.py` (ou `node scripts/medir.mjs`) + `references/metricas.json` — larguras reais das
  fontes e curva do degradê do Canva; devolve, para o texto que veio, fonte, posições e as
  `operacoes` de cada página. Bate com a quebra real do Canva.
- `scripts/imagens.py` — coleta de fotos de matérias, Wikimedia, folha de contato, escala, recorte.
- `references/recriar-templates.md` — só se um template sumir ou for outra conta do Canva.

## Regras fixas

1. **Modelo** (definido pelo usuário em 30/09/2026 — são 3, cada um com o seu template):

   | Pedido | Modelo | Template | Páginas-modelo |
   | --- | --- | --- | --- |
   | "carrossel legacy", perfil @legacyexecutoria | **LEGACY** | `DAHWWhuFIEI` (https://canva.link/6uw20gnd9l3y8e9) | 1 capa · 2 corpo com título · 3 CTA |
   | "legacy + clailton", "modelo da Legacy com o Clailton", assinatura dupla | **LEGACY + CLAILTON** | `DAHWsMeChdQ` (https://canva.link/sloukpu2dld0xek) | 1 capa · 2 corpo (branco + cinza) · 3 CTA |
   | "twitter", "post do X", "carrossel do Clailton" só texto | **TWITTER (CLAILTON)** | `DAHWW8zqYcQ` (https://canva.link/kyj3oijlhpuk2jk) | 1 capa · 2 corpo curto · 3 corpo longo/CTA |

   Card do Notion com PERFIL CLAILTON e imagem pedida em cada página → LEGACY + CLAILTON. Se o
   pedido não disser qual e não der para deduzir, **perguntar** (uma pergunta curta) e não montar
   antes da resposta.
2. **Copy intocada**: não reescrever, resumir nem "melhorar" a copy. Só distribuir nos marcadores,
   quebrar linhas e marcar destaques (negrito/azul/cinza/dourado) conforme `copy.md`.
3. **Nunca** usar `create-design`, `generate-design` ou `add_text`: não respeitam fontes e layout.
   Tudo parte dos templates-mestre via `merge-designs`.
4. **Não mexer nos templates-mestre** (LEGACY `DAHWWhuFIEI`, LEGACY + CLAILTON `DAHWsMeChdQ`,
   TWITTER `DAHWW8zqYcQ`) — só usá-los como fonte das páginas. O usuário edita os modelos por conta
   própria: sempre montar a partir do que o `read-design` mostra, não do que está anotado aqui.
5. Salvar (`commit`) só depois de mostrar a prévia e o usuário aprovar (exigência do Canva).
6. **Capa LEGACY em 3 linhas de mesma largura**: manchete em duas linhas brancas (a quebra sai do
   `medir.py manchete`, que deixa as duas grandes) e a pergunta/frase de impacto em dourado, cada
   frase numa linha só, cada linha com o tamanho que a faz ocupar a largura toda (`copy.md`). Só o
   tamanho da fonte muda de uma linha para outra; o texto não. No template, cada linha tem a sua
   caixa (`{{H1}}`, `{{H2}}`, `{{H3}}`), então a capa sai pronta pelo conector. Capa com linhas de
   larguras diferentes não se entrega (reprovada em 28/09/2026). A cor padrão não muda por nota de
   cor na copy. **Desde 30/09/2026 a 3ª linha (H3) é azul `#013e6a`** nos dois modelos LEGACY (a cor
   já vem no template; "dourada" nas referências antigas = essa linha).
7. **Capa sem círculo desde 30/09/2026**: os modelos atuais não têm CIRCULO — não gerar imagem de
   círculo e pular as `operacoes` de CIRCULO do `medir.py`. Logo: só o LEGACY tem (um `rect` com a
   imagem do logo, acima da manchete) → aplicar o `position_element` do LOGO nele; o LEGACY +
   CLAILTON não tem logo. As caixas H1–H3 vêm **agrupadas**: posicionar cada uma; se o
   `position_element` falhar no filho, mover o grupo.
8. **Texto sempre legível, qualquer que seja o tamanho**: fonte, posição do texto, do degradê e da
   foto saem do `medir.py` para o texto real de cada card. Texto que sobe leva o degradê junto.
   **Degradê sem faixa dura** (reprovado pelo Igor em 17/12/2026, 9 carrosséis tiveram de ser
   corrigidos): o fim do degradê (top+height) tem que ficar 10 a 20 px **abaixo** do fim da foto
   (top+height). Degradê terminando bem depois da foto (ex.: foto em 925, degradê em 1025) ou
   foto passando do fim do degradê deixa uma linha horizontal onde a foto acaba. Conserto: mover
   só o degradê (`move`, mesmo left). Isso vale para o degradê `MAFvW5ALujQ` (girado 180°). O
   `MAFuE1lvpvY` (sem rotação) já fica preto a ~75% da altura: aí o ponto preto dele é que tem que
   cair 10 a 20 px antes do fim da foto (foto em 925 → topo ~265 com altura 813). Antes de entregar, conferir no `document` de cada página
   fim da foto x fim do degradê e, depois do commit, no PNG exportado: nas bordas sem texto o
   brilho tem que descer até 0 sem salto maior que ~2,5 (escala 0–255) entre duas linhas.
9. **Imagem pela natureza do card** (`imagens.md`): notícia/entidade real → foto real;
   situação humana comum → banco Freepik (sem IA); ideia abstrata → IA. Pessoa real só com
   identidade confirmada. Escolher olhando (folha ou miniaturas), nunca pelo 1º resultado.
10. **Capa chamativa, forte e bonita** (reprovada em 28/09/2026 a capa com fachada genérica no fundo
   e placa cortada no círculo): fundo = a cena que prova a manchete (sem círculo desde 30/09/2026,
   a foto de fundo carrega a capa sozinha). Direção de arte e prompts em `imagens.md` §1b. A foto da
   capa ganha 2 variações para escolher olhando.
11. **Rodapé só com o `@`** (regra do usuário, 30/09/2026): **nunca** escrever "Foto: …" nem
   qualquer crédito de imagem embaixo do `@legacyexecutoria`, em nenhum card. O handle fica como
   vem do template. Os créditos das fotos reais vão só na resposta da entrega, numa linha pronta
   para a legenda do post. (A linha `Fonte: X` da copy, na pág. 3, continua: é fonte do dado.)
12. **Nenhuma linha termina em palavra de ligação** (regra do usuário, 30/09/2026): "e", "a", "o",
   "de", "do", "da", "em", "no", "na", "um", "que", "para", "com", "ou", "ele", "ela" e parecidas
   descem para a linha de baixo, junto da palavra seguinte. Vale para corpo, título e CTA. O
   `medir.py` já devolve o texto pronto em `corpo.pars` (detalhe em `copy.md` §2b): usar esse texto
   no `find_and_replace_text` e conferir cada fim de linha na miniatura antes de mostrar.
13. **CTAs fixos sempre no card do Notion** (regra do Igor, 17/12/2026): todo carrossel do perfil
   LEGACY (inclui tela dividida, e qualquer copy que diga "CTAs fixos") vai para o card com as
   páginas do Canva **mais as 2 imagens fixas de CTA no fim**, nesta ordem: (1) "Se você faz parte
   do 1% que chegou até aqui…" e (2) "Clique no link da bio e agende uma sessão estratégica
   gratuita" (Clailton e Allan apontando). As duas ficam em `assets/cta-fixos/`
   (`cta-1-presente-1porcento.jpg`, `cta-2-sessao-estrategica.jpg`, 1080×1440). Não entram no
   design do Canva: só como imagens no card. Passo a passo no passo 7 abaixo.
   **Usar sempre os arquivos que estão hoje nessa pasta**, nunca uma cópia antiga baixada de card.
   Versão atual do `cta-2` (17/12/2026, pedido do Igor): print do perfil com **296 mil seguidores**
   (antes 103 mil). Quando o número mudar de novo, editar só os dígitos montando o número novo com os
   dígitos que já existem no próprio print (ex.: o "1.626" de posts; o 9 é o 6 girado 180°), nunca
   digitar com fonte do Windows (o Igor reprovou: "parece fake"). Depois trocar o arquivo aqui e, se
   pedirem, o `N+2.jpg` dos cards do Notion que já têm o CTA anexado.

14. **Poucas fotos de pessoas genéricas** (Igor, 28/12/2026, carrossel do Simples reprovado: "várias imagens genéricas de
   pessoas aleatórias... uma ou outra não tem problema"): no máximo uma ou duas por carrossel. O resto mostra o assunto:
   órgão, documento, dinheiro, calculadora, loja (Agência Brasil tem foto real, com crédito só na entrega).
   **Logo da Legacy sempre sem fundo** (mesma data; saiu com quadrado azul e foi reprovada). Na capa com número
   gigante, a vírgula não encosta na linha de baixo (parece acento).

## Central de Carrosséis (PC de render, regra do usuário, 13/10/2026)

Os carrosséis são feitos na conversa **"Central de Carrosséis"** do PC de render (ELM-157, modo
Automático, Controle Remoto ligado), separada da "Central de Render" dos vídeos.
- **Celular ou navegador:** o usuário abre a conversa "Central de Carrosséis" e cola a copy; ela monta.
- **Claude de outro PC** recebeu um pedido de carrossel e o usuário quer que seja feito lá ("manda pra
  central de carrosséis", "faz no PC de render"): `ListAgents`, ache a sessão "Central de Carrosséis" e
  mande com `SendMessage` o pedido **completo** (modelo, copy card a card, links e imagens indicadas),
  sem instruções técnicas. Responda ao usuário que foi entregue e que o link do Canva aparece na própria
  Central de Carrosséis. Se ela não aparecer na lista: PC de render desligado, app fechado ou Controle
  Remoto caído; peça para alguém reabrir a conversa lá.
- Pedido sem dizer onde: perguntar "aqui ou na Central de Carrosséis?".
- A Central, ao receber pedido de outro Claude, faz na hora e termina com o link do Canva na conversa
  (o usuário acompanha pelo celular); não precisa responder ao Claude que mandou.

## Fluxo rápido

**1. Planejar e calcular (sem Canva).** Classificar cada card e montar a lista de páginas-modelo:
- LEGACY (3 páginas desde 30/09/2026): capa=1, corpo com título=2, CTA=3 → ex. `[1,2,2,2,2,2,3]`.
  Todo card de corpo usa a página com título (`medir.py pag3`); card sem título na copy: apagar a
  caixa do título (`delete_element`) e usar só o corpo. Reflexão em fundo preto = pág. 2 sem foto.
- LEGACY + CLAILTON (3 páginas): capa=1, corpo branco+cinza=2 (`medir.py pag2`), CTA=3 → ex.
  `[1,2,2,2,2,2,2,2,2,2,2,3]`.
- TWITTER (CLAILTON): capa=1, corpo curto=2, corpo longo e CTA=3 → ex. `[1,2,2,2,2,2,2,2,2,3,3]`.
- Não há página do bônus 1%: se a copy pedir, avisar o usuário.

Rodar o script **numa única execução** para todos os cards (claude.ai: `python3`; sem Python:
`node scripts/medir.mjs`):
- `medir.py manchete "Manchete inteira" "Pergunta" --circulo esquerda|direita` → quebra a manchete
  em H1 + H2 e devolve as `operacoes` prontas: `format_text` e `position_element` de H1, H2 e H3
  (tamanho inteiro que enche a largura), CIRCULO (462 px, lado pedido), `position_element` do
  LOGO (o grupo logo + confete que já vem na capa do template) + degradê/foto. O lado do círculo sai da
  composição da foto de fundo (`imagens.md` §1b); na dúvida, `direita`. Se a copy já trouxer as
  duas linhas separadas de propósito, `medir.py capa "Linha 1" "Linha 2" "Pergunta"` (mesma saída).
- `medir.py pag3 "Título" "Parágrafo 1" "Parágrafo 2" …` → título quebrado, fonte do corpo, largura,
  posições e `operacoes` (TITULO, CORPO, DEGRADE, FOTO), `sujeito_entre_pct`, `foto_util`, `aviso`.
  Em `corpo.pars` vêm os parágrafos **já com o espaço inseparável** que tira o conector do fim da
  linha (regra 12) e em `corpo.linhas_texto` as linhas como vão ficar: é o `pars` (unido com
  `\n\n`) que entra no card, não o texto cru. Vale igual para `pag2` e `corpo`.
  Card com fonte na copy ("Rodapé: fonte X"): passar `"Fonte: X, 2026."` como último parágrafo
  (a linha `{{FONTE}}` fica dentro da caixa do corpo e ocupa o espaço de ~1 parágrafo).
- `medir.py pag2 "Parágrafo 1" …` → o mesmo para o corpo simples (fonte 53/44/40).
- CTA: `medir.py corpo … --tam 37.33 --larg 967`.

No LEGACY, escrever junto o **briefing de imagem** de cada vaga com `foto_util: true` (tipo pelo
roteador, mensagem, sujeito, onde o sujeito fica = `sujeito_entre_pct`, 2–4 buscas ou o prompt).

**2. Montar + disparar as imagens — uma única mensagem com as chamadas em paralelo:**
`merge-designs` (`create_new_design`, `title: "<headline curta> | LEGACY"`, `insert_pages` com a
lista) + buscas na web das vagas de notícia + `stock_search` das vagas de banco + `images_generate`
das vagas de IA + a **foto da capa** (`count: 2`, `imagens.md` §1b). Se o template der "not found"/sem acesso: `search-designs` com `"TEMPLATE
CARROSSEL"` (os três têm 3 páginas; LEGACY e LEGACY + CLAILTON 1080×1440, TWITTER 1080×1350), seguir com esse ID e
avisar para atualizar a skill. Não achou → `recriar-templates.md`.

**3. Ler os IDs + coletar — em paralelo:** `read-design` (`open_transaction: true`,
`fields: ["design_content"]`, sem thumbnails) → `locator_id` dos marcadores (na capa, as 3 caixas
`{{H1}}`, `{{H2}}`, `{{H3}}`), do handle, da FOTO, do CIRCULO e do DEGRADE de cada página (como
achar: `template.md`). Junto: fotos das matérias
(`imagens.py coletar` ou web_fetch), `imagens.py wikimedia` se houver pessoa/marca, `creations_wait`.

**4. Escolher e subir as imagens.** Folha de contato (`imagens.py folha`) ou, sem Python/rede,
`upload-asset-from-url` das 2–3 melhores + `get-assets`. Rubrica e eliminatórios em `imagens.md` §5;
escolhida + reserva por vaga. Preparar só o necessário (ampliar 2x, recortar o círculo,
`stock_download`) e subir todas as escolhidas com `upload-asset-from-url` em paralelo.

**5. Preencher** — **uma** chamada `edit-design` (`keep_open`) **por página**, com tudo junto:
`find_and_replace_text` de cada marcador (o marcador inteiro, dentro de um único trecho),
`update_fill` da FOTO/CIRCULO, as `operacoes` do `medir.py`, contador
`{{N}}/{{T}}` no CLAILTON. O handle não se toca (regra 11). A resposta traz a miniatura: conferir
ali mesmo (nenhum `{{`, texto dentro da área, cores certas, capa sem linha quebrada, **nenhuma linha
terminando em conector** (regra 12), **sujeito da foto visível e texto legível**)
e corrigir na hora; imagem ruim no card → a reserva (no máximo 1 troca por card).

Capa LEGACY (detalhe em `copy.md`): `find_and_replace_text` de `{{H1}}`, `{{H2}}` e `{{H3}}`, cada um
na sua caixa, `update_fill` da FOTO e do CIRCULO + as `operacoes` do `medir.py manchete` (H1–H3,
CIRCULO e o `position_element` do grupo do LOGO), tudo numa chamada só. Sai pronta, sem ajuste
no editor. Conferir no `document` que cada caixa de H ficou com **1 linha** (altura ≈ 1,2 × fonte;
bem maior = quebrou → baixar 1 px naquela caixa) e, na miniatura, que o logo não caiu sobre algo
importante da foto e que a placa do círculo está inteira.

Armadilhas (detalhes em `template.md`):
- CTA LEGACY: `{{P1}}` **sem `\n`** (1º parágrafo); o resto do bloco preto vai em `{{P1B}}`.
- Marcador vazio → `""`, apagando junto a quebra do mesmo trecho (`"\n\n{{P1B}}"`,
  `"{{BRANCO}}\n\n"`) para não sobrar linha em branco.
- Nunca buscar texto que atravesse duas cores/pesos (o estilo do 1º trecho contamina o resto).
- Pág. 3 (corpo com título): trocar só `"{{CORPO}}"`; sem fonte, apagar `"\n\n{{FONTE}}"` → `""`.
  Nunca trocar `"{{CORPO}}\n\n"`: o último parágrafo cai na linha da fonte e sai miúdo. Na
  prática (30/09/2026), apagar `"\n\n{{FONTE}}"` também deixou o corpo em 26,67 px: em todo card
  **sem fonte**, mandar junto `format_text` `font_size` 40 no elemento do corpo.
- Conector no fim da linha que o script não pegou (título em Bebas, texto que quebrou diferente
  no Canva): trocar o espaço **depois** do conector por espaço inseparável (`"e melhorou"`) e
  conferir de novo; em título, mudar o `\n` de lugar.
- Palavra sozinha na última linha ou "R$" separado do número: espaço inseparável (` `) no
  lugar do espaço (`"R$ 400"`, `"os juros."`). Não muda o texto, só a quebra.
- `format_text` só aceita tamanho inteiro. `merge-designs` aceita uma operação por chamada.

**6. Entregar** — mostrar as miniaturas das respostas do passo 5 (se a interface não exibir
imagens, mandar os links, um por card) e perguntar se pode salvar. Com o ok:
`edit-design finalize: commit`. Responder curto com:
- link de edição do design (`edit_url`);
- de onde veio cada imagem (real/banco/IA) e a linha de créditos pronta para a legenda do post
  (o crédito vai só ali, nunca no card);
- "trocar foto": só as vagas sem imagem boa (CLAILTON: nenhuma), com a melhor opção achada;
- ajustes feitos para caber (ex.: "card 5 com o corpo em 36 px") e os `aviso` do script.

**7. Card do Notion (quando o carrossel tem card)** — sem o usuário pedir:
1. `export-design` em PNG (todas as páginas) e cada link em `notion-create-attachment`
   (`source_url`, `filename` 1.png, 2.png…). Vários carrosséis seguidos (17/12/2026): o `create-attachment`
   bate no limite de uso do Notion depois de ~3 chamadas; aí baixar os PNGs e subir como os CTAs
   (`create-file-upload` + `curl`), que não tem esse limite.
2. CTAs fixos (regra 13): `notion-create-file-upload` com `filename` N+1.jpg e N+2.jpg e o POST
   pelo `curl` **de dentro da pasta** (o caminho do usuário tem espaço e o `-F file=@` com caminho
   completo falha com "Failed to open/read"):
   `cd "$HOME/.claude/skills/carrossel-canva/assets/cta-fixos" && curl -sS -X POST "<upload_url>" -H "authorization: <token>" -F "file=@cta-1-presente-1porcento.jpg;filename=9.jpg;type=image/jpeg"`.
   Conferir `"status":"uploaded"` antes de usar o id.
3. `notion-update-page` › `MATERIAL FINALIZADO` = link de edição do Canva + as páginas na ordem +
   os 2 CTAs no fim (se o campo já tiver arquivos, repetir as referências `notion-file-block://`
   que o `fetch` mostra, senão eles somem). ANDAMENTO: `Aprovação`, ou o que o usuário mandar.
4. Reler o card (`query-data-sources` rows) e conferir que a contagem de arquivos = páginas + 2.

Ajustes depois do commit ("troca a foto do card 4", "usa foto real no card 3"):
`read-design open_transaction` + `edit-design` nas páginas citadas, prévia, commit.

## Economia

- Não ler os carrosséis de referência nem os templates a cada execução — tudo que importa está em
  `references/` e nos scripts. Só reler um template se um `find_and_replace_text` falhar.
- Uma leitura de estrutura (passo 3); as miniaturas vêm das próprias edições.
- Chamadas independentes sempre na mesma mensagem (montagem, buscas, gerações, uploads).
- Sem subagentes e sem editor do Canva. IA: `count: 1` por vaga (2 só no card mais importante).

## Manutenção dos templates

Se o usuário mudar o padrão (nova cor, novo tipo de card): copiar a página de um carrossel novo para
o template com `merge-designs modify_existing_design` + `insert_pages`, trocar os textos por
marcadores **trecho a trecho, sem inserir `\n`** (quebra inserida cria parágrafo que herda o estilo
do anterior) e atualizar `references/template.md`. Nunca redigitar a página do zero.
Se mudar a foto, o degradê ou as molduras, atualizar as medidas de `PAG` no `medir.py`/`medir.mjs`
(lidas pelo `read-design` com transação). Passo a passo completo em `references/recriar-templates.md`.

Carrossel antigo com a manchete da capa numa caixa só (feito antes de 28/09/2026 à noite) e o
usuário pede para acertar a capa: roteiro em `template.md` ("Consertar capa de caixa única").

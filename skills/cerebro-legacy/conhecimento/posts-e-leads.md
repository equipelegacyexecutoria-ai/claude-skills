# Posts e Leads no painel do Cérebro (trazidos do Legacy Insights Hub)

Atualizado em 17/11/2026 (novembro × outubro, dias 1–16); em 30/10/2026 (melhores semanas de MQL × alcance, com 19/10 a 29/10); em 28/10/2026 (capas e headlines set–out); antes em 21/10/2026 (mídia paga × visitas × MQL; melhores semanas de MQL × alcance; raio-x de seguidores, alcance e cliques; carrosséis jun–out por esqueleto, formato e capa). Pedido do Igor (13/10): abandonar o Legacy Insights Hub e deixar o Cérebro como o único
painel de gestão do time. As telas de **Posts** e de **Leads** do Hub viraram janelas do site do Cérebro
(https://cerebro-legacy-organico.vercel.app), publicadas em 14/10/2026. O Hub não é mais fonte: só foi lido e copiado.

Leia este arquivo quando perguntarem sobre desempenho dos posts, métricas do Instagram, leads, MQL por canal, metas
do mês, vendas orgânicas, cliques no link da bio, ou quando for analisar o que mudou nos números.

## Onde fica cada coisa no site

| Janela | Endereço | O que mostra |
|---|---|---|
| Posts | `#posts` | todos os posts dos 3 perfis no período (7, 14, 30, 90 dias, mês ou personalizado), 8 números do topo com comparação ao período anterior, filtros por perfil e tipo, tabela com views, curtidas, comentários, compartilhamentos, salvos, total, engajamento, visitas, % visita e cliques no link, detalhe de cada post (comparado com a média dos posts parecidos do mesmo perfil e tipo, últimos 90 dias), "Visitas ao Perfil por Dia" e "Padrões Identificados" (melhor formato, dia e horário) |
| Leads › Visão geral | `#leads/geral` | leads do mês por origem (Legacy ou Comunidade): total, MQL (≥ R$ 70 mil), sem faturamento, canal com mais leads; metas do mês com o ritmo ("Esperado… adiantado/atrasado em N"); vendas por leads orgânicos; MQL e cliques no link por dia; leads por canal (MQL × não MQL); MQL por faixa de faturamento, nicho, colaboradores e gargalo; lista de todos os leads |
| Leads › Pipedrive | `#leads/pipedrive` | o funil do Pipedrive do relatório das 8h20 (a tela de Leads de antes) |

Ao passar o mouse nas barras aparece o balão com o detalhe (ex.: num dia de MQL, os canais de onde vieram).

## De onde vêm os dados e quando atualizam

- **Posts:** API do Instagram (Meta), perfis @legacyexecutoria (chave `legacy`), @clailtonluiz (`clailton`) e
  @allan_msilva (`allan`). Uma fotografia por post por dia, por volta das 23h (um perfil por vez), dos posts dos
  últimos 90 dias; também os seguidores do dia. Botão "Atualizar" na janela busca na hora.
  Banco do Cérebro: `cerebro_ig_posts`, `cerebro_ig_fotos`, `cerebro_ig_seguidores`; views `cerebro_ig_cliques_dia`
  e `cerebro_ig_visitas_dia` (o do dia = fotografia de hoje − a de ontem).
  - **A curva de cada post** (desde 14/10/2026): view `cerebro_ig_curvas_dia` = quanto cada post ganhou de alcance,
    views e cliques em cada dia. A Meta não dá essa curva pronta (só o total da vida do post): ela sai das fotografias.
    Dia sem fotografia (ex.: Legacy em 18/10/2026, a Meta demorou) = o ganho aparece somado no dia seguinte.
    Desde 19/10 a coleta tenta de novo quando a Meta demora, há repescagem à 01h e às 02h e o sino avisa o Igor.
  - **Os números do perfil por dia** (desde 19/10/2026, tabela `cerebro_ig_conta_dia`, direto da Meta, inclusive dias
    passados até 90 dias): alcance do perfil (seguidores × não seguidores; reels, feed, stories, anúncio), views,
    visitas ao perfil, cliques no site da bio, quem seguiu e quem deixou de seguir, interações. Coleta às ~03h–04h.
  - **A hora de cada lead** (desde 19/10/2026, `leads_legacy.lead_em`): para ver se os leads de um dia vieram em rajada
    logo depois de um post/story. Leads antigos ficam só com a data.
  - Visitas ao perfil e novos seguidores: a Meta não informa para Reels.
  - Engajamento = interações ÷ seguidores do próprio perfil do post.
- **Leads:** 5 planilhas Google lidas por CSV público, ~7h, ~12h e ~18h e pelo botão "Sincronizar":
  formulário Legacy (abas "Leads Completos" e "Leads completos V2"), o Quiz (só os MQL, desde 07/10/2026) e os 2
  formulários da Comunidade (só `utm_source = organico`, sem testes). Banco: `leads_legacy`, `leads_comunidade`,
  `leads_metas`, `leads_vendas`, `leads_sync_log`.
  - **O Cérebro não guarda nome, telefone nem e-mail de lead** (só um código para não contar a mesma pessoa duas
    vezes). Quem é o lead: só na planilha e no Pipedrive.
- **Metas e vendas orgânicas:** lançadas na própria janela ("Editar Meta", "+ Adicionar"). Uma meta por mês, que vale
  para a origem Legacy.

## Os 3 grupos de lead (nunca misturar — explicado pelo Igor em 14/10/2026)

| Grupo | De onde vem | Quem entra | Onde conta |
|---|---|---|---|
| **Orgânico** | formulário Legacy (abas "Leads Completos" e "V2"), todos com utm orgânico | MQL e não MQL | origem Legacy; por perfil pelo canal: bio_legacy, Story_legacy, boas_vindas (Legacy); bio_clailton · instagram, Story_clailton (Clailton); bio_clailton · tiktok (TikTok do Clailton) |
| **Quiz** | planilha do quiz (desde 07/10/2026) | **só os MQL** (≥ R$ 70 mil) | também orgânico e na origem Legacy, mas mostrado à parte ("QUIZ - Boas-vindas Legacy", "QUIZ - Link da bio Clailton"…) |
| **Comunidade** | formulários da Comunidade (só utm orgânico) | todos | **totalmente à parte**: origem Comunidade, fora das contas de perfil, post e teste |

Ao falar de leads, diga sempre de qual grupo é ("12 orgânicos (5 MQL) + 2 do Quiz"; "Comunidade: 30, à parte").
Referência (planilhas, 13/10): orgânico 733 desde fev (343 MQL), Quiz 6 (todos MQL), Comunidade 745 desde abr (17 MQL).

## Regras (iguais às do Hub, com as correções)

- **MQL = faturamento a partir de R$ 70 mil** (na prática a faixa "R$ 71 a 100 mil" para cima). É o mesmo corte do
  quiz e do orgânico; só as campanhas da Black usam R$ 50 mil (ver `black-friday-2026.md`).
  Faixas: até 25 mil · 26–50 mil · 51–70 mil · 71–100 mil · 101–400 mil · 401 mil–1 milhão · 1–4 milhões · mais de 4
  milhões. "De 400 mil à 1 milhão" conta como MQL (o Hub perdia essa faixa).
- **Comunidade:** quando o faturamento vem vazio, vale a coluna "MQL (SIM/NAO)" do formulário enxuto. Desde julho o
  formulário enxuto não pergunta o faturamento, por isso o MQL orgânico da Comunidade fica 0 desde julho.
- **Canal** = utm_campaign, senão utm_content, senão a origem, senão "Sem origem". Quando o mesmo canal chega por mais
  de uma rede, o nome ganha a rede ("bio_clailton · tiktok" e "bio_clailton · instagram").
- **Quiz:** aparece como "QUIZ - Boas-vindas Legacy", "QUIZ - Link da bio Clailton" etc.
- **Mudanças de caminho confirmadas pelo Igor (16/10/2026):**
  - Desde ~05/10/2026 o **link da bio do Clailton leva ao Quiz** (Instagram e TikTok). Os formulários orgânicos do
    Clailton despencam a partir daí (TikTok ~35/semana → 0; Instagram ~16 → 1) e o que chega vem pelo Quiz, que só guarda
    MQL. Não ler como queda de interesse: comparar MQL (orgânico MQL antes × Quiz depois). O "3 reels por dia" começou
    na mesma data.
  - **boas_vindas** (utm_campaign, meio "legacy", desde 12/10/2026) é a mensagem de boas-vindas da Legacy: conta como
    **Orgânico da Legacy**.
  - legacy e legacy_v2 são só versões do mesmo formulário (troca no fim de setembro): não é mudança de caminho.
- A mesma pessoa nas abas Legacy e V2 conta uma vez (a data mais antiga).
- **Planilha × Pipedrive (conferido em 19/10/2026):** os MQL do painel (origem Legacy) = formulário orgânico + Quiz
  somados (out até 19/10: 39 + 11 = 50). No Pipedrive deram 38 + 11: a diferença foi 1 pessoa que preencheu o formulário
  do anúncio e, 5 min depois, o do story; o Pipedrive não duplica e ficou com a UTM do anúncio (conta como pago lá).
  Ao comparar, contar orgânico e Quiz juntos e esperar essa pequena sobra. Os negócios de teste do Quiz ("mac",
  "Igor Teste") seguem abertos no FUNIL IMPULSÃO e têm de sair da conta do Pipedrive.
- Cores do painel: meta abaixo do esperado em âmbar (vermelho nunca é usado para meta).

## Números para referência (planilhas em 13/10/2026)

| Mês 2026 | Legacy: leads · MQL | Comunidade orgânica: leads · MQL |
|---|---|---|
| fev | 16 · 7 | — |
| mar | 38 · 17 | — |
| abr | 62 · 24 | 1 · 0 |
| mai | 62 · 26 | 45 · 15 |
| jun | 63 · 33 | 78 · 2 |
| jul | 118 · 71 | 279 · 0 |
| ago | 93 · 58 | 141 · 0 |
| set | 212 · 87 | 114 · 0 |
| out (até 13) | 75 · 26 | 87 · 0 |

- Metas no Hub: set/2026 = vendas R$ 130 mil, 50 leads, 60 MQL; out/2026 = vendas R$ 150 mil, 200 leads, 180 MQL.
  Vendas orgânicas lançadas no Hub: set = 5 (R$ 109 mil), out = 1 (R$ 33 mil). Copiadas para o Cérebro em 14/10
  (com o ok do Igor), junto com os cliques no link por dia desde 18/09 (Legacy 8, Clailton 2). O Hub não é mais usado.
  **Essas vendas vieram do perfil da Legacy** (Igor, 20/10/2026). Ainda não há venda marcada como vinda do perfil do
  Clailton: não atribua essas vendas a ele nem as use como "vendas do Clailton".
- Seguidores em 13/10/2026: Legacy 102.389 · Clailton 262.227 · Allan 2.552.
- Canais de outubro (Legacy): bio_clailton · tiktok é o que mais traz leads (28), bio_legacy o que mais traz MQL.

## Como usar nas análises

- **Pico ou queda de lead num dia ("por que domingo foi o melhor dia?", "algum post decolou?")**: olhe os 3 a 5 dias
  antes nos DOIS perfis, Legacy e Clailton: seguidores ganhos por dia, alcance de não seguidores, o post que mais ganhou
  alcance em cada dia (a curva) e visitas/cliques no site. Um viral de um perfil puxa gente para o outro. Caso real:
  em 17/10/2026 a Legacy ganhou +7.800 seguidores com os próprios posts somando só ~12 mil de alcance novo, no mesmo dia
  em que o reel do Clailton "palácio vira circo" (publicado 16/10) passou de 1,8 milhão de alcance e o Clailton ganhou
  +18 mil; no domingo 18/10 veio o melhor dia de MQL da bio da Legacy. Sinal, não prova: diga "coincide com".
- **Achado de 19/10/2026 (90 dias, 21/07 a 17/10, números do perfil direto da Meta):** os seguidores da Legacy andam
  junto com os do Clailton, não com os posts da própria Legacy. Seguidores novos por dia, Legacy × Clailton:
  correlação 0,95 (0,82 tirando os 10 dias de viral); Legacy × alcance da própria Legacy: −0,01. A Legacy ganha
  ~50% do que o Clailton ganha, todo mês (jul 53%, ago 52%, set 52%, out 50%). As views e interações da conta da
  Legacy acompanham as do Clailton quase 1 para 1 (views da Legacy = 111% das do Clailton, na mediana diária): sinal
  de que os reels do Clailton aparecem também na Legacy (colaboração; a confirmar com o Igor). Exceção: o reel de
  07/08 (3,3 mi) deu só 24% para a Legacy. Leads da bio da Legacy por semana × visitas ao perfil da Legacy: 0,79
  (MQL 0,67); × seguidores ganhos pelo Clailton: 0,66 (MQL 0,56). Dia a dia o MQL é ruidoso: ler por semana.
- Antes de explicar uma mudança de alcance, retenção ou cliques, leia o card **📌 BIBLIOGRAFIA PERFIL LEGACY** do
  Notion (os testes do social media por dia; ver `referencias/fontes.md`) e cruze com as datas.
- Compare sempre com o período anterior do mesmo tamanho e com a média do mesmo perfil e tipo de post.
- Lead e MQL contra a meta do mês: use o "Esperado" (meta ÷ dias do mês × dias passados).
- Nunca cite nome, telefone ou e-mail de lead.
- Pendente (14/10): uma "porta de leitura" para o Claude consultar esses números direto do banco do Cérebro (proposta;
  depende da migração do Vigia, a 0004). Até lá, peça o print ou o número ao Igor, ou leia as planilhas.

## Janela Resultados (14/10/2026, v1 no ar)

`#resultados` cruza posts × leads × roteiros do Notion × testes da Bibliografia: **Linha do tempo** (por perfil, cada
dia com posts, alcance, cliques, leads do link do perfil e as marcas dos testes), **Por formato** (TD, NV, B-roll, Do topo
à falência, Análise de empresa, Cenário Brasil; leads por post numa janela de 24h; os Ganchos = 1ª frase do roteiro) e
**Testes** (antes × depois de 7 ou 14 dias). Canal → perfil: Legacy = bio_legacy, Story_legacy, quiz Legacy; Clailton =
bio_clailton (Instagram), Story_clailton, quiz Clailton; TikTok do Clailton à parte.
Achados da v1 (dados até 14/10): "Do topo à falência" é o formato que mais traz lead por post na Legacy (só 5 posts);
"Cenário Brasil" alcança ~10× mais; o teste de 3 reels/dia no Clailton aumentou os posts (23 → 32) mas o alcance médio
por post caiu (43 mil → 12 mil) e os leads também (16 → 6); tirar a tag de IA subiu o alcance médio por post em 38%.
Em construção (v2): curva diária de views de cada post, repartição estimada dos leads da bio/story pelos posts e
stories em alta, e o aviso "bombando agora".

## Raio-x de 20/10/2026 (01/09 a 19/10, API da Meta no banco do Cérebro)

Página: https://claude.ai/artifact/So1kQKCf4fFXxT5TnhYYpF (planilha dos 74 carrosséis completa, com reels da Legacy e do Clailton).
- Seguidores: a Legacy ganhou 62.418 de 01/09 a 18/10; os posts de feed dela registram só 691 (1,1%; 418 de carrossel, 273
  de foto). Ganho diário Legacy × Clailton: 0,98; × alcance dos reels do Clailton: 0,90; × alcance do feed da Legacy: 0,39.
  Estimativa: ~4,4 seguidores da Legacy por mil de alcance dos reels do Clailton + ~140/dia de base.
- Cliques no link da bio da Legacy: 414 em 48 dias; só 22 vieram de post de feed. Por dia, clique × visitas ao perfil 0,67;
  × alcance dos reels do Clailton 0,66; × alcance do feed da Legacy 0,16.
- Reels do Clailton (122, 9,5 mi de alcance): 15 passaram de 100 mil e somam 74%. De 05/10 a 19/10, mediana por reel:
  Novela 34,8 mil (22), B-roll 12,4 mil (9), TD 8,1 mil (12), TD TESTE 876 (6). Pulo no início < 48%: mediana 34 mil;
  > 57%: 11 mil. Abertura "Você...?" 17 mil × outras 12 mil. Alcance × compartilhamento 0,97. 3 reels/dia não derrubou
  a mediana por reel (15 mil antes, 16,5 mil depois).
- Reels da Legacy (25): mediana 940; notícia "Você sabia" 1.250 (pulo 54%) × depoimento entre aspas 753 (pulo 68%).
- Carrosséis da Legacy (74, API atualizada 20/10 10h53 + transcrições do Extrator; página https://claude.ai/artifact/So1kQKCf4fFXxT5TnhYYpF):
  410.641 de alcance, 418 seguidores (47 posts com zero), 694 visitas, 14 cliques. 7 passaram de 10 mil = 64% do alcance.
  Roteiro dos acertos (FMI 2027 e R$ 1,18 tri de juros): capa com fato novo + número gigante → "o que isso significa na
  prática" → "é aí que chega na sua empresa" → "você não controla X, controla Y" → prova com empresa real → oferta. Os 3
  posts com o roteiro completo trouxeram 261 dos 418 seguidores. Card "na prática": 6 posts, alcance típico 4.709 × 1.740.
  Puxam para baixo: capa com pergunta (18 posts, típico 1.384, 4 com seguidor), história com 3+ datas (18, típico 1.186,
  2 com seguidor), fecho "a lição que fica" (24, 5 com seguidor). Do topo à falência: 17 posts, 3 seguidores; os 9 de
  outubro têm todos capa em pergunta. Cliques: 6 dos 14 vieram de comparação do mesmo setor (Habib's × Giraffas etc.).
  Típico set 2.347 → out 1.539.

## Diagnóstico dos leads da bio da Legacy em outubro (21/10/2026)

Pergunta do Igor: "pior mês de leads da bio da Legacy". Banco do Cérebro (leads_legacy, cerebro_ig_conta_dia, cerebro_ig_posts),
sempre dias 1 a 20 de cada mês para comparar igual. Canal bio_legacy, sem Quiz:
- Leads · MQL até o dia 20: mai 37·17, jun 31·19, jul 68·41, ago 50·27, set 40·24, **out 41·19**. Em volume outubro empata com
  setembro; o que caiu é o **MQL** (pior desde junho) e a taxa de MQL (46% × 59–64% em jul–ago). Faixa até R$ 25 mil: 18% dos
  leads em jul–ago, 24% em set, 27% em out.
- Somando as portas da Legacy (bio 41·19 + boas_vindas 16·2 + Quiz boas-vindas Legacy 3·3) outubro dá 60·24: igual a setembro
  no MQL. A mensagem de boas-vindas (desde 12/10) divide a porta e traz lead pior (2 MQL em 16).
- Perfil Legacy, média por dia (1–20): visitas ago 1.922, set 1.385, out 2.232; cliques na bio 178, 179, 191; alcance do feed
  da própria Legacy 52.966, 17.042, **9.495**. Ou seja, chega mais gente (puxada pelos virais do Clailton) e o conteúdo de
  negócio da Legacy é visto por muito menos gente antes do clique. Lead a cada 100 cliques: ~28 ago, 22 set, 21 out.
- Posts da Legacy (1–20/10): estático mediana 1.178 de alcance (set 3.139), 63 visitas (set 250); carrossel mediana 1.520
  (set 2.181), 98 seguidores (set 304).
- Semana 05–11/10 foi a pior: alcance do feed 3.305/dia (o menor da série), 3 MQL. Coincide com o início dos 3 reels/dia,
  link do Clailton indo para o Quiz, teste de "Dicas práticas" e "Do topo à falência" com capa em pergunta.
- Copy: o CTA quase não mudou (formulário + Sessão Estratégica Gratuita). Desde 11/10, 26 dos 29 posts abrem com "Você sabia
  que...". A oferta de aniversário (26 de 31 posts na 2ª quinzena de setembro) saiu; post de 02/10 ainda citava "condição de
  aniversário". Bibliografia sem registro novo desde 13/10.
- **Julho (o melhor mês, 83·49):** 68 dos 83 leads vieram de 01 a 20/07 (pico 06–08/07: 20 leads); de 21 a 31/07, só 15.
  O feed da Legacy viveu da Copa do Mundo (fim em 19/07): "10 negócios do Neymar" (26/06) = 472.868 de alcance, o maior post
  de jun–out; Messi (08/07) 53.288; Cazé × Globo, lições da eliminação da Seleção (06/07), Argentina, Adidas. As listas
  seguintes cansaram (CR7 837, Bellingham 1.136, Kutcher 468, Xuxa 1.046). O CTA era o mesmo de hoje (formulário + Sessão
  Estratégica Gratuita). Story_legacy forte só a partir de 20/07. Métricas do perfil antes de 21/07 não existem no banco
  (a Meta guarda 90 dias): o elo alcance → lead em julho é coincidência de datas, não prova.

## Melhores semanas de MQL da Legacy × alcance (21/10/2026)

Pergunta do Igor: as melhores semanas de MQL do perfil da Legacy têm a ver com o alcance da mesma semana ou da anterior?
Banco do Cérebro, semanas de segunda a domingo, 27/07 a 18/10 (12 semanas; a Meta só guarda 90 dias). MQL do perfil Legacy =
bio_legacy + Story_legacy + boas_vindas + Quiz boas-vindas Legacy + Manychat_legacy, cada pessoa uma vez. Alcance da Legacy
sem anúncio (o "alcance" da conta inclui ~90 a 270 mil/semana de anúncio).
- Melhores semanas: 12–18/10 = 22 MQL; 24–30/08 = 18; 07–13/09 = 16; 10–16/08 = 15; 17–23/08 = 13. Piores: 21/09 e 28/09 = 7.
  A melhor antes disso foi 06–12/07 (20 MQL, Copa), sem dado de alcance.
- Correlação com o MQL semanal (com 12 semanas só vale a partir de ~0,58): alcance próprio da Legacy na mesma semana 0,13, na
  anterior 0,10 (fraco); visitas ao perfil da Legacy na mesma semana 0,71; alcance do Clailton na mesma semana 0,70; views da
  conta Legacy 0,67. Só o MQL da bio: alcance da Legacy da semana anterior 0,43 a 0,49 (sinal fraco, puxado por agosto).
- Dois tipos de semana boa: agosto (10/08, 17/08, 24/08) com o feed da própria Legacy forte (300 a 490 mil/semana) e a semana
  seguinte colhendo; set/out (07/09, 12/10) com o feed da Legacy fraco e o Clailton viralizando (3,5 e 3,6 mi de alcance na
  semana), que lota as visitas da Legacy. 12/10 veio depois da semana com o pior alcance próprio da série.
- Contraexemplo: 27/07 teve o maior alcance próprio da série (558 mil no feed) e só 10 MQL.

**Atualização de 30/10/2026** (mesmo critério; 13 semanas fechadas, 27/07 a 25/10, mais 26–29/10 parcial):
- Nova melhor semana: **19–25/10 = 23 MQL** (50 leads, recorde). Alcance do Clailton 8,4 mi (recorde, 2,3× a semana de 12/10),
  visitas ao perfil da Legacy 30,5 mil (recorde), views da Legacy 12,6 mi. Alcance próprio da Legacy 116 mil (fraco de novo).
  Semana 26–29/10 (4 dias): 11 MQL, ritmo de ~19.
- Correlação com o MQL semanal (13 semanas): visitas da Legacy 0,81 (era 0,71); alcance do Clailton 0,75; views da Legacy 0,74;
  seguidores ganhos pela Legacy 0,70 (puxado pelos virais); alcance próprio da Legacy 0,02. O padrão de 21/10 se confirmou.
- **Retorno caindo:** MQL por mil visitas à Legacy ≈ 1,2 em ago–set, 1,0 em 12–18/10, 0,75 em 19–25/10 e 0,66 em 26–29/10. As visitas
  subiram 42% de uma semana para a outra e o MQL só +1: o viral do Clailton lota o perfil, mas traz proporcionalmente menos empresa ≥ R$ 70 mil.
- Dia a dia o MQL vem ~1 dia depois das visitas (0,41 com 1 dia × 0,26 no mesmo dia). Ex.: 19 e 20/10 com visitas altas e 0 MQL;
  22/10 = 8 MQL, o melhor dia da série.
- A mensagem de boas-vindas cresceu como porta de MQL: 8 dos 23 de 19–25/10 e 5 dos 11 de 26–29/10; a bio da Legacy segue em ~13/semana.
- Não atualizado em 30/10: mídia paga (121 e Growth), que depende do Gerenciador e da planilha do Growth lidos pelo Chrome do Igor.

## Mídia paga × visitas × MQL (21/10/2026, planilha "Marketing - Legacy Educação" + Gerenciador)

Fontes: planilha do Growth https://docs.google.com/spreadsheets/d/1lmEBMrpX_mzdz7iYwyCCaLdoLHqDnj6DKGwryTdaYL0 (lida pelo Chrome do
Igor, só leitura; a conta Google ligada ao Claude não tem acesso), abas "Overview - Mídia" (anúncios do Growth por dia: investimento,
page view, lead, MQL) e "Meta - Orgânico" (= "Overview - Orgânico"). **"Meta - Orgânico" soma as DUAS campanhas de visita ao perfil**
(conferido no Gerenciador, por dia: 14/10 = 1.327 + 761 = 2.088 × 2.081 na planilha): 121 Anúncios Insta Legacy e 119 Anúncios Insta
Clailton. Para separar, ler o Gerenciador por dia (Detalhamento › Dia, filtro "Anúncios Insta"); a 122 [BOM DE GARFO] só rodou 27/07–03/08,
com valores mínimos. A 121 começou em 24/07. Semanas 27/07 a 18/10; MQL orgânico = perfil Legacy (bio, story, boas-vindas, Quiz Legacy).
- **Peso dos anúncios nas visitas:** 121 = 52.941 de 126.762 visitas da Legacy (42%) e 4.131 de 84.609 seguidores novos (5%), R$ 14.804.
  119 = 45.214 de 195.091 visitas do Clailton (23%) e 15.982 de 174.364 seguidores (9%), R$ 9.257. Visitas da Legacy por dia ≈ 131 +
  1,36 × visitas da 121 + 2,0 por mil de alcance do Clailton (explica 93%). A 119 não mexe nas visitas da Legacy (0,20).
  (Uma leitura anterior do mesmo dia, de 77% pagas, somava as duas campanhas por engano.)
- **MQL orgânico × anúncio da Legacy:** por semana, gasto da 121 × MQL 0,78; visitas da 121 × MQL 0,56; visitas que não vêm da 121 × MQL
  0,72. Mas o gasto da 121 sobe nas mesmas semanas do viral do Clailton (0,59) e da verba do Growth (0,63), então não dá para separar; e
  dia a dia, sem a tendência, visitas e gasto da 121 × MQL = −0,07. MQL por mil visitas: 0,26 nas da 121 × 0,99 nas outras (aproximado).
- **Dia a dia e com atraso (88 dias, 24/07–19/10):** no mesmo dia o anúncio da Legacy não mexe no MQL (tirando o Growth: 0,04; dias de
  Growth baixo: R$ 116 de 121 → 1,14 MQL/dia × R$ 219 → 1,07). Com atraso aparece um sinal: atraso de 2 a 12 dias, +0,12 a +0,20; verba
  da 121 nos últimos 7 dias × MQL dos 7 dias seguintes ~0,5, mantido tirando o Growth e o Clailton e antes de outubro (0,34 a 0,49).
  Semanas sem sobreposição (11): 0,40. Depois de semanas com ~R$ 870 na 121 vieram 7 a 8 MQL; depois da maior (R$ 1.786), 18.
  O que puxa o MQL no mesmo dia: verba do Growth (0,42 nos dias sem viral) e alcance do Clailton (0,36 a 0,43 nos dias de Growth baixo).
- **Seguidor não segue o MQL (21/10):** seguidores ganhos (da 121 ou no total da Legacy) × MQL, mesmo dia ou com atraso de até 14 dias,
  por 7 dias ou por semana: de −0,25 a +0,13 (nada). Desde setembro a 121 passou a entregar seguidor barato (R$ 6 a 11 → R$ 2,2 por
  seguidor; 112 a 232/semana → 373 a 488) e o MQL caiu nas mesmas semanas. O sinal com atraso está no gasto e nas visitas, não no seguidor.
- **Custo do seguidor e da visita da 121 × MQL (revisto em 21/10, mês, semana e dia):** a leitura "visita barata, visitante pior" era
  efeito da conta (MQL dividido pelas visitas) e caiu: medido direto, visita mais cara vem com MQL um pouco menor (−0,35 a −0,49 com 1 semana).
  O que muda é o jeito da campanha: até ~30/08 ela entregava visita com pouco seguidor (1,4 a 6,8 seguidores por 100 visitas, R$ 6 a 11 por
  seguidor); de 31/08 em diante, muito seguidor (10 a 20 por 100 visitas, R$ 2,2 a 3,3). Por mês: jul (8 dias) R$ 7,33/seg 1,62 MQL/dia;
  ago R$ 7,43 1,87; set R$ 2,68 1,53; out (1–19) R$ 2,26 1,74. Por semana, custo do seguidor × MQL 2 semanas depois +0,66 sem Growth e
  Clailton; seguidores por visita × MQL 1 a 2 semanas depois −0,54. Por dia (custo/seguidor dos últimos 7 dias × MQL dos 7 seguintes)
  +0,42, mas só +0,16 antes de outubro; dentro de agosto 0,05, dentro de setembro 0,76. É uma virada só (fim de agosto), não um padrão que
  se repete mês a mês; outubro foge (seguidor barato e a melhor semana, 12/10, com viral, Growth e Black). Clailton (119) não dá para testar:
  MQL dos canais do Clailton só a partir de 09/09 (~37).
- **Anúncio do Clailton (119) × MQL da Legacy:** nenhuma relação (−0,29).
- **Investimento do Growth × MQL orgânico da Legacy:** por dia, tirando a tendência, 0,32 (91 dias); por semana 0,62. Não passa pelos
  leads pagos (0,03) nem pelo Clailton (0,10). Hipótese: quem vê o anúncio do Growth e não preenche vai ao perfil e entra pela bio.
- **MQL pago (Growth):** até 28/09, gastar mais não trouxe mais MQL pago (0,02) e encareceu o MQL (0,50 a 0,67). Em outubro subiu (semana
  05/10 = 76, 12/10 = 121, CPMQL R$ 144) junto com os anúncios da Black "Viva Sem Medo" (06/10; corte de MQL da Black é R$ 50 mil).
  Alcance do Clailton não mexe no MQL pago (−0,06 antes da Black). 12 semanas: Growth R$ 159.400 e 685 MQL pagos; MQL orgânico 146.

## Capas e headlines dos carrosséis, 01/09 a 25/10/2026 (28/10/2026)

Pergunta do Igor: "nossas headlines estão ruins?". 125 capas lidas (86 da Legacy sem promo/tweet, 37 do Clailton), números da
Meta de 27/10. "Acerto" = 10 mil+ de alcance. A frase "Você sabia que..." é a abertura da **legenda**, não da capa.
- Legacy, por tipo de capa: **cenário do Brasil** (FMI, juros, dívida do país, onda de quebras, varejo) 22 posts, 7 acertos,
  429 dos 545 seguidores; com número grande 11 posts, 5 acertos, mediana 4.645. **Tema do consumidor/setor** (bets, cartão,
  blusinhas, nome sujo, carros chineses, 6x1, eleição) 19 posts, 0 acertos, mediana 1.180, 5 seguidores. **História de empresa**
  28 posts, 1 acerto, 18 seguidores; com pergunta no fim ("O que aconteceu com a X?") 17 posts, 0 acertos, mediana 1.312.
  **Comparação lado a lado** 10 posts, 1 acerto (Habib's × Giraffas 25 mil; Toyota × BYD 8.778).
- Compartilhamentos por mil de alcance: cenário do Brasil 48, empresa 9, setor 4. O alcance do carrossel vem do envio.
- Mesma abertura, resultado oposto: "recorde que ninguém queria" + varejo 16 meses em queda (21/10) = 54.314; + dívida das
  famílias sem número (01/10) = 1.925; + 83,9 mi com nome sujo "e o seu cliente pode ser um deles" (10/10) = 1.917.
- "Você" na capa de cenário/setor não ajudou (mediana 1.917 × 1.965). Capa com 26+ palavras: mediana 1.312 × 2.164 (16–25).
- Desde 20/10 (card "CAPAS QUE FUNCIONAM") nenhuma capa da Legacy usa pergunta. Na semana 19–25/10, 8 dos 16 carrosséis da
  Legacy foram tema do consumidor/setor (todos entre 511 e 3.269).
- Clailton, formato tweet (fundo branco) × foto escura com texto: mediana 9.718 (27) × 2.745 (10); de 30/09 a 16/10, 9,9 mil × 2,6 mil.
  Os 6 acima de 15 mil são opinião curta que contraria o senso comum sobre gestão/funcionário ("Quanto mais reunião...", 92.730;
  "O maior erro de um empresário é ter pena do funcionário", 37.368). Na semana 19–25/10 só saiu reflexão de empreendedor (6.942 a 13.214).
- Em 25/10 às 20h saiu na Legacy um carrossel no formato tweet do Clailton ("O segredo do sucesso..."), 7.651; o Clailton ficou sem carrossel.

## Carrosséis jun–out/2026: esqueleto, formato e capa (20/10/2026)

191 carrosséis da Legacy (01/06 a 19/10), pacote do Extrator + banco do Cérebro (seguidores/visitas/cliques só desde 16/07).
Página: https://claude.ai/artifact/DuTQJ6F3By2yBJTsAJt5RJ. 2,2 mi de alcance; 19 passaram de 10 mil = 84,5% do alcance e
1.613 dos 1.736 seguidores; 36 cliques em 156 posts.
- Esqueleto: "alerta do cenário → impacto na sua empresa" = 72 posts, 10 dos 19 acertos, 1.427 seguidores (82%). "Linha do
  tempo de uma marca" = 22 posts, 0 acertos, 4 seguidores, engajamento 1,7%. "Comparação lado a lado" = 11 posts, 9 dos 36
  cliques, 3,4 visitas/mil (média 1,2). Onda / várias marcas = melhor post típico (3.230).
- Formato: Cenário Brasil 1.203 seguidores (1,41/mil). Do topo à falência como notícia (Quero-Quero 220 mil, Piá 214 mil) ×
  como história (13 posts, típico 1.335, 3 seguidores). Listas de famosos: Neymar 472.868 (26/06), Messi 53.288, depois
  CR7 837, Kutcher 468, Xuxa 1.046 (cansou). Dicas práticas: típico 556, 0 acertos.
- Capa: afirmação com número 14 dos 19 acertos; "?" na capa = 29 posts, 0 acertos, 22 seguidores; capa com "você" 0,63
  seg/mil × 1,11; 16–25 palavras = 16 dos 19 acertos. Imagem: foto real 14% acertam × 4% das outras; IA evidente 0 acertos;
  círculo de logo/detalhe 16% × 5%. Combo afirmação com número + foto real + círculo = 38 posts, 10 acertos, 69% dos seguidores.
- Cuidado: 06–14/08 (20 posts) = 48% do alcance e 71% dos seguidores, coincide com o reel do Clailton de 07/08.
- No Notion: card "📌 CAPAS QUE FUNCIONAM" no MURAL do quadro de tarefas (https://app.notion.com/p/3ffc9747efab8173bed3e444dc48c591),
  com checklist da capa, números, exemplos e o HTML. Pedido do Igor (20/10): as análises novas ficam no MURAL, uma por card, e
  cada atualização entra no topo de "Atualizações" com a data.


## Novembro × outubro, dias 1 a 16 (17/11/2026)

Pergunta do Igor: performance dos conteúdos da Legacy no mês × mês passado. Banco do Cérebro (cerebro_ig_posts, cerebro_ig_conta_dia,
leads_legacy), 01–16/10 × 01–16/11, números da Meta de 16/11 23h. MQL com o corte de R$ 70 mil nos dois meses.
- Posts próprios: 89 × 50 (5,6/dia × 3,1). Alcance somado 279.540 × 258.753 (+8%); mediana por post 2.127 × 1.594 (+33%); média
  3.141 × 5.175 (out tinha o viral "R$ 1 trilhão de juros", 116 mil). 3 posts acima de 10 mil nos dois meses.
- Por tipo (mediana): estático 3.095 × 1.351 (23 × 15 posts, o que mais melhorou); carrossel 1.730 × 1.924 (60 × 26); reel 1.428 × 1.364 (6 × 9).
- Seguidores vindos de post 27 × 169; compartilhamentos 1.888 × 7.563; visitas vindas de post 402 × 434 (4,5 × 8,7 por post).
- Top de nov: juros R$ 1,2 tri (04/11, 22.713, 1.143 compart.), ida ao banheiro vira processo (14/11, 15.509), lucro recorde do Itaú (09/11, 13.111).
  Carrossel com legenda "Você sabia" mediana 2.767 (24 posts) × 22 carrosséis de outros temas 1.244. Posts das 9h: 12, mediana 848 (o pior horário).
- Perfil inteiro: visitas 43.002 × 25.930 (+66%), seguiram 62.472 × 12.815, cliques no site 416 × 114, views 28,0 mi × 5,3 mi. Puxado pelo
  Clailton: alcance dele 19,2 mi × 3,3 mi; views da Legacy = views do Clailton (colab).
- Leads das portas da Legacy (sem Quiz em nov): bio_legacy 101·59 MQL × 27·12; boas_vindas 73·24 × 5·2; Story_legacy 6·3 × 13·9.
  Total 180·86 × 49·26 (out com Quiz boas-vindas Legacy 3·3).

### Por que caiu o engajamento dos carrosséis e estáticos da Legacy (17/11/2026)
Carrossel + estático, por período (set · 01–16/10 · 17–31/10 · 01–16/11): posts 67 · 41 · 53 · 83; compart. por mil de alcance
40 · 30 · 13 · 7; curtidas por mil 38 · 44 · 18 · 12; salvos por mil 3,9 · 3,2 · 2,5 · 1,4; seguidores vindos dos posts 596 · 169 · 195 · 27;
alcance mediano ÷ seguidores 2,2% (out) → 1,2% (nov). Seguidores da Legacy 104 mil (média 01–16/10) → 193 mil (nov), quase todos dos virais do Clailton.
- Hipótese 1 (mais forte): a base mudou. A queda de engajamento começa em 17–31/10, junto com o salto de seguidores (114 mil → 160 mil), e
  aparece até nos posts "Você sabia" de cenário (compart. por mil 35 → 12,5). Seguidor novo veio pelo Clailton e reage pouco a notícia de negócio.
- Hipótese 2: volume. 2,6 → 5,2 posts/dia (08/11 teve 9) e o alcance do feed por dia foi 10 mil → 14,8 mil (set, com 2,2/dia, já dava 14,6 mil).
  Os horários novos rendem pouco: 9h30 (tweet branco "dor do dono", sem fato) 12 posts, mediana 848; posts de nicho (Dono de farmácia,
  oficina, construtor, restaurante) 6 posts, mediana 956, 0 seguidor.
- Hipótese 3: mistura. 42 dos 83 posts de nov abrem a legenda com pergunta "Você...? 🤔": 1,9 compart./mil, 6 seguidores no total.
  Continua funcionando fato novo + número grande + empresa/foto real na capa: juros R$ 1,2 tri (22.713, 1.143 compart.), Assaí banheiro
  (15.509), Itaú (13.111). Estáticos subiram de alcance (mediana 3.095) mas quase sem compartilhamento (alcance de seguidor, não de envio).

### Compartilhamentos da Legacy, janelas de 16 dias (17/11/2026)
Todos os posts (reel, carrossel, estático), dias 1–16 de cada mês (e 17–31/10):
- set 1–16: 49 posts, 16.931 compart., 44,7 por mil de alcance, 10 posts com 100+ · out 1–16: 50, 7.563, 29,2, 3 ·
  out 17–31: 60, 4.786, 13,2, 4 · nov 1–16: 89, 1.888, 6,8, 2. Posts com 0 a 2 compart.: 36% em out 1–16, 57% em nov 1–16.
- Por tipo, out 1–16 → nov 1–16: carrossel 7.396 → 1.606 (33,8 → 8,4 por mil); estático 48 → 268 (1,7 → 3,4); reel 119 → 14.
- Concentração: o post "R$ 1 trilhão de juros" (12/10) teve 72% dos compart. de out 1–16. Sem o maior post de cada janela: out 2.127
  em 49 posts (14,9 por mil) × nov 745 em 88 (2,9 por mil).
- Mais compartilhados de nov: juros R$ 1,2 tri (1.143), Imposto Seletivo estático (167), Itaú (64), Ferraris de Balneário (52), Vale (37).
- O que o público do Clailton compartilha em nov (top 12 reels, 13 mil a 169 mil compart.): metáfora de equipe e gestão (cavalos que
  puxam juntos 168.954; palhaço no palácio 20.439; reunião 18.592), reflexão de vida, família, tempo e legado ("Daqui a 100 anos, o que
  ainda vai ser seu?" 81 por mil; "jogo da vida" 122 por mil). Tese de 17/11 para meio e fundo de funil da Legacy (a testar): ponte entre
  essa reflexão e "a empresa que depende do dono" (Legado: "Menos de você. Mais do negócio."), sempre com história, metáfora ou número;
  o post de dor do dono sem fato (9h30) não funcionou.

### Novembro antes × depois de quinta 12/11 (17/11/2026)
Posts comparados na mesma idade (fotografia de 1 dia depois de publicar): 01–12/11 = 64 posts (5,3/dia), alcance típico 1.548,
2,9 compart. por mil, 7 seguidores, 50% com pergunta "🤔" na legenda × 13–15/11 = 19 posts (6,3/dia), 1.368, 1,3 por mil, 1 seguidor,
18 de 19 com pergunta. Salvos e visitas por mil subiram um pouco (1,1 → 1,4; 1,3 → 1,6).
Perfil, média por dia (01–12 × 13–16): visitas 2.484 × 3.298; seguiram 3.843 × 5.454 (13–15); cliques no site 21 × 40; alcance de anúncio
25.118 × 48.205 (quase dobrou a partir de 13/11); feed 14.320 × 16.365. Clailton: reel dos cavalos (12/11, 4,7 mi) → alcance dele 2,1 mi (12/11)
e 2,6 mi (13/11). Leads das portas da Legacy (corte R$ 70 mil): 108 leads, 45 MQL (3,8 MQL/dia) × 72 leads, 41 MQL (10,3/dia); bio_legacy
26 × 33 MQL. Leitura: o salto de leads coincide com o viral do Clailton e com o anúncio dobrando, não com os posts da Legacy (que pioraram).

### Orgânico × pago no perfil da Legacy (17/11/2026, banco + Gerenciador lido pelo Chrome, só leitura)
Datas do Gerenciador pela URL: o fim é exclusivo (date=2026-10-01_2026-10-31 mostra 1 a 30/10).
- Visitas ao perfil: out 1–30 = 84.421, das quais 29.051 da campanha 121 (34%, R$ 0,21 por visita); nov 1–15 = 40.535, 4.308 da 121
  (11%, R$ 0,95 por visita; alcance da 121 160.559 × 301.913 em out). A 121 entregou ~970 visitas/dia em out e ~290/dia em nov.
  As campanhas de lead (105 Legado, 125 Black, 126 Quiz) não medem visita ao perfil: o pago real pode ser um pouco maior.
- Alcance da conta: 68% de anúncio em out (884.807 de 1.290.261, soma diária) e 63% em nov 1–15 (440.833 de 701.394). Em nov o alcance
  pago vem mais das campanhas de lead (105: 184.797; 125: 74.079) que da 121.
- Views: 27,7 mi em out e 26,5 mi em nov 1–15; impressões de anúncio estimadas (alcance × frequência ~1,4 a 2) ≈ 0,7 a 1,3 mi = 3% a 5%.
  As views da Legacy são quase todas dos reels do Clailton em colab.
- A 119 (Clailton) está desativada desde ~nov: 3.319 visitas ao perfil do Clailton em nov 1–15 (25.301 em out).

### Reels do Clailton, 17/10 a 15/11/2026: o que alcança (17/11/2026)
99 reels lidos (alcance, compart., legenda). Mediana por reel: set 16.714 · out 1–16 20.778 · out 17–31 61.224 · nov 1–15 42.748;
reels acima de 500 mil: 4 · 3 · 8 · 7. Carrossel do Clailton nov 1–15 mediana 9.231 (Legacy 1.730).
- No topo, tema universal de vida com imagem concreta: cavalos/equipe 4,68 mi, amigo que não posta 3,32 mi, política 3,28 mi, sacolas
  embaixo da pia 2,61 mi, dinheiro × liberdade 1,36 mi.
- Empresa funciona quando vem por equipe/liderança com metáfora: cavalos 4,68 mi, palhaço no palácio 554 mil, reunião 371 mil, "amigo dos
  funcionários" 288 mil. Dor de dinheiro do dono vai mal: "sua empresa paga todo mundo menos você" 10.574 e 7.175, "vende, vende e não sobra"
  10.454, "vende o mês inteiro e o dinheiro não aparece" 13.569, "quem paga o salário" 15.539.
- Para levar o público do Clailton à Legacy: pendurar a Legacy nos reels de equipe/liderança (legenda, comentário fixado, story), não
  na fala (a rubrica do roteirista reprova CTA de perfil em reel de alcance).

### MQL da Legacy × alcance, Clailton, cliques, 16 semanas (17/11/2026)
Semanas de segunda a domingo, 27/07 a 15/11 (16 semanas). MQL do perfil Legacy = bio_legacy + Story_legacy + boas_vindas +
boasvindas_legacy + Manychat_legacy, corte R$ 70 mil. Alcance próprio = alcance da conta − alcance de anúncio.
Ligação com o MQL semanal: alcance próprio −0,09 · alcance do Clailton 0,79 · cliques no link da bio (website_clicks) 0,91 ·
visitas 0,52 (caiu de 0,81: em nov as visitas baixaram e o MQL subiu) · alcance de anúncio 0,45 · cliques vindos de posts 0,16 ·
visitas vindas de posts −0,07. Seguidores ganhos × alcance do Clailton 0,97; × alcance próprio −0,27. Leads da bio × cliques na bio 0,92.
Semana 09–15/11: 59 MQL (recorde), 257 cliques na bio, Clailton 9,39 mi.
Clique de post → MQL: o `cliques_link` do post é o BIO_LINK_CLICKED da Meta (quem veio do post e tocou no link da bio). Todos os
cliques caem no mesmo link (utm bio_legacy), então não dá para separar o lead que veio de post. Taxa da bio no período: 308 leads e
180 MQL em 1.333 cliques (23 leads e 13,5 MQL a cada 100 cliques). Posts deram 68 dos 1.333 cliques (5%) → estimativa de ~16 leads e
~9 MQL em 16 semanas. Para medir de verdade: link com utm por post (palavra-chave no comentário com ManyChat; o canal
Manychat_legacy já existe, 1 lead em 28/07).
O que anda junto com os cliques na bio (mesmas 16 semanas): alcance do Clailton 0,91 · seguidores ganhos 0,88 · visitas 0,66 ·
anúncio 0,49 · alcance de stories da Legacy 0,29 · cliques vindos de posts 0,13 · alcance próprio −0,16. Cliques a cada mil visitas:
5,9 em ago–set e 10,2 em 02–15/11 (quase o dobro; causa ainda não identificada: bio, tela pré-CTA, Black ou perfil de quem chega).

## Semana 16–22/11 × 09–15/11 (23/11/2026)
Pergunta do Igor: análise dos posts da Legacy da semana passada. Banco do Cérebro, Meta de 22/11 23h; comparação na mesma idade = fotografia de 1 dia depois de publicar.
- Posts: 38 × 42 (27 carrosséis, 7 estáticos, 4 reels). Alcance típico (1 dia) 1.306 × 1.400; compart. por mil 1,2 × 2,0; posts com 5 mil+ 3 × 5.
  Seguidores vindos de post 2, cliques vindos de post 2 (semana inteira).
- Perfil Legacy: cliques no site 138 × 257 (−46%); visitas 19.053 × 19.724; seguiram 15.710 × 32.278; alcance de anúncio 355.590 × 257.627 (+38%).
  Clailton: alcance 5,04 mi × 9,39 mi; nenhum reel acima de 500 mil (maior 261 mil) × cavalos 5,3 mi; mediana por reel igual (47,7 mil).
- Leads das portas da Legacy (bio_legacy + boas_vindas + Story_legacy, corte R$ 70 mil): 53 leads · 27 MQL × 113 · 59. bio_legacy 28·17 × 75·45.
  MQL a cada 100 cliques na bio ~20 × 23: a queda veio do volume de cliques (sem viral do Clailton), não da qualidade. Anúncio +38% não segurou.
- Top: fábrica de móveis perdeu R$ 500 mil em incêndio (21/11 18h, 10.134), carne subiu no restaurante (17/11 15h, 9.631, 38 compart., 34 salvos),
  Habib's/Ragazzo em recuperação judicial (20/11 19h30, 8.161), Magalu estático (4.469), Aeris (4.211), pequena indústria estático (3.913).
  Empresa conhecida em crise/recuperação judicial (Habib's, Aeris, Chilli Beans, Tok&Stok, móveis): mediana 4.211.
- Horários: 12h estático mediana 3.309 (melhor); 15h 1.882; 18h 1.562; extras 19h30/20h30 (19–21/11) 1.915; 09h30 ~900 (6 posts, pior de novo).
  Nicho com pergunta "🤔" (restaurante, construtor, oficina, fábrica): mediana ~1.500; exceção a carne do restaurante, que trazia número concreto.

## Metas de leads orgânicos jan a mar/2027 (Igor, 04/12/2026)
Igor: dezembro deve fechar em ~150 leads orgânicos; projeção de **janeiro/2027 = 250** e **fevereiro/2027 = 320**.
Base (banco do Cérebro, origem legacy, 04/12): ago 94 · set 212 · out 193 (+13 Quiz) · nov 197 (104 MQL); 16–30/11 sem viral = 71
leads (4,7/dia ≈ 145/mês, de onde vem o 150); 01–15/11 com o viral dos cavalos = 126 (8,4/dia). Dez 01–04: 57 leads, 19 MQL
(pico 01–03/12 com 53, canal "legacy").
Ritmo necessário: jan 8,1/dia (~56/semana, +67% sobre dez); fev 11,4/dia (~80/semana, +41% por dia sobre jan). Com ~50% de MQL:
jan ~125 MQL, fev ~160. Com 23 leads a cada 100 cliques na bio: jan ~1.100 cliques (~250/semana = recorde de 09–15/11),
fev ~1.400 (~350/semana, acima de qualquer semana). Os dois meses ficam acima do melhor mês até aqui (set, 212).
Março: o Igor pediu para incluir sem dar número; sugestão do Claude = **400** (mesmo crescimento de fev, +25%): 12,9/dia, ~90/semana,
~200 MQL, ~1.740 cliques na bio (~390/semana). Dezembro saiu da projeção (fica só como base).

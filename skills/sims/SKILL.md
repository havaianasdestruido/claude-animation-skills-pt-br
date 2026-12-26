---
name: sims
description: Cria uma cena de jogo de simulação de vida de 2004 para um reel, no estilo The Sims, com interface e mensagens em português do Brasil. Uma casa com as paredes cortadas vista de cima, papel de parede listrado, um personagem meio rígido com roupas pintadas e um cristal flutuante sobre a cabeça, barras de necessidades azuis brilhantes e uma mensagem pop-up do jogo. A cena embutida é um Sim fazendo torrada, a torradeira explode, o cristal muda de verde para vermelho e as necessidades despencam. Renderizado com three.js, toda textura desenhada em código. Use quando o usuário executar /sims ou pedir uma animação no estilo The Sims, de simulação de vida ou de jogo de PC dos anos 2000, ou "minha vida como um jogo The Sims".
---

# /sims

```
┌──────────────────────┐
│ ▟▀▀▀▀▀▀▀▀▀▙ gramado  │  a casa com as paredes cortadas
│[▦ Nova habilidade:    │  a mensagem azul do jogo aparece por último
│  Cozinhar · nível 0] │
│ ║│║│║│║   ◆    ▐▌   │  um cristal: verde, depois vermelho
│  ▲▲▲     \o/  (▲)   │  a torradeira estoura, ele entra em pânico
│ ▲▟██▙▲    █          │  fogo corre pela bancada
│ [Fome ▂▁▁]  / \     │  barras despencam, traços vermelhos "- -" sobem
│ [Energia ▂▁▁] (___)   │  anel brilhante aos pés dele
└──────────────────────┘
```

## Primeiro uso
A pasta desta skill é o "Base directory" que o Claude Code mostra ao carregá-la.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -s "$KIT/vendor/gsap.min.js" ] && [ -d "$KIT/node_modules/three" ] || bash "$KIT/setup.sh"
```
No Windows, execute a instalação com `powershell -ExecutionPolicy Bypass -File ...\kit\setup.ps1`; em sistemas Unix, use `./install.sh`. Precisa de ffmpeg e Node.

## Passos
1. **Escolha o caminho.** Torrada ou só novas palavras? Use a cena embutida. Qualquer outra história ("meu Sim trabalha em casa") precisa de uma cena nova, veja abaixo.
2. **Palavras.** A mensagem é o punchline: uma linha orgulhosa do jogo e depois a triste realidade ("Nova habilidade:" / "Cozinhar · nível 0"). Sem ponto final.
3. **Spec.** Escreva `<name>.sims.json` (abaixo).
4. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 2 minutos (WebGL no Chrome headless). Adicione `--snap 1.9,2.6,3.4` para PNGs rápidos.
5. **Confira** a folha: todas as palavras, o rosto do Sim e o cristal ficam dentro da moldura vermelha (as caixas azuis podem encostar na borda), e o cristal nunca fica escondido atrás da mensagem.
6. **Entregue** o caminho do mp4.

## Spec
```json
{"lines": ["Nova habilidade:", "Cozinhar · nível 0"], "needs": ["Fome", "Diversão", "Conforto", "Energia"], "wallpaper": "teal", "shirt": "#6a5136"}
```
- **`lines`**: a mensagem do jogo. Primeira linha até ~19 caracteres, segunda até ~24.
- **`needs`**: as quatro barras. Mantenha cada palavra em até 8 caracteres.
- **`wallpaper`**: a cozinha: `teal`, `mustard`, `rose` ou `sky`.
- **`shirt`**: a camiseta, qualquer cor hex.
- **`hold`** (opcional): segundos extras no fim, com tudo ainda em movimento. **`out`** (opcional): caminho de saída.

Linha do tempo: pão entrando e alavanca para baixo (0–1,0 s), a torradeira fumaça e treme enquanto ele se inclina e cutuca (1,3–2,3 s), ela explode (2,3 s), o cristal vira vermelho (2,4 s), as necessidades despencam (2,4–3,0 s), a mensagem aparece (2,82 s), uma fatia queimada cai na cabeça dele (3,3 s). Para um reel de cerca de 2 segundos, comece em 1,6 s.

## Fazer outra cena
`template.html` tem duas partes marcadas. Copie-o ao lado da spec, defina `"template": "my-scene.html"`, mantenha tudo sob **STYLE KIT** e substitua tudo sob **SCENE**. Metros em todo lugar: x vai para a direita, y para cima, z em direção à câmera.

`p` é o grupo onde um adereço entra; `null` coloca-o direto no mundo. `ry` gira o objeto (radianos). `t0` é sempre o segundo em que algo começa.

**Câmera e tempo**

| Função | O que faz |
|---|---|
| `gameCam({target: [x, y, z], az, pitch, zoom, shake})` | A câmera do jogo, ângulos em graus. `zoom` é pixels por metro: 180 mostra a casa, 430 deixa o Sim com um terço do quadro. |
| `track(t, [[time, value], ...])` | Uma curva suave por pontos-chave. Um valor pode ser número ou array. |
| `smooth(a, b, t)`, `pop(age)` | Um passo suave de 0 a 1, e um 0 a 1 com exagero para coisas que surgem com pop. |
| `onScreen(point)` | Onde um ponto 3D cai na imagem, como `[x, y]` em pixels. |

**Casa e jardim**

| Função | O que faz |
|---|---|
| `wall([x, z], [x, z], {h, paper, cut, holes})` | Uma parede com papel de parede, acabamento vermelho e borda de corte preta. `cut` = `[[metros ao longo, altura], ...]` do primeiro ponto ao segundo (altura total é 2,35), `holes` = `[[x, y, w, h], ...]`. Papéis: `teal`, `mustard`, `rose`, `sky`, `cream`, `moss`. |
| `floor(x0, x1, z0, z1, colour, kind)` | `tile`, `planks` ou `carpet`, com luz de lâmpada e bordas escuras pintadas. |
| `door(wall, x)` | Uma porta com painéis, a x metros ao longo de uma parede. |
| `windowFrame(wall, x, y, w, h)` | Uma janela; passe os mesmos números em `holes` na parede. |
| `picture(wall, x, y, w, h, draw)` | Um quadro moldurado. `draw(g, w, h)` pinta um canvas de 96 px. |
| `roomLight(x, z, strength, reach)` | Uma lâmpada quente de teto, uma por cômodo. |
| `lawn()`, `road(z)`, `path(x, z, w, d)` | Grama, rua com calçadas, caminho de pedra. |
| `hedge(x, z, length, ry)`, `tree(x, z, size)` | Sebes vivas e uma árvore folhuda. Uma sebe corre ao longo de x; `ry` = `Math.PI / 2` faz correr ao longo de z. |

**Móveis e adereços**

| Função | O que faz |
|---|---|
| `counter(p, length, x, z, ry, {back})` | Armários de madeira, 0,9 m de altura, correndo ao longo de +x a partir desse ponto com as portas voltadas para +z. `back: true` acrescenta portas atrás. |
| `fridge`, `stove`, `sofa`, `bed` `(p, x, z, ry)` | Móveis grandes. `sofa` e `bed` também recebem uma cor. |
| `table(p, x, z)`, `chair(p, x, z, ry)`, `lamp(p, x, z, height)` | Mesa de jantar, cadeira, luminária de pé com brilho. |
| `plant(p, x, y, z, size)`, `bin(p, x, z, colour)`, `rug(x, z, w, d)` | Peças pequenas que preenchem o cômodo. |
| `toaster(p, x, y, z, ry, size)` | `.set({lever, heat, char})`, cada um de 0 a 1. Agite e estique pelo `.k`. |
| `bread(p, burnt)` | Uma fatia de pão. |
| `box`, `rbox`, `cyl` | Seus próprios adereços: `box(p, w, h, d, material, x, y, z)`, `rbox(p, w, h, d, radius, material, x, y, z)`, `cyl(p, rTop, rBottom, h, material, x, y, z)`. |
| `matte`, `gloss`, `woodTex`, `paint`, `mottle`, `panel` | Materiais foscos e brilhantes, madeira, canvas pintado, marcas de pincel, painel relevado. |
| `blob(p, w, d, x, z, opacity)` | A mancha escura e suave sob tudo que está no chão. |

**Pessoas**

| Função | O que faz |
|---|---|
| `makeSim({shirt, trim, jeans, skin, hair, shoes})` | Uma pessoa, todas as cores em hex. |
| `.pose(P)`, `.face(name)` | Coloca o corpo em uma pose; o rosto é `calm`, `curious` ou `panic`. |
| `.place([x, y, z], yaw)`, `.local([x, y, z])` | Posiciona a pessoa e transforma um ponto do cômodo em alvo para a mão. |
| `.top()`, `.B.head` | O ponto acima da cabeça e os ossos, se quiser prender algo. |
| `STAND`, `mixPose(a, b, k)` | A pose de repouso e a mistura de duas poses. |
| `crystal(p, size)` | `.set(point, t, mood, spin, scale)`. `mood` 0 é verde, 1 é vermelho. |
| `footRing()` | O anel brilhante: `.set(x, z, mood, scale, opacity)`. |

**Efeitos**

| Função | O que faz |
|---|---|
| `fire([{p, t0, s, tall, n, end}, ...])` | Chamas no ponto `p`, `s` metros de largura, `tall` vezes mais altas. Defina `.value = t` no retorno a cada quadro. |
| `smoke([{p, t0, life, v, s, k, a}, ...])` | Pufs: velocidade `v`, tamanho `s`, `k` 0 branco a 1 preto, opacidade `a`. Defina `.value = t` a cada quadro. |
| `burst({p, t0, n, speed, color, size, life, hot})` | Migalhas arremessadas, ou faíscas com `hot: true`. Chame `.set(t)` a cada quadro. |
| `halo(size, colour, opacity)` | Um brilho suave para somar à cena. |

**Construindo as suas coisas**

| Função | O que faz |
|---|---|
| `group(p, x, y, z, ry)` | Um suporte vazio: coloque peças dentro e mova ou gire tudo junto. |
| `add(p, geometry, material, x, y, z, {r: [rx, ry, rz], cast, recv})` | Qualquer forma three.js, com sombras ligadas. |
| `tube(nu, nv, (u, v) => [x, y, z], (u, v) => [u, v])` | Uma pele suave para corpos, cabeças e membros. `u` contorna e `v` percorre, ambos de 0 a 1. `sect([[v, a, b], ...], v)` dá as larguras entre pontos-chave. |
| `paint(w, h, (g, w, h) => ...)` | Uma textura pintada. Dentro: `fade` (gradiente linear), `glow` (gradiente radial), `stroke(g, points, colour, width)`, `mottle`, `darkEdges` e `tone(hex, brightness, alpha)` para clarear ou escurecer uma cor. |
| `rnd()`, `rr(a, b)` | Números aleatórios com seed. Só na montagem, nunca dentro de `renderAt`. |
| `hash2(i, j, seed)`, `vnoise` | Números aleatórios que podem ser usados em `renderAt`: a mesma entrada dá o mesmo valor (lâmpada piscando). |
| `lerp(a, b, k)`, `clamp(x, a, b)` | Misturar e limitar. |
| `el(className, html)`, `show(element, on)` | Sua própria peça de interface sobre a imagem. Mova com `style.transform` em `renderAt`, não com animação CSS. |
| `SPEC`, `CH`, `WT`, `BLACK` | A spec, a altura da bancada (0,9), a espessura da parede (0,12) e o material preto das bordas de corte. |

**Interface**

| Função | O que faz |
|---|---|
| `needPanel(words)` | Quatro barras: `.set(index, 0..1, t)`. Barras baixas ficam vermelhas e piscam. |
| `minus(n)` | Traços vermelhos flutuantes: `.set(age, x, y)`. Para uma necessidade que sobe, copie e desenhe sinais de mais verdes. |
| `notice(lines, icon)` | A caixa de mensagem azul: `.set(age)`. |
| `bubble(icon)` | Um balão de fala com figura: `.set(age, x, y, t)`, em que x, y é a ponta do rabinho. |
| `ICON` | As figurinhas (`flame`, `toast`). Adicione seus próprios caminhos SVG, 120 x 120, antes de chamar `notice` ou `bubble`. |

1. **Cômodo.** Construa as duas paredes do fundo na altura total, deixe a parede lateral descer em degraus até a câmera com `cut` e deixe só um toco de 16 cm na frente. Coloque um segundo cômodo atrás e grama do lado de fora.
2. **Pose.** Uma pose é `{...STAND, ...}` com algumas alterações. Mãos e pés são pontos em metros à frente do Sim (+x é a esquerda dele, +y para cima, +z para a frente), e cotovelos e joelhos acompanham. Gire com `yaw`: 0 olha para o lado da câmera, `-Math.PI / 2` olha para a esquerda.
3. **Ação.** Escreva uma função pequena por ação, `(t) => pose`, e misture com `mixPose`. Deixe-o de lado em relação ao objeto que usa, para que a câmera veja o rosto e as mãos.
4. **Noite.** O kit ilumina um dia ensolarado. Para noite, defina `scene.background` e `scene.fog.color` como azul escuro, abaixe e azule as três luzes `hemi`, `sun` e `fill`, e faça um objeto do cômodo ser a lâmpada (uma `THREE.SpotLight` com sombra mais um `halo`). Coloque os três níveis de luz numa única função de `k`, e você acende o cômodo no momento da explosão.
5. **Um animal ou outro herói.** `makeSim` só faz pessoas. Construa outro herói com corpos `tube` e texturas pintadas, braços que alcançam pontos, uma pose `set(P)` e um `top()` para o cristal. Mantenha o cristal e o anel em quem for o herói.
6. **Uma pilha ou avalanche.** Dê a cada objeto um ponto inicial e final na montagem e faça-o voar entre eles numa curva de arremesso. Nada é simulado, então qualquer quadro pode ser desenhado sozinho.
7. **Espaço para o painel.** O painel de necessidades cobre x 70-566, y 1112-1474 e a mensagem y 256-456. Mantenha o rosto e as mãos do herói entre eles e à direita do meio; os pés do herói ou a pilha podem passar atrás do painel.
8. **Relógio.** Coloque tudo em `renderAt(t)`. Deve depender só de `t`: sem relógios, sem contadores, números aleatórios só na montagem.

## Gosto
- Um Sim, um desastre bobo, uma mensagem. A piada é um dia normal tratado como jogo.
- As paredes cortadas, o cristal e o painel azul sustentam o estilo. Mantenha os três no quadro.
- Rígido é bom: corpos ficam eretos, braços fazem a atuação e o rosto troca em um quadro.
- Mantenha as texturas pintadas e levemente desfocadas. Texturas fotográficas nítidas ou luz moderna brilhante quebram o visual.
- Sem logos de jogo, personagens, artes de interface ou música copiados.
- Nomeado a partir do visual de The Sims; sem afiliação com Electronic Arts ou Maxis.

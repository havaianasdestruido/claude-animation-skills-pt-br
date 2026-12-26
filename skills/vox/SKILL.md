---
name: vox
description: Cria um quadro explicativo de colagem de papel no estilo Vox para um reel, com manchete, etiquetas e mapa em português do Brasil. Uma mesa real com um mapa de papel dobrado, recortes em preto e branco com retícula, bordas brancas de tesoura e sombras suaves, amarelo chapado, linha vermelha, faixas de rótulo marcantes e uma manchete em serifa que recebe um traço de marca-texto, tudo movido em stop motion. A cena embutida é "Por que aviões evitam o Tibete", em que o planalto se ergue como um livro-pop-up e desvia o avião da rota. Use quando o usuário executar /vox ou pedir uma animação no estilo Vox, um explicador de colagem ou recorte, um mapa explicativo com rota vermelha ou um quadro editorial de "por que X".
---

# /vox

```
┌──────────────────────┐
│ ┌──────────────────┐ │
│ │ Por que aviões   │ │  manchete em serifa num cartão de papel
│ │ evitam ▓Tibete▓  │ │  marca-texto passa na palavra-chave
│ └──────────────────┘ │
│      ◢◣ ( ) ◢◣       │  montanhas em retícula sobem, sol amarelo atrás
│   ◢◣◢██◣◢██◣◢◣       │
│    [média 4.500 m]   │  faixa amarela de rótulo encaixa
│  ~~~~✈     • LESTE   │  linha vermelha acompanha o avião
│   mapa de papel ASIA │
└──────────────────────┘
```

## Primeiro uso
A pasta desta skill é o "Base directory" que o Claude Code mostra ao carregá-la.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -s "$KIT/vendor/gsap.min.js" ] && [ -d "$KIT/node_modules/three" ] || bash "$KIT/setup.sh"
```
No Windows, execute a instalação com `powershell -ExecutionPolicy Bypass -File ...\kit\setup.ps1`; em sistemas Unix, use `./install.sh`. Precisa de ffmpeg e Node. A renderização usa WebGL no Chrome headless.

## Passos
1. **História.** Uma pergunta com uma razão física surpreendente ("por que aviões evitam o Tibete": o chão é alto demais). Confira o número do rótulo numa fonte.
2. **Spec ou cena.** Para a cena do Tibete, escreva `<name>.vox.json` (abaixo). Para qualquer outra história, escreva uma cena nova (abaixo).
3. **Stills primeiro.** Execute `python3 "$SKILL_DIR/build.py" <spec.json> --snap 0.6,1.7,2.3,2.6,3.2,4.0` e olhe as imagens. Leva cerca de 15 segundos.
4. **Build.** Execute de novo sem `--snap`. Um clipe de 4,4 s leva cerca de 2 minutos.
5. **Confira** a folha: a manchete fica dentro da moldura vermelha e o avião não cobre nenhum rótulo.
6. **Entregue** o caminho do mp4.

## Spec
```json
{"title": ["Por que aviões", "evitam o Tibete"], "highlight": "Tibete", "label": "média 4.500 m", "region": "TIBETE", "from": "EUROPA", "to": "ÁSIA LESTE"}
```
- **`title`**: 1 ou 2 linhas, com menos de ~16 caracteres cada. Linhas mais longas encolhem para caber.
- **`highlight`**: o trecho da manchete que o marca-texto passa, escrito exatamente como está no título. `""` para nenhum.
- **`label`**: o número que responde à pergunta, com menos de ~18 caracteres.
- **`region`**, **`from`**, **`to`** (opcional): as palavras no mapa. Duas palavras em `to` viram duas faixas.
- **`accent`** (opcional, padrão `#ffd800`, que sob a lâmpada lê como cerca de `#f7e409`) e **`line`** (opcional, padrão `#e0261c`): a única cor estridente e a rota.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

Linha do tempo: o avião voa e a rota corre à frente dele (0–1,8 s), o papel se infla (1,8–2,33 s), as montanhas saltam e a rota se rompe (2,33 s), a manchete se ergue (2,5 s), o marca-texto passa (2,83–3,1 s), o rótulo encaixa (2,92–3,17 s), e o avião continua contornando até o fim. Para um reel de cerca de 2 segundos, comece em 1,6 s.

Os fatos: o Planalto do Tibete tem média acima de 4.500 m. Se a cabine perde pressão, a tripulação precisa descer para cerca de 3.000 m (10.000 pés), e ali o terreno é mais alto que isso. Alguns voos de fato cruzam a região, então diga que os aviões "evitam" o Tibete, não que nunca voam por lá.

## Escrever uma nova cena
`template.html` tem duas partes marcadas. Mantenha tudo acima de `SCENE` (o kit de estilo) e substitua tudo abaixo.

1. Copie `template.html` ao lado da spec como `my-scene.html` e defina `"template": "my-scene.html"` na spec.
2. Sob `SCENE`, monte o cenário sobre a mesa uma vez e depois escreva `draw(t)`, que posiciona tudo para o instante `t`. Mantenha as linhas finais (`renderAt`, o listener `hf-seek` e `window.__built = true`) como estão.
3. `draw(t)` deve dar a mesma imagem para o mesmo `t`: sem `Math.random`, sem relógios, nada acumulado de quadro a quadro. Use `hash`, `rng` e `jitter`.
4. A spec só aceita as chaves de `DEFAULTS` em `build.py`. Reuse essas (`title`, `highlight`, `label`, ...) ou escreva as outras palavras direto na cena.

Uma cena pequena completa:
```js
const key = lamp(scene, { dir: [-.95, 1.15, 1.15], color: 0xfff0dc, intensity: 3, size: .16 });
lamp(scene, { dir: [.25, 1.3, .35], color: 0xdfe8f2, intensity: 1, size: 1, map: 2048, bias: -.001 });
scene.add(new THREE.HemisphereLight(0xfff6ea, 0xb39b7c, .62), desk());
const map = await paperMap({ lat: -16, lon: -64, box: [-4, -4.4, 4, 4], creaseX: [-1.6, 1.6], creaseZ: [.4] }); scene.add(map.mesh);
const [x, z] = map.at(-16.5, -68.1), p = pin(); p.position.set(x, map.y(x, z), z); scene.add(p);
const hill = popup(range({ width: 2.6, h: 4, seed: 9, peaks: [[.3, .7, .3], [.6, 1, .34]] }), { x, z: z - .3, lean: .35 }); scene.add(hill);
const card = headline(SPEC.title, { width: 4.4, highlight: SPEC.highlight }), up = popup(card, { z: -2.2, lean: .5 });
card.position.y = .6 + card.userData.height / 2; scene.add(up);
function draw(t) {
  hill.open(poses(POP, t, 1.0)); up.open(poses(POP, t, 1.5)); card.userData.swipe(smooth(2, 2.4, onTwos(t)));
  aim({ x: 0, y: .4, z: -.4, dist: 13.4 - t * .2, el: 48, az: -4 + t }); develop(t, new V3(0, .4, -.4), .7);
}
```

### O kit de estilo
A mesa é o plano x/z, y é para cima e +z é em direção à câmera. Num mapa, uma unidade é 1.000 km.

Tempo
- `onTwos(t)`, `stepOf(t)`: tempo em 12 passos por segundo. Mova papel com isso e a câmera com `t` puro.
- `poses([...], t, t0)`: um valor escrito à mão por passo a partir de `t0`. `POP` é uma lista pronta para uma dobradiça que abre de repente.
- `jitter(id, t, amount)`: o deslocamento minúsculo que a mão deixa, novo a cada passo.
- `keys([[t, v], ...], t)`, `smooth`, `lerp`, `clamp`, `hash`, `rng`: curvas e números com seed.

Papel
- `desk(color)`: a superfície sob tudo.
- `sheet(poly, {tex, box, color, back, thick, folds, fold})`: papel recortado em qualquer contorno, com espessura e dobras reais. `rectCut(w, h, seed)` dá um retângulo cortado à mão.
- `flat(mesh)`: deita uma folha em pé sobre a mesa.
- `newsprint(w, h, columns, seed)`, `gridPaper()`: canvases para papéis soltos. O "texto" são só barras.
- `scraps(n, {at, spread, speed, colors})`: pedacinhos que explodem e caem, com `.fly(age, groundY)`.

Fotos e recortes
- `photo(setup, {w, h})` com `studio(scene)`: uma foto preto e branco de qualquer modelo three.js que você construir.
- `halftone(canvas, {pitch, gamma, lift, keep, spot})`: imprime em pontos de retícula. Materiais marcados com `userData.spot` imprimem na cor `spot`.
- `cutout(canvas, {width, edge, folds, fold})`: recorta com borda branca. `print(canvas, {width})` mantém a foto retangular.
- `airlinerCut(width)`, `markerCut(width)`, `range({width, h, seed, peaks, folds})`, `rangePhoto(...)`: avião, marca-texto e montanhas prontos.

Mapa
- `await paperMap({lat, lon, box, creaseX, creaseZ, land, sea})`: um mapa de relevo dobrado de qualquer lugar do mundo. `.at(lat, lon)` dá `[x, z]`, `.y(x, z)` a altura do papel. Defina `.wave.dome = {x, z, rx, rz, h}` ou `.wave.ring = {x, z, r, w, h}` e chame `.refresh()` para inflar ou ondular. Uma linha reta pelo centro é um verdadeiro círculo máximo.
- `region(map, [[lat, lon], ...])`: um contorno nesse mapa, pronto para `sheet()`.
- `pin(color)`, `thread(radius, color)` com `.lay(points, soft)`: alfinetes e linha.

Tipografia
- `headline(lines, {width, highlight})`: o cartão em serifa. `.userData.swipe(0..1)` passa o marca-texto, `.userData.tip(p)` é onde a ponta do marcador vai.
- `strip(text, {size, bg, fg})`: uma faixa de rótulo marcante.

Cenário e câmera
- `popup(mesh, {x, y, z, lean, yaw})`: abre algo como um livro-pop-up, com `.open(0..1)`. Incline para trás 0,3 ou mais quando a câmera olhar de cima.
- `lamp(scene, {dir, size, intensity})`, `moveLamp(...)`: lâmpadas com sombras de papel reais, nítidas no contato e suaves mais longe. Mova-as com a câmera.
- `aim({x, y, z, dist, el, az})`, `develop(t, focus, blur)`: a câmera, depois profundidade de campo, grão e a imagem final.

## Dados do mapa
`world.json` traz litorais e lagos do Natural Earth e sombreamento de relevo do ETOPO1 da NOAA, ambos em domínio público. Cobre o mundo inteiro, então um novo mapa não precisa de download. Não há fronteiras nele: rotule regiões, não países, onde uma fronteira é disputada.

## Gosto
- Um objeto, uma piada. O assunto da manchete deve ser o que se move.
- Amarelo é a única cor estridente e vermelho serve só para linhas. Todo o resto é papel ou preto e branco.
- Sem fita adesiva, sem etiquetas de preço e sem logos. O papel fica preso por alfinetes, dobras e seu próprio peso.
- Mantenha o texto com 44 px ou mais no quadro final e pare em uma manchete, um número e poucas palavras no mapa.
- Nomeado a partir do estilo dos vídeos da Vox; sem afiliação com eles. Não copie o logo, os cartões de título nem as filmagens deles.

---
name: ps2
description: Cria uma cena de jogo era PlayStation 2 para um reel, como um jogo de mundo aberto de 2001 a 2005 numa TV antiga, com HUD e títulos em português do Brasil. 3D macio de baixa resolução, pessoas e carros low-poly com texturas pintadas, neon em ruas molhadas, neblina noturna densa, linhas entrelaçadas e HUD de jogo (radar, estrelas de procurado, aviso de botão e um título dourado grande). A cena embutida é uma perseguição policial: uma vovó num sedã bege derrapa na curva, dois carros de polícia erram e batem numa banca de frutas, MISSÃO CUMPRIDA. Use quando o usuário executar /ps2 ou pedir uma animação estilo PS2, jogo do início dos anos 2000, console de sexta geração, "nível de procurado" ou "missão cumprida".
---

# /ps2

```
┌──────────────────────┐
│ HOTEL      ★ ★ ★ ☆ ☆ │  estrelas de procurado acendem uma a uma
│  ▓▓  MISSÃO CUMPRIDA │  título dourado encaixa no payoff
│  ▓▓ em casa antes do bingo │  linha pequena em serifa abaixo
│    ▟█▙  ▁▟▤●▤▙▁      │  polícia atrás, compras no teto
│   ▐◙██▌▐█(◉‿◉)█▌     │  ela ao volante, muito concentrada
│ (◎)  Aperte ✕ para derrapar │  radar, aviso de botão
│ ░░▒▒░░ rua molhada ░▒░░ │  neon e faróis refletidos nas poças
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
1. **Palavras.** Um título grande que pareça de jogo ("MISSÃO CUMPRIDA") e uma linha pequena que faça a graça ("em casa antes do bingo"). O aviso de botão conta ao espectador o que está prestes a acontecer.
2. **Spec.** Escreva `<name>.ps2.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 2 minutos (WebGL no Chrome headless). Adicione `--snap 1.7,2.5,3.4` para PNGs rápidos.
4. **Confira** a folha: dá para vê-la pelo para-brisa, os dois carros de polícia estão na batida e o título fica dentro da moldura vermelha.
5. **Entregue** o caminho do mp4.

## Spec
```json
{"title": "MISSÃO CUMPRIDA", "sub": "em casa antes do bingo", "prompt": "Aperte ✕ para derrapar", "plate": "VOVÓ", "car": "#d8c49a", "cardigan": "#e0568c", "stars": 5}
```
- **`title`**: a linha dourada, até 16 caracteres. **`sub`**: a linha abaixo, até 26.
- **`prompt`**: até 22 caracteres, com um de ✕ ○ □ △ desenhado como botão redondo. Linhas longas encolhem para caber.
- **`plate`**: a placa do carro dela, até 7 caracteres. **`car`**, **`cardigan`**: cores como `#d8c49a`.
- **`stars`**: quantas estrelas de procurado acendem, de 1 a 5.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

Linha do tempo: a perseguição (0–2,2 s, um carro de polícia bate nela em 1,72 s), o freio de mão (2,22 s), o deslize lateral (por volta de 2,5 s), o primeiro policial atinge a banca (2,76 s), o segundo (2,92 s), o título (2,97 s), a linha pequena (3,05 s), as estrelas se apagam uma a uma (3,4–3,8 s). Para um reel que mostra só parte do clipe, comece em 1,6 s.

## Fazer outra cena
`template.html` tem duas partes marcadas. Copie-o ao lado da spec, defina `"template": "my-scene.html"`, mantenha tudo até `END OF THE STYLE KIT`, substitua o que está sob `SCENE` e deixe as linhas finais de fechamento `</script></div></body></html>` no fim. Metros, +y para cima, pessoas e carros olhando para +z.

Uma cena é sempre as mesmas poucas peças:
```js
const stage = new Stage($('c')), scene = stage.scene, LAMPS = [];
mood({}); nightSky(scene);                                    // antes de qualquer coisa que assa luz
streetLamp(scene, LAMPS, -4, 2);                              // primeiro lampiões e neon, depois prédios e chão
const wet = tex(256, 256, (g) => { rect(g, 0, 0, 256, 256, '#5c5a72'); speckle(g, 0, 0, 256, 256, 4000); });
const road = new Build().quad([-40,0,20],[40,0,20],[40,0,-5],[-40,0,-5],40,14).mesh(wetMat(stage, wet), scene, { lamps: LAMPS });
stage.dry.push(road);                                         // o chão nunca reflete a si mesmo
const guy = person({ top: '#c0a050', moods: ['calm', 'shock'] }, scene);
function pose(t) {                                            // posiciona tudo a partir de t sozinho
  lampsNear(LAMPS, 0, 0); guy.setMood(t > 2 ? 'shock' : 'calm'); POSE.idle(guy, t);
  const C = stage.cam; C.position.set(.5 * t - 1, 1.3, 5); C.lookAt(0, 1.2, 0); C.fov = 46; C.updateProjectionMatrix();
}
function renderAt(t) { stage.render(t, pose, { ghost: .24, back: 1 / 45 }); /* depois o HUD */ }
window.addEventListener('hf-seek', (e) => renderAt(e.detail.time)); renderAt(window.__hfThreeTime || 0);
```

O kit. Cada função tem suas opções completas num comentário acima dela no template.

Tempo
- `kf(t, [[time, value, ease]])`: keyframes; ease é `s` suave (padrão), `l` linear, `in`, `out`, `back`.
- `travel(t, [[time, speed]])`: distância percorrida, para qualquer coisa que dirige ou rola.
- `ring(t, t0, freq, damp)`: mola que treme após um impacto em `t0`. `wob(t, a, b, c)`: tremor de câmera na mão.
- `smooth(a, b, x)`, `lerp`, `clamp`, `mod`: as usuais. `hash(a, b)`: número aleatório fixo, seguro em qualquer instante.
- `rnd()`, `rr(a, b)`, `pick(list)`: aleatório com seed, só durante a montagem da cena.

Pintura e materiais
- `tex(w, h, (g) => ...)`: uma textura de canvas. `rect`, `speckle`, `grime`, `shade`, `blot` a preenchem e `words(g, text, x, y, size, colour)` escreve nela.
- `KNIT`, `CLOTH`: texturas prontas para roupas.
- `mat({map, tint, glow, env, unlit, alpha})`: o material único, iluminado por vértice. `env` é cromo, `unlit` é para letreiros, `alpha` é `cut`, `blend` ou `add`.
- `wetMat(stage, map, {metres, wet})`: chão que reflete o que está sobre ele.

Luz
- `mood({sky, ground, key, keyDir, fog, fogRange, fill})`: a luz e a neblina do nível. Chame primeiro; `mood({})` é esta noite.
- `lampsNear(lamps, x, z)`: ilumina os objetos em movimento com as 8 lâmpadas mais próximas. A cada quadro.
- `flashLight(i, x, y, z, range, r, g, b)`: 6 luzes móveis (`i` de 0 a 5), para sirenes e faróis.

Modelos
- `new Build()`: encadeie `.at(x, y, z, rx, ry, rz)` e `.ink(colour)`, depois `.box(w, h, d, x, y, z)`, `.quad(a, b, c, d, nu, nv)`, `.tube(r0, r1, height)`, `.ball(rx, ry, rz)`, `.beam(from, to, width)`, `.loft(rings)`, `.tri`; finalize com `.mesh(material, parent, {crease, lamps})`.
- Com `lamps` a luz é assada no modelo e ele não pode se mover. Omita para qualquer coisa que se move.
- `group(parent, x, y, z)`: um vazio para mover peças juntas.

Pessoas e carros
- `person({skin, hair, style, glasses, old, top, topTex, pants, head, moods, seated}, parent)`: uma pessoa com articulações. `setMood('calm')` (ou `focus`, `grit`, `smug`, `shock`; liste em `moods`), `reach('L', x, y, z)` coloca uma mão em algum ponto.
- `POSE.idle`, `POSE.walk`, `POSE.cheer`, `POSE.panic` `(person, t, offset)`: movimentos do corpo inteiro, a cada quadro.
- `car({paint, shine, police, plate, trim, lights, dirt}, parent)`: `spin(angle)`, `steer(angle)`, `lean(pitch, roll, lift)`; `seat.L` guarda uma pessoa `seated`, `rack` é o teto.
- `carGlow(car, sprites, {flash: [red, blue], brake})`: clarão dos faróis, lanternas de freio e sirene.

Cidade
- `nightSky(parent)`: céu, estrelas, lua e skyline distante.
- `building(parent, lamps, x, z, w, d, h, wall, {s: [shop, shop]}, {faces: 's'})`: um bloco centrado em x, z com lojas nos lados que você indicar (`n` -z, `s` +z, `e` +x, `w` -x).
- `wallTex('brick' or 'panel', base, trim)`: a parede dos andares de cima. `shopTex(name, 'glass' or 'shutter', base, light, neon)`: a fachada da loja.
- `neon(parent, lamps, text, x, y, z, w, h, 0xff3d6e, {face: 'z', vertical, range, power})`: letreiro aceso que também ilumina a rua.
- `streetLamp(parent, lamps, x, z, turn)`: lampião de sódio. `lampGlow(lamps, sprites)`: o brilho ao redor de cada um, a cada quadro.

Efeitos
- `new Sprites(max, parent)`: depois, a cada quadro, `begin()`, `put(kind, x, y, z, size, r, g, b, a, {add, vel, rot})`, `end()`. Tipos: 0 fumaça, 1 brilho, 2 rastro, 3 faísca; `add` soma luz, `vel` estica em faísca.
- `bakeFlight([{t0, p, v, r}])`: objetos que voam, quicam e rolam, calculados uma vez. `.at(i, t, out)` dá a posição.

Tela
- `new Stage(canvas)`: o console: render pequeno, espelho molhado, ghost, brilho, entrelaçamento. `.render(t, pose, {ghost, back})`.
- `makePrompt(el, text)`: o aviso de botão. `fitText(el, width)`: encolhe uma linha para caber.
- `makeStars(el, n)`: as estrelas de procurado. `makeTitle(el, text)`: o título dourado.
- `drawRadar(canvas, {me: {x, z, yaw}, roads: [[x0, z0, x1, z1, width]], blips: [{x, z, c}], metres})`: o mapa redondo.

Duas regras: toda posição vem só de `t` (sem acumuladores, sem `rnd()` em `pose`), porque o ghost desenha cada quadro duas vezes e os quadros renderizam em qualquer ordem. E as peças `#hud` do kit ficam no HTML da página, então deixe-as lá e oculte as que não usar.

## Gosto
- Uma pessoa comum fazendo algo absurdamente sério. Uma piada, uma batida, um título.
- O visual é macio, não pixelado: texturas desfocadas, luz em manchas, neblina, um rastro fraco atrás de objetos rápidos. Pixels duros e cantos oscilantes são `/low-poly`.
- Mantenha a câmera baixa e próxima, e coloque algo brilhante no chão molhado.
- Desenhe sua própria cidade, pessoas e nomes de lojas. Não use título, logo, mapa, fonte ou personagens de jogos reais.
- Ninguém se machuca: frutas, caixas e calotas voam, as pessoas se afastam de um salto.
- Nomeado a partir do visual dos jogos da era PS2; sem afiliação com Sony, PlayStation ou nenhum estúdio.

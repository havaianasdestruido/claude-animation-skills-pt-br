---
name: roblox
description: Cria uma animação 3D no estilo Roblox para um reel, com personagens em blocos e legendas em português do Brasil. Plástico arredondado e macio, rostos desenhados simples, salas claras e limpas e legendas brancas de uma palavra. A cena embutida é "O chão é lava, na escola": o piso da sala racha, um garoto de moletom azul salta de carteira em carteira, dá o grande salto para a mesa do professor, e um colega erra e se desfaz em seis blocos. Vem com um kit de personagens, rostos, poses e adereços para novas cenas. Use quando o usuário executar /roblox ou pedir uma animação no estilo Roblox, com personagens em blocos ou uma história em mundo de jogo.
---

# /roblox

```
┌──────────────────────┐
│ ▭  ▭   ▭   ▭   ▭  ▭  │  sala clara, luminárias no teto
│ ▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼ ◷  │  quadro-negro com as suas palavras
│ ┌──────────┐  (●)    │
│ │PROIBIDO  │ ┌▟█▙┐   │  o herói, braços levantados, sobre a carteira
│ │CORRER    │ ▀▐█▌▀   │
│  ai!   \o/    ▐ ▌    │  colegas gritam nas carteiras
│  ▣ ▪ ▫      ▄▄▄▄▄▄▄  │  o que errou, em seis blocos
│ ≈≈≈≈ LAVA ≈≈█▌ ▐█≈≈  │  legenda de uma palavra, branca, contorno escuro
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
1. **Palavras.** Três legendas que formam uma frase curta, uma ou duas palavras cada ("o chão" / "é" / "LAVA"). A última é o punchline e fica na tela.
2. **Spec.** Escreva `<name>.roblox.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 2 minutos (WebGL no Chrome headless). Adicione `--snap 1.7,2.6,3.2` para PNGs rápidos primeiro.
4. **Confira** a folha: o rosto do herói e as legendas ficam dentro da moldura vermelha, e nada cobre o rosto dele.
5. **Entregue** o caminho do mp4.

## Spec
```json
{"lines": ["o chão", "é", "LAVA"], "oof": "ai!", "board": ["PROIBIDO", "CORRER"], "hoodie": "#2f6bff", "beanie": "#ffc928"}
```
- **`lines`**: de 1 a 3 legendas. A primeira aparece a partir de 0,5 s, a segunda a partir de 2,02 s, e a última encaixa grande em 2,28 s, no salto. Mantenha a última com até 8 caracteres.
- **`oof`**: a palavrinha sobre o colega que se desfaz, a partir de 2,92 s.
- **`board`**: até 2 linhas de giz, até 9 caracteres cada. Apenas letras, dígitos e `! ? + - =`.
- **`hoodie`**, **`beanie`**: as cores do herói. Evite laranja, senão ele se perde na lava.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

Linha do tempo: o chão racha e quebra da parede do fundo para a frente (0–2 s), o herói salta por três carteiras (0,44–1,78 s), corre (1,78–2,28 s), salta (2,28 s) e aterrissa (2,76 s). O colega cai e se desfaz em 2,82 s. O herói comemora, vê o que aconteceu (3,5 s), dá de ombros e comemora de novo.

## Fazer outra cena
`template.html` tem duas partes marcadas. Copie-o ao lado da spec, defina `"template": "my-scene.html"`, mantenha tudo sob `STYLE KIT` e substitua tudo sob `SCENE`.

1. Chame `makeStage()` uma vez. Construa pessoas, adereços e efeitos uma vez, fora de `renderAt`.
2. Escreva `renderAt(t)`: ponha as pessoas em pose, mova os adereços, ajuste a câmera, chame `stage.render()` e depois desenhe as legendas.
3. Mantenha as duas últimas linhas do script (o listener `hf-seek` e a primeira chamada a `renderAt`).
4. Os campos da spec `lines`, `oof` e `board` chegam à sua cena como `SPEC.lines`, `SPEC.oof` e `SPEC.board`. Escreva os que usar na sua spec, ou aparecerão as palavras da cena da lava.

Tudo deve ser função apenas de `t`. Sem `Math.random()`, sem relógios, nada que lembre o quadro anterior: use `rng(seed)` na montagem.

Uma unidade é um "stud". Um garoto tem 5,2 de altura, fica em y 0 e olha para +z, em direção à câmera. Ângulos em graus.

```js
const stage = makeStage(), { scene, camera } = stage;
makeRoom(scene);
const kid = makeKid({ shirt: '#2f6bff', hoodie: true, pants: '#3a3f55', hair: ['curly', '#2a1d1a'] }); scene.add(kid.root);
const word = caption('olá', { t0: .4, size: 120 });
function renderAt(t) {
  pose(kid, t < 1 ? POSES.run(t * 23) : mix(POSES.land(), POSES.cheer(t), smooth(1, 1.3, t)));
  camera.position.set(0, 5, 15); camera.lookAt(0, 4, 0);
  stage.render(); word(t);
}
```

**Pessoas**
- `makeKid({...})`: uma pessoa. `skin, shirt, stripe, collar, pants, skirt, dungarees, shoes, sole, hair, hat, hoodie, string, badge, pack, sleeveBand, glasses, face`. Cabelos: `short swoop bob long pony buns curly spiky`. Chapéus: `beanie cap band`. Distintivos: `bolt star heart`. Extras no rosto: `plaster freckles blush brow`.
- `pose(kid, {...})`: coloca o garoto em uma pose. Membros são `[balanço para a frente, abertura para o lado, dobra]`. O pé mais baixo fica sempre em `y`, salvo com `air: true`.
- `POSES`: `stand sit run hop leap crouch land cheer yell panic point balance flail shrug`. `run` recebe uma fase, `hop` e `leap` recebem 0..1 ao longo do salto, e as demais recebem o tempo. `crouch`, `land` e `shrug` não recebem nada.
- `mix(poseA, poseB, k)`: mistura duas poses. Antecipação é um `mix` para `crouch`, e acompanhamento é um `mix` de `land` para a próxima pose.
- `setFace(kid, name)`, ou `face:` numa pose: `smile happy grin focus go yell yell2 shock scared wince worry sideeye awkward blink dizzy`.
- `hopPath(t, stops, heights)`: onde um garoto está enquanto salta de lugar em lugar.
- `FACES.sleep = { eyes: 'closed', brow: 0, lift: 0, mouth: 'none' }` adiciona um rosto. Olhos: `dot wide happy closed shut x`. Bocas: `smile side line wavy o laugh yell YELL grin teeth tongue none`.
- `makePieces(spec)` + `popPieces(pieces, secondsSincePop, [x, y, z], floorY)`: o mesmo garoto como seis blocos soltos que voam, caem e quicam.

**Animais e outras criaturas.** Comece de `makeKid`, para que `pose` e `POSES` continuem funcionando, e troque as peças:
- As articulações são `root tilt trunk neck head armL armR elbowL elbowR legL legR`. Pendure orelhas, patas, rabo ou algo para segurar com `add(...)` ou `group(...)`.
- `kid.head.clear()` esvazia a cabeça para a sua. `kid.trunk.remove(kid.trunk.children[0], kid.trunk.children[1])` tira o tronco e a gola.
- `pose()` define um rosto humano a cada quadro, então pinte seus próprios olhos e boca com `paint(...)` em planos pequenos e defina-os depois de `pose()`.
- Pernas curtas: escale `legL` e `legR` em y e multiplique `kid.tilt.position.y` pelo mesmo número após cada `pose()`.
- Use olhos brancos em pelagem escura. Os olhos `dot` na cor da tinta desaparecem aí.

**Lugares e adereços**
- `makeStage({ sky, sun, hemi, shadow, glow })`: renderer, luzes, sombras e brilho suave. Retorna `{ scene, camera, sun, hemi, render }`.
- `makeRoom(scene, {...})`: paredes, piso de tábuas, teto e luminárias. `heat(k)` no resultado ilumina as paredes por baixo.
- Noite em ambientes fechados: `makeStage({ sky: '#22345f', sun: 1.15, hemi: 1, ground: '#3a4f80' })`, depois `stage.sun.color.set('#cfe0ff')`. Dê paredes azuis e `lamps: 0` a `makeRoom`, e deixe uma coisa quente brilhar. Mantenha o azul razoavelmente claro, ou vira lama no celular. `PROPS.window` mostra céu de dia, então pinte o seu.
- `makeStreet(scene)`: grama, rua e calçadas. Ilumine com `makeStage({ sky: '#7cc6ff', shadow: [-24, 24, 24, -30] })`.
- `PROPS` internos: `desk chair bigDesk globe apple books cup backpack clock window door poster bunting shelf`. Externos: `house tree bush cloud`.
- `chalkboard(...)` + `chalk(...)`: um quadro com letra de giz. `chalk` também escreve letreiros de loja dentro de qualquer textura `paint(...)`. Não use `fillText` ali: a fonte pode ainda não ter carregado.

**Efeitos**
- `makeLava(scene, { rings })`: lava de desenho com bolhas, ondas e luz própria.
- `makeBreakingFloor(scene, { breakAt })`: ladrilhos que racham e caem no instante dado por `breakAt(x, z)`.
- `makeSplash`, `makePuffs`, `makePapers`: gotas, pufs suaves e papel voando, cada um a partir de uma lista de eventos.

**Palavras, câmera, formas**
- `caption(text, { t0, t1, x, y, size, tilt })`: retorna `draw(t, dx, dy)`. Uma palavra grande de 7 letras cabe em size 146, uma de 4 em 196.
- `onScreen(camera, x, y, z)`: onde um ponto 3D cai em pixels, para fixar uma palavrinha em alguém.
- `track(t, [[time, value], ...])`: curva suave por pontos-chave, para câmeras e qualquer outra coisa.
- `clamp lerp smooth easeOut back wobble rng`: a matemática. `back(k)` passa do ponto e acomoda, `wobble(secondsSinceHit)` é o tremor após um impacto.
- `block(w, h, d, {...})` + `plastic(colour)` + `add(parent, geometry, colour, x, y, z)`: monte seus próprios adereços do mesmo jeito que o resto.

## O que faz o estilo
- **Blocos com cantos macios.** Cada parte do corpo é um bloco arredondado com punho ou barra alargada. Cotovelos e joelhos dobram, mas só um pouco.
- **Os rostos fazem a atuação.** Dois olhos ovais altos, sobrancelhas finas e uma boca pequena, desenhados chapados numa cabeça redonda. Troque o rosto a cada beat.
- **Poses grandes e claras.** Braços para cima, pernas abertas, corpo todo inclinado. Esmague no pouso, passe do ponto na subida. Ninguém fica parado: a plateia quica e grita no próprio ritmo.
- **Claro e limpo.** Paredes creme, uma cor saturada por camiseta, sombras suaves, brilho só no que realmente reluz.
- **Lente aberta, perto do herói.** Recue na frente de quem corre e incline para cima com o salto.
- **Uma ou duas palavras por vez**, brancas com contorno redondo escuro, onde não cubram um rosto.

## Gosto
- Um problema bobo, um herói, um payoff. Tem de ficar claro sem som.
- Bobo, nunca assustador. Quando alguém perde, se desfaz em blocos e diz `ai!`.
- Crie seus próprios personagens. Não use logo, rostos, avatares ou nomes de jogos da Roblox, nem personagens de outro criador.
- Nomeado a partir do visual dos jogos Roblox; sem afiliação com a Roblox Corporation.

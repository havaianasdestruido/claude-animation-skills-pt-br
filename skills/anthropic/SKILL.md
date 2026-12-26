---
name: anthropic
description: Cria uma animação serena e cinematográfica de "horizonte travado" para um reel, no estilo dos filmes de lançamento da Anthropic, com legendas e título em português do Brasil. Um único horizonte curvo permanece nos mesmos pixels enquanto mundos inteiros cortam seco ao redor dele e um pequeno viajante segue andando na mesma velocidade; depois, um título branco em serifa se acomoda sobre a curva. A cena embutida é "Siga em frente": savana, estepe noturna, mar, deserto, gelo polar, Terra vista da órbita, Lua, Marte, "Siga em frente". Cada mundo é um shader procedural com aparência de fotografia, sem imagens nem filmagens. Use quando o usuário executar /anthropic ou pedir um filme de lançamento no estilo Anthropic, um match-cut de horizonte ou mundos cinematográficos calmos cortando ao redor de uma linha.
---

# /anthropic

```
┌──────────────────────┐
│                      │  um céu grande e quieto, uma foto por mundo
│                      │
│                      │
│      Siga em frente  │  título branco em serifa, apoiado na curva
│     __..----..▟▙     │  o pequeno viajante, sempre rumo à direita
│ _.-'          '-._   │  O horizonte: mesmos pixels em todos os mundos
│ ░░▒▒░░▒▒▓▓▒▒░░▒▒░░   │  mar, areia, neve, crateras: tudo shader
│ ▒▒░░▒▒▓▓▒▒░░▒▒▓▓▒▒   │
└──────────────────────┘
```

## Primeiro uso
A pasta desta skill é o "Base directory" que o Claude Code mostra ao carregá-la.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -s "$KIT/vendor/gsap.min.js" ] || bash "$KIT/setup.sh"
```
No Windows, execute a instalação com `powershell -ExecutionPolicy Bypass -File ...\kit\setup.ps1`; em sistemas Unix, use `./install.sh`. Precisa de ffmpeg e Node. Os shaders são pesados: um computador com placa gráfica de verdade renderiza em cerca de 2 minutos; sem ela, bem mais devagar.

## Passos
1. **Ideia.** Uma frase que cresce a cada corte ("todos os horizontes que a humanidade cruzou"). Os mundos são os passos; o título é o ponto do filme.
2. **Palavras.** Um título de 1 a 3 palavras, até ~16 caracteres, sem ponto final ("Siga em frente").
3. **Spec.** Escreva `<name>.anthropic.json` (abaixo).
4. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Para PNGs rápidos de cada mundo, adicione `--snap 0.3,0.9,1.5,1.9,2.15,2.4,2.65,3.2`.
5. **Confira** os stills: dá para nomear cada mundo em meio segundo, o viajante não encosta no título e nada além do horizonte traça a linha entre o chão e o céu.
6. **Entregue** o caminho do mp4. O grão de filme deixa o arquivo grande (cerca de 40 MB para 4,4 s); esse é o master, o Instagram comprime depois.

## Spec
```json
{"title": "Siga em frente", "worlds": ["savanna", "steppe", "sea", "dune", "ice", "orbit", "moon", "mars"], "grain": 1}
```
- **`title`**: aparece em fade 0,13 s após o último corte e fica nítido 0,3 s depois.
- **`worlds`**: de 2 a 10 nomes, em ordem. O último permanece na tela e sustenta o título, então não termine com `ice` (o céu é claro demais para texto branco). Embutidos: `savanna` (dois corredores, uma acácia e um sol imenso), `steppe` (um cavaleiro com tocha sob a Via Láctea), `sea` (um veleiro ao crepúsculo), `dune` (uma caravana de camelos), `ice` (um esquiador puxando um trenó sob um sol branco baixo), `orbit` (uma estação espacial sobre as luzes da cidade ao amanhecer), `moon` (um astronauta saltitante, a Terra no céu), `mars` (um rover que pousa na própria poeira).
- **`grain`**: grão de filme, de 0 a 2.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

Com 8 mundos, os cortes acontecem em 0,60, 1,20, 1,77, 2,07, 2,30, 2,53 e 2,73 s. Eles aceleram em direção ao último. Para um reel que mostra só parte do clipe, comece em 1,6 s.

## Criar outra cena
Copie `template.html` ao lado da spec e defina `"template": "my-scene.html"`. O arquivo tem duas partes: mantenha **STYLE KIT** e reescreva **SCENE** (cerca de 15 linhas: a lista de mundos, `travellerX(t)` e o título).

**O kit, JavaScript**
- `HZ`, `horizonY(x)`, `horizonTilt(x)`: o único círculo de horizonte (y 960 ao centro, 1037 nas duas bordas), sua altura e sua inclinação em qualquer x.
- `WORLDS[name]`: um mundo: seus shaders, sua luz (`key`), sombra, ar e correção de filme.
- `TRAVELLERS[name]`: `draw(g, t, x)` num canvas 2D, além de `lean`, `sink`, `lift(t)`.
- `shoot({world, t, x, frame, lift})`: filma um quadro: mundo, sombra, viajante, poeira, filme.
- `cutTimes(names, endFrame)`: cortes que aceleram, em quadros inteiros.
- `title(text, on)`: o título em serifa sobre a curva, `on` de 0 a 1.
- `cap`, `blob`, `poly`, `line`, `shade`: desenhar um membro, uma forma suave, uma forma rígida, uma corda, um gradiente.
- `step2`, `knee`, `leg`: pés que firmam no chão e não deslizam, para qualquer coisa com pernas.

**O kit, GLSL** (dentro de `look`, `map` e `over` de um mundo)
- `ink(r, g, b)`: escreva a cor que quer VER (números inteiros de 0 a 255) e receba a luz que a produz. Use para os céus.
- `ramp(x, a, b, c, d, stops)`: gradiente de céu com 4 paradas. `along(px)`: x ao longo da curva, y px acima dela.
- `gn`, `fbm`, `ridge`, `voro`, `h1`, `h3`: ruído, células e números aleatórios.
- `hit(px, angle)`: o chão redondo sob um pixel. 70 graus é alto e curto, 82 é baixo e longo.
- `relief(h)`: relevo 3D real a partir do `map` do mundo. `sunlight(...)`: as sombras projetadas dele. `nrm`, `aim(az, el)`: direção da superfície, direção do sol.
- `grass(px, t, seed)`: uma encosta, lâmina por lâmina, balançando ao vento.

**Um novo mundo** precisa de um `sky` e um `ground`. O kit desenha a linha entre eles, então um mundo não pode movê-la:
```js
WORLDS.salt = { traveller: 'caravan', deep: .004,
  key: { from: [-.8, -.6], wrap: 4, hard: 1.5, sun: [1.6, 1.2, .9], amb: [.12, .12, .14] },     // from: em direção ao sol, y para cima é negativo
  shadow: { dir: [.95, .1], len: 2, dark: .9, tint: [.4, .45, .55] }, grade: { con: .3, vig: .55 },
  map: `float relief0(vec2 g, inout float m){ vec3 v = voro(g * vec2(26., 34.) + .3 * gn(g * 30.), 3.); return .0016 * smoothstep(.10, .0, v.y) + .0004 * fbm(g * 200., 3) - .003; }`,
  look: `
  vec3 sky(vec2 px){ float y = along(px).y; return ramp(y / 960., ink(236,190,150), ink(206,176,168), ink(140,150,172), ink(70,92,128), vec3(.15, .5, 1.05)); }
  vec3 ground(vec2 px){ Hit h = hit(px, 72. * PI / 180.); Ter t = relief(h); vec3 L = aim(-70., 14.), n = nrm(t.sl); lit = sunlight(t.G, t.z, L, .04);
    vec3 c = vec3(.8, .76, .72) * (vec3(1.8, 1.35, 1.) * max(dot(n, L), 0.) * lit + vec3(.2, .23, .3) * t.ao);
    return mix(c, ink(230,186,148), .4 * exp(along(px).y / 70.)); }` };
```
Adicione antes da parte SCENE e coloque `"salt"` na spec. Opcionais: `map` (relevo, alturas iguais ou abaixo de 0, `deep` é o mais baixo), `over` (o que passa na frente: poeira, neve, luz), `live: 4` (redesenha o chão a cada quadro, para água e grama), `edge` (de 0 a 1 px: apara um chão muito brilhante cujo brilho faz a linha parecer um fio mais alta).

Dê a cada mundo um degrau de tom claro na linha, do começo ao fim: água e neve ao longe ficam azul-acinzentadas, nunca da cor do céu. Se a borda desaparecer, o olho salta para a próxima onda ou crista e o horizonte parece oscilar no corte.

## Gosto
- **O horizonte nunca se move.** Sem movimento de câmera, zoom, tremor ou saliências na silhueta. Qualquer coisa que quebre a linha quebra o filme.
- **O viajante é uma única jornada.** Mesmo lugar, mesma velocidade e mesmo tamanho (cerca de 100 px) em todos os cortes. Só muda quem ele é.
- Primeiro a luz: escolha onde está o sol e depois dê ao chão, ao viajante e à sombra o mesmo sol. Os viajantes são quase silhuetas; coloridos e brilhantes parecem adesivos.
- Deixe vizinhos contrastarem: quente e depois frio, claro e depois escuro.
- Névoa no horizonte, foco suave embaixo, vinheta discreta, um pouco de grão. Sem raios de lente nem gradientes roxos.
- Um título, uma vez só. Apenas cortes secos, nunca fade entre mundos.
- Sem logos, nomes ou pessoas reais. Nomeado a partir do visual dos filmes de lançamento da Anthropic; sem afiliação ou endosso da Anthropic.

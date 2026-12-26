---
name: zach-d-films
description: Cria um curto de explainer 3D em desenho animado no estilo "e se...?" (9:16), no espírito dos vídeos de Zack D. Films, inteiramente por código com three.js. Pessoas, adereços e efeitos procedurais, céu azul de estúdio, impactos em câmera lenta, uma onda de força vermelha, cortes rápidos e legendas de 1 a 3 palavras sincronizadas com a narração. Use quando o usuário executar /zach-d-films ou pedir um explainer 3D em desenho animado, um curto do tipo "isso poderia parar aquilo?" ou um "e se..." com personagens e adereços.
---

# /zach-d-films

```
┌──────────────────────┐
│      blue sky        │  pessoas e adereços 3D procedurais, sombras suaves
│    ◕‿◕   ⛨           │  profundidade de campo, bloom, grão leve
│   /▓▓▓\  ⟶  •        │  impactos em câmera lenta, faíscas, onda de força vermelha
│     ▓▓               │
│     arrows           │  legendas de 1-3 palavras, brancas e negrito, no terço inferior
└──────────────────────┘
```

Acompanha um exemplo pronto: `engine/` é um curto finalizado de 29,5 s, "Could ancient armour stop a bullet?" (9 planos: tiro, bala achatando em câmera lenta contra um colete, espada em cota de malha, maça em armadura de placas com onda vermelha, arqueiro, flecha e grito, bala atravessando dois suportes). Ele vem sem narração, então você traz a sua. Sem vínculo com Zack D. Films; "o estilo" significa o formato: uma pergunta, uma ideia equivocada, uma virada no "Mas", exemplos que se acumulam e uma conclusão.

## Primeiro uso
A pasta deste skill é o "Base directory" que o Claude Code mostra ao carregá-lo.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -d "$KIT/node_modules/playwright" ] || bash "$KIT/setup.sh"
PY="$KIT/.venv/bin/python"; [ -x "$PY" ] || PY="$KIT/.venv/Scripts/python.exe"
[ -x "$PY" ] && [ -d "$KIT/models" ] || { if [ -x "$KIT/.venv/Scripts/python.exe" ]; then powershell -ExecutionPolicy Bypass -File "$KIT/setup.ps1" -Voice; else bash "$KIT/setup.sh" --voice; fi; }   # tempos de palavras + voz gratuita, ~600 MB uma vez
```
Precisa de ffmpeg, Node e Python 3.9+; para a voz e o alinhamento, Python 3.10 a 3.13. No macOS/Linux, `./install.sh --voice` baixa os modelos de voz e alinhamento (cerca de 600 MB, uma única vez); se o `python3` nativo do macOS for 3.9, instale `brew install python@3.12`. Renderiza com WebGL no Chrome headless: cerca de 0,2 a 0,5 s por frame num Mac, alguns minutos por curto. Em máquinas sem GPU aproveitável, defina `GL=swiftshader` (muito mais lento).

### No Windows
`python3` costuma ser o atalho da Microsoft Store, e o venv fica em `Scripts\`. Use então (PowerShell):
```powershell
$KIT = (Resolve-Path "$SKILL_DIR\..\..\kit").Path
if (-not (Test-Path "$KIT\node_modules\playwright")) { powershell -ExecutionPolicy Bypass -File "$KIT\setup.ps1" }
if (-not (Test-Path "$KIT\.venv\Scripts\python.exe") -or -not (Test-Path "$KIT\models")) { powershell -ExecutionPolicy Bypass -File "$KIT\setup.ps1" -Voice }
$PY = "$KIT\.venv\Scripts\python.exe"
```
Se preferir começar pela pasta `kit` do repositório, rode `powershell -ExecutionPolicy Bypass -File .\kit\setup.ps1 -Voice`: o script instala o ffmpeg automaticamente com winget se ele estiver faltando; sem winget, instale o ffmpeg e o Python 3.10 a 3.13 manualmente (além do Node.js 18+).

Nos passos abaixo, use `python` (ou `py`) onde estiver escrito `python3`; para o passo 2, use
`Copy-Item -Recurse "$SKILL_DIR\engine" <project>; New-Item -ItemType Junction -Path <project>\node_modules -Target "$KIT\node_modules"`
(um junction não pede direitos de administrador, ao contrário de `ln -s`). Todo o resto (`node render.mjs`, `ffmpeg`) roda sem alteração. No passo 4, no Windows, use `"$PY" captions.py audio/vo.words.json` no lugar de `python3 captions.py audio/vo.words.json`.

## A engine
| Arquivo | O que faz |
|---|---|
| `src/shots.js` | **A edição.** `CAPTIONS` (`[start, text, end?]`), `FADES` (escurecimentos até o preto), `DURATION`, uma função por plano e a lista `SHOTS` (`{start, end, build}`). O `build({makeStage})` de um plano retorna `{scene, camera, update(t)}`; `update` recebe o tempo dentro do plano e pode retornar `{dof, bloom, exposure}`. |
| `src/human.js` | `makeHuman(outfit)`: uma pessoa cartoon articulada (`'vest'`, `'chainmail'`, `'plate'`, `'knight'`, `'archer'`). `setPose({joint: [x, y, z]})` para `pelvis spine chest neck head lSh lEl lWr rSh rEl rWr lHip lKn lAn rHip rKn rAn` (+ `drop`), `setMouth(0..1)`, `lerpPose(a, b, t)`, `standArmor(kind)`. |
| `src/props.js` | `pistol`, `gunArm`, `bullet` (com morph de achatamento), `sword`, `shield`, `mace`, `arrow`, `bow`, `stand`, `glowSprite`, `sparks`, `streak`, `rippleOverlay` (a onda de força vermelha). |
| `src/anim.js` | keyframes `kf`, easings, `range`, `cam(fov)`, `place(camera, pos, look)`, `shake`, `ikArm` (IK de braço com 2 ossos para as mãos agarrarem objetos). |
| `src/textures.js`, `src/materials.js` | Riscos de aço, anéis de cota de malha, madeira, tecido e pele feitos em canvas, e os materiais construídos sobre eles. |
| `src/main.js` | Renderizador, céu, iluminação, profundidade de campo, bloom, correção de cor e `window.renderAt(t)`. |

## Passos
1. **Roteiro.** Use o roteiro do usuário ou crie um no formato: gancho "Se você...", "algumas pessoas acham...", virada no "Mas", exemplos que se acumulam, o mecanismo e uma conclusão que responde ao gancho. Cerca de 2,5 palavras por segundo (70 a 90 palavras para 30 s). Confira os fatos.
2. **Projeto.** Copie a engine para uma pasta nova (`<project>` ainda não pode existir) e linque os pacotes compartilhados:
   ```bash
   cp -R "$SKILL_DIR/engine" <project> && ln -s "$KIT/node_modules" <project>/node_modules
   ```
   Escreva o roteiro em `<project>/script.json` como uma lista de frases. Para a voz padrão em PT-BR, escreva em português; acentos são aceitos.
3. **Voz.** O melhor é a gravação do próprio usuário; converta com `ffmpeg -i <take> -ac 1 -ar 44100 <project>/audio/vo.wav`. Caso contrário, a partir da pasta do projeto, use a voz gratuita do Kokoro: `"$PY" "$SKILL_DIR/../stick-figure/engine/tools/tts_kokoro.py" [voice] [speed] [lang]` (padrão `pf_dora 1.0 pt-br`; outras vozes em PT-BR no kokoro v1.0: `pm_alex`, `pm_santa`; em inglês: `tts_kokoro.py am_michael 1.12 en-us`, também `af_heart`, `am_adam`, `bm_george`). O padrão também pode ser alterado por `KOKORO_VOICE`, `KOKORO_SPEED` e `KOKORO_LANG`. Isso grava `audio/vo_kokoro.wav`; copie para `audio/vo.wav`. Só para a prévia no navegador, salve também como `audio.m4a` (`main.js` reproduz esse arquivo).
4. **Legendas.** `"$PY" "$KIT/words.py" audio/vo.wav script.json` grava `audio/vo.words.json` (o nome da narração com `.words.json`). Depois `python3 captions.py audio/vo.words.json` imprime `CAPTIONS` e `DURATION` para colar por cima dos valores em `src/shots.js`. O alinhamento usa `faster-whisper` multilíngue via `kit/ptbr_asr.py` (`language="pt"`, `word_timestamps=True`), com `ASR_MODEL` (`base`), `ASR_LANG` (`pt`) e `ASR_COMPUTE_TYPE` (`int8`); `kit/words.py` aceita texto acentuado em UTF-8. Defina `FADES` em torno do corte do "Mas" (no exemplo, escurece em 6,2 s), ou use `[]`.
5. **Planos.** Planeje um plano a cada 2 a 4 s (8 a 10 para 30 s, 3 para 10 s), cortando nos tempos das legendas, com o plano do mecanismo mais longo. Escreva uma função por plano copiando o exemplo mais próximo, troque adereços, poses e câmera, e liste-os em `SHOTS` com início e fim (apague as funções de exemplo que não usar).
   - `update(t)` deve depender só de `t`: uma renderização pode começar no meio de um plano. O plano 7 do exemplo guarda estado entre frames e precisa de gambiarra, então não copie esse padrão.
   - Auxiliares úteis em `shots.js`: `standPose`, `STAND`, `handsOnHips`, `surfaceHit` (onde um projétil encontra uma malha). Em `props.js`: `box`, `shadow`. `rippleOverlay` precisa de uma malha para apoiar; para alvos feitos de várias partes, dê a eles um disco invisível (com sombras desligadas).
   - Novos adereços entram em `props.js` como funções pequenas que retornam um `THREE.Group`. `sparks` são pontos luminosos, então lascas ou poeira precisam de malhas próprias.
   - Em 9:16 o quadro é estreito (cerca de 19° de largura com fov 34). Para manter um projétil em tela, acompanhe-o por trás.
   - Mantenha rostos e adereços-chave fora da faixa das legendas (y cerca de 950 a 1030 de 1280) e longe das bordas do quadro.
6. **Stills.** A partir do projeto: `node render.mjs stills 1.5,6.8,14 stills`. Olhe todos os planos antes de renderizar tudo.
7. **Render.** `node render.mjs video silent.mp4 30` (cerca de 0,2 a 0,5 s por frame), depois adicione a voz, normalize o volume e escale para 1080x1920:
   ```bash
   ffmpeg -i silent.mp4 -i audio/vo.wav -map 0:v -map 1:a -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 17 -pix_fmt yuv420p -af "apad,loudnorm=I=-14:TP=-1.5" -c:a aac -b:a 192k -shortest <name>.mp4
   ```
8. **Entrega.** Passe o caminho do mp4.

Para prévia ao vivo, sirva a pasta do projeto (`python3 -m http.server 8000`) e abra `index.html` (clique para tocar com `audio.m4a`), ou `index.html?t=14.5` para ver um único frame.

## Estilo
- Céu azul claro de estúdio, luz suave de dia, metal que parece metal. As pessoas cartoon são formas simples com rostos grandes e expressivos; mantenha a proporção com os adereços.
- Câmera lenta no impacto, breve tremor de câmera, faíscas, bloom nos pontos quentes. A onda vermelha mostra a força se propagando.
- Cortes rápidos nos tempos das legendas; um único escurecimento até o preto na virada do "Mas". Legendas brancas, em negrito, de 1 a 3 palavras.

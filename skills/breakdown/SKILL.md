---
name: breakdown
description: Cria uma animação 3D em vista explodida para um reel, com títulos e legendas em português do Brasil. Um celular flutua sobre um fundo escuro de estúdio e se separa camada por camada (vidro frontal, tela, moldura, placa e bateria, traseira), e cada peça recebe uma linha guia fina e um rótulo. Use quando o usuário executar /breakdown ou pedir uma vista explodida, uma abertura "o que tem dentro" ou uma decomposição 3D rotulada de um dispositivo.
---

# /breakdown

```
┌──────────────────────┐
│ CELULAR / VISTA EXPLODIDA │  cabeçalho monoespaçado
│   ▱▱▱▱▱▱ ──── 01 Vidro frontal
│   ▱ 9:41 ▱ ── 02 Tela OLED
│   ▱▱▱▱▱▱ ──── 03 Moldura │  as camadas se separam, o celular gira devagar
│   ▱▱▱▱▱▱ ──── 04 Placa   │  linhas guia saem até os rótulos
│   ▱▱▱▱▱▱ ──── 05 Bateria
│   ▱▱▱▱▱▱ ──── 06 Traseira│
└──────────────────────┘
```

## Primeiro uso
A pasta desta skill é o "Base directory" que o Claude Code mostra ao carregá-la.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -s "$KIT/node_modules/three/build/three.module.js" ] || bash "$KIT/setup.sh"
```
No Windows, execute a instalação com `powershell -ExecutionPolicy Bypass -File ...\kit\setup.ps1`; em sistemas Unix, use `./install.sh`. Precisa de ffmpeg e Node. A renderização usa WebGL no Chrome headless.

## Passos
1. **Rótulos.** Pergunte para que serve a decomposição. O modelo é um celular, então os rótulos são a leitura do usuário sobre suas seis camadas, de cima para baixo: o vidro de proteção, o display, a moldura, a placa lógica, a bateria e a traseira. Podem ser literais ("Bateria / 3.582 mAh") ou uma piada ("Bateria / nunca chega").
2. **Spec.** Escreva `<name>.breakdown.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Uma renderização 3D leva cerca de 1,5 minuto, quase todo em HyperFrames esperando o WebGL (um aviso `sub_timeline_readiness_timeout` é normal). Rode primeiro com `--snap 3.8` para conferir os rótulos.
4. **Confira** a folha: todo rótulo fica à direita do celular e dentro da moldura vermelha, e os números vão de 01 a 06 de cima para baixo.
5. **Entregue** o caminho do mp4.

## Spec
```json
{
  "title": "Celular", "subtitle": "Vista explodida",
  "labels": [["Vidro frontal", "temperado · 0,6 mm"], ["Tela OLED", "6,3 pol · 120 Hz"], ["Moldura titânio", "grau 5 · 7,8 mm"],
             ["Placa lógica", "chip 3 nm · 8 GB"], ["Bateria", "3.582 mAh"], ["Vidro traseiro", "fosco · anel de ímã"]],
  "time": "9:41", "date": "Sábado, 1º de novembro", "accent": "#F08A5D"
}
```
- **`labels`**: exatamente 6, da camada de cima para baixo, cada um `["Nome", "nota curta"]`. Nomes até ~16 caracteres, notas até ~22. `["", ""]` oculta um rótulo. Os números são acrescentados em ordem na tela.
- **`title`** / **`subtitle`**: o cabeçalho, mostrado em maiúsculas.
- **`time`** / **`date`**: o que aparece na tela de bloqueio.
- **`accent`**: números dos rótulos, pontos das linhas guia e a faixa da bateria (hex).
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

## Outro objeto
A spec muda palavras, não formas. Para outro objeto plano e em camadas (um tablet, a tampa de um notebook, uma carteira de cartões, um smartwatch), copie `"$SKILL_DIR/template.html"` ao lado da spec e adicione `"template": "template.html"` à spec. Na cópia:
- `PW`, `PL`, `PR` definem o contorno (largura, comprimento, raio de canto). `slab(w, l, r, thickness, material)` cria uma camada arredondada, e `tex(w, h, draw)` pinta uma textura de canvas nela (veja a bateria e a tela).
- Cada `part(y)` é uma camada; `y` é a altura em que ela flutua quando explodida. `Y0` guarda as alturas montadas, e `ORDER` define qual camada sai primeiro.
- `ANCHORS` indica onde começa a linha guia de cada rótulo: `[índice da peça, [x, y, z] nessa peça]`.
Confira com `--snap 1.0,3.8` após cada mudança: montado em 1.0, explodido e rotulado em 3.8.

## Gosto
- No máximo seis rótulos, curtos e diretos. As notas são fatos ou uma piada seca, nunca slogans.
- Mantenha o fundo escuro e a coluna de rótulos à direita; o texto fica longe do celular.

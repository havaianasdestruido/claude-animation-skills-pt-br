---
name: minecraft
description: Cria uma animação voxel em blocos no estilo Minecraft para um reel, com legendas em português do Brasil. Uma cabana se constrói bloco a bloco numa colina gramada, cerca de 165 blocos caem com quique, depois a chaminé encaixa com uma nuvem de poeira, as janelas acendem quentes, sobe fumaça e uma palavra grande em fonte pixel aparece. Texturas procedurais 16x16, árvores em blocos e nuvens planas em blocos, renderizadas com three.js. Use quando o usuário executar /minecraft ou pedir uma animação no estilo Minecraft, voxel ou em blocos, ou um visual de construção bloco a bloco.
---

# /minecraft

```
┌──────────────────────┐
│ ▀▀▀  ▀▀▀▀   ▀▀       │  nuvens planas em blocos
│      casa.           │  legenda em fonte pixel (a segunda encaixa com força)
│        ▄█▄  ▓        │  a chaminé cai por último, saem pufs de fumaça
│      ▄█████▄         │  telhado escalonado, paredes de tábuas, cantos de tronco
│ ▓▓   █ ▣ ▣ █   ▓▓    │  as janelas acendem quentes
│ ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒   │  colina de grama em degraus, flores, árvores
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
1. **Palavras.** Uma frase curta de construção e uma palavra de payoff ("bloco a bloco" / "casa."). Minúsculas funcionam melhor na fonte pixel.
2. **Spec.** Escreva `<name>.minecraft.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 1,5 minuto (WebGL no Chrome headless). Adicione `--snap 2.9` para um PNG rápido.
4. **Confira** a folha: a casa fica dentro da moldura vermelha e os últimos quadros mostram as janelas acesas e a fumaça.
5. **Entregue** o caminho do mp4.

## Spec
```json
{"lines": ["bloco a bloco", "casa."]}
```
- **`lines`**: a primeira cai letra por letra a partir de 0,3 s e sai em fade em 2,6 s. A segunda encaixa com força junto com a chaminé em 2,7 s. Mantenha a primeira abaixo de ~17 caracteres e a segunda abaixo de ~9.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

## Fazer outra construção
A cabana é uma lista de blocos, cada um com seu instante de queda. Para construir outra coisa (uma torre, um portal, um navio), copie `template.html` ao lado da spec, defina `"template": "my-build.html"` e mude a lista de blocos: mantenha a ordem fundação, paredes, telhado, último bloco, e mantenha a posição e a escala de cada bloco como função apenas do tempo, para que o vídeo possa ser renderizado a partir de qualquer quadro.

## Gosto
- Uma construção satisfatória com um payoff, não um mundo inteiro.
- Toda textura é desenhada em código num canvas 16x16 com filtragem nearest-neighbour. Não use texturas, logos ou personagens da Mojang.
- Nomeado a partir do visual de Minecraft; sem afiliação com Mojang ou Microsoft.

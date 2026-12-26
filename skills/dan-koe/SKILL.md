---
name: dan-koe
description: Cria arte minimalista em preto e branco no estilo Dan Koe para um reel, com legendas em português do Brasil. Um ponto branco sobre preto puro cresce até virar uma árvore de linhas finíssimas que se bifurca a cada passo; as pontas acendem, um anel de pulso e faíscas disparam, e uma frase curta em minúsculas troca por uma segunda. Use quando o usuário executar /dan-koe ou pedir visuais no estilo Dan Koe, motion graphics calmos em preto e branco sobre escolhas, hábitos ou efeito composto, ou arte de linhas com um ponto em movimento.
---

# /dan-koe

```
┌──────────────────────┐
│    uma escolha.      │  uma linha em minúsculas (troca pela segunda no payoff)
│    . :.:.:.:.:. .    │  as pontas acendem, faíscas saem da copa
│   \/\/\/\/\/\/\/   │
│      \/ \/ \/       │  linhas finas que se dividem em duas a cada passo
│        \  /         │
│         |   (  )     │  um ponto na raiz, um anel de pulso no fim
└──────────────────────┘
```

## Primeiro uso
A pasta desta skill é o "Base directory" que o Claude Code mostra ao carregá-la.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -s "$KIT/vendor/gsap.min.js" ] || bash "$KIT/setup.sh"
```
No Windows, execute a instalação com `powershell -ExecutionPolicy Bypass -File ...\kit\setup.ps1`; em sistemas Unix, use `./install.sh`. Precisa de ffmpeg e Node.

## Passos
1. **Palavras.** Divida a ideia em uma preparação e uma virada ("uma escolha." / "depois a próxima."). Cada linha com menos de ~30 caracteres, em minúsculas, terminando com ponto. Uma linha só também funciona.
2. **Spec.** Escreva `<name>.dankoe.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 10 segundos. Adicione `--snap 2.6` para um PNG rápido.
4. **Confira** a folha: o texto cabe em uma linha, a árvore fica dentro da moldura vermelha e os últimos quadros mostram as pontas acesas.
5. **Entregue** o caminho do mp4.

## Spec
```json
{"lines": ["uma escolha.", "depois a próxima."], "depth": 9, "seed": 5, "light": false}
```
- **`lines`**: 1 ou 2 linhas. A segunda aparece quando as últimas pontas chegam.
- **`depth`**: de 6 a 10 níveis de ramificação. 9 gera 256 pontas e um vídeo de 4 s; cada nível soma ou tira 0,25 s.
- **`seed`**: qualquer número inteiro. Muda o formato da árvore, não o tamanho.
- **`light`**: linhas pretas sobre fundo branco.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

## Gosto
- Calmo e simples. Minúsculas, sem emojis, sem negrito, sem pontos de exclamação.
- A ideia deve ser sobre uma coisa que se multiplica (escolhas, hábitos, efeito composto), porque a imagem é um ponto que vira uma árvore.
- Para outro motivo, copie `template.html` e mude as formas, ou use `/minimalistic-graphics` para os degraus. Mantenha as regras: preto puro, traços brancos finíssimos, pontos brancos sólidos, uma linha de texto.
- Nomeado a partir do estilo dos vídeos de Dan Koe; sem afiliação com ele.

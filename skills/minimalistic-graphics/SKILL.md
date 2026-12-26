---
name: minimalistic-graphics
description: Cria uma animação minimalista de traços em preto e branco para um reel, com legendas em português do Brasil. Degraus contornados por linhas finas sobem um a um, um ponto branco salta de degrau em degraus, e no topo uma órbita se desenha ao redor dele enquanto uma segunda frase curta entra. Uma única linha calma em minúsculas no topo. Use quando o usuário executar /minimalistic-graphics ou pedir motion graphics simples em preto e branco, um visual calmo de autodesenvolvimento ou arte de linhas com um ponto em movimento.
---

# /minimalistic-graphics

```
┌──────────────────────┐
│ cada passo parece    │  uma linha em minúsculas (troca pela segunda no topo)
│ pequeno.       (•)   │  órbita + anel + faíscas ao redor do ponto
│              ┌──┐    │
│         ┌──┐ │  │    │  degraus de linha fina sobem, o ponto salta por eles
│    ┌──┐ │  │ │  │    │
│ ┌──┐  │ │  │ │  │    │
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
1. **Palavras.** Divida a ideia do usuário em duas frases curtas: uma preparação e uma virada ("cada passo parece pequeno." / "até você olhar para trás."). Cada linha com menos de ~30 caracteres, em minúsculas, terminando com ponto. Uma linha só também funciona.
2. **Spec.** Escreva `<name>.minimal.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 10 segundos. Adicione `--snap 2.4` para um PNG rápido.
4. **Confira** a folha: o texto cabe em uma linha e os últimos quadros mostram a órbita ao redor do ponto.
5. **Entregue** o caminho do mp4.

## Spec
```json
{"lines": ["cada passo parece pequeno.", "até você olhar para trás."], "steps": 5, "light": false}
```
- **`lines`**: 1 ou 2 linhas. A segunda aparece quando o ponto chega ao topo.
- **`steps`**: de 3 a 7. Mais degraus fazem os saltos mais rápidos e o vídeo um pouco mais longo (3,8 s com 5 degraus).
- **`light`**: linhas pretas sobre fundo branco.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

## Gosto
- Calmo e simples. Minúsculas, sem emojis, sem negrito, sem pontos de exclamação.
- A ideia deve ser sobre progresso constante (hábitos, efeito composto, paciência), porque a imagem é um ponto subindo degraus.
- Para outro motivo (um labirinto, uma linha que vagueia, um círculo que se preenche), copie `template.html` e mude as formas. Mantenha as regras: preto puro, traços brancos finíssimos, um ponto branco sólido, uma linha de texto.

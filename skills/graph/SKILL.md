---
name: graph
description: Cria uma animação minimalista de gráfico de linha para um reel, com rótulo e números em português do Brasil. Uma linha preta suave se desenha sozinha sobre fundo branco (ou branca sobre preto) enquanto um número grande conta junto com a ponta da linha e para no valor final. Use quando o usuário executar /graph ou pedir um gráfico de crescimento, uma animação de número "de 0 a 100 mil" ou um dado animado.
---

# /graph

```
┌──────────────────────┐
│ Seguidores           │  rótulo simples
│ 100.000              │  conta junto com a ponta da linha
│                  •   │
│                 /    │  linha suave se desenha sozinha
│            ___/      │
│ ______----           │
│ Jan Fev ... Set      │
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
1. **Números.** Peça os números reais ao usuário (ou o print dele). Um valor por ponto, do mais antigo ao mais recente. Nunca invente dados; se derem só o início e o fim, peça os pontos intermediários ou avise que a curva é ilustrativa.
2. **Spec.** Escreva `<name>.graph.json` (abaixo) na pasta do usuário.
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 10 segundos. Adicione `--snap 3.5` para um PNG rápido em vez de vídeo.
4. **Confira** `<name>.graph.sheet.jpg`: o número cabe em uma linha e o último quadro mostra o valor final.
5. **Entregue** o caminho do mp4.

## Spec
```json
{
  "label": "Seguidores",
  "values": [1.2, 2.1, 3.4, 5, 9, 24, 51, 78, 100],
  "labels": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set"],
  "final": 100000,
  "prefix": "", "suffix": "", "decimals": 0,
  "dark": false
}
```
- **`values`**: 2 ou mais números, maiores ou iguais a 0. O maior encosta na linha de grade de cima.
- **`labels`** (opcional): um por valor, mostrados abaixo do eixo. Com mais de 12, mostra um sim, um não.
- **`final`** (opcional): o número em que a contagem termina. A contagem é o valor sob a ponta multiplicado por `final / último valor`, então você pode passar `values` em milhares e `final` cheio. Sem esse campo, conta na unidade de `values`.
- **`prefix`**, **`suffix`**, **`decimals`**: `"R$"`, `"%"`, `" kg"` etc. O número encolhe sozinho se ficar longo.
- **`dark`**: linha branca sobre fundo preto.
- **`hold`** (opcional): segundos extras segurando o último quadro. **`out`** (opcional): caminho de saída.

## Gosto
- Um número, uma linha. O rótulo é um substantivo simples ("Seguidores", "Receita mensal"), não um slogan.
- Sem chamadas, sem selos de "crescimento 83x" e sem palavras de marketing no gráfico.
- Valores que crescem no fim (devagar, depois íngreme) fazem a melhor curva, mas mostre o formato real dos dados.

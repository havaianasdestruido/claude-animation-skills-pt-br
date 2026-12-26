---
name: map-route
description: Cria uma animação de mapa 3D para um reel, com cartão de destino e tempo estimado em português do Brasil. Uma cidade branca e limpa com parques e um rio, uma rota colorida que se desenha do ponto de partida ao destino enquanto a câmera acompanha, um pino vermelho que cai com quique, um cartão de ETA que retrocede e um cartão de destino. Use quando o usuário executar /map-route ou pedir uma rota animada, um mapa "de A até B", uma animação de trajeto ou de deslocamento.
---

# /map-route

```
┌──────────────────────┐
│ [▲ 9 min]            │  cartão de ETA retrocede e depois mostra "Chegou"
│      ┌Academia Ferro┐ │  cartão de destino depois que o pino cai
│  ▒▒   ▒▒   📍  ▒▒    │  blocos 3D brancos, parques, um rio
│  ▒▒ ━━━━━━━┛   ▒▒    │  a rota se desenha, a câmera acompanha
│  ▒▒ ┃  ▒▒      ▒▒    │  e afasta no final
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
1. **Trajeto.** Peça ao usuário o nome do destino, os minutos e a distância ("casa até a academia, 2,8 km, 9 min"). Se derem só minutos ou só distância, estime o outro (a pé cerca de 12 min por km, de bicicleta cerca de 4, de carro na cidade cerca de 2) e avise.
2. **Spec.** Escreva `<name>.map.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Uma renderização 3D leva cerca de 1,5 minuto, quase todo em HyperFrames esperando o WebGL (um aviso `sub_timeline_readiness_timeout` é normal). Adicione `--snap 3.8` para conferir o último quadro primeiro.
4. **Confira** a folha: o cartão de destino cabe inteiro na tela e os rótulos das ruas não encostam no cartão de ETA.
5. **Entregue** o caminho do mp4.

## Spec
```json
{
  "destination": "Academia Ferro", "minutes": 9, "distance": 2.8, "unit": "km",
  "places": ["Cais Norte", "Jardim Botânico", "Mercado Central", "Parque dos Ulmeiros", "Canal"],
  "accent": "#2f7cf6", "seed": 7
}
```
- **`destination`**, **`minutes`**, **`distance`**: obrigatórios. **`unit`**: `"km"` ou `"mi"`.
- **`places`**: 5 rótulos cinza pequenos em pontos fixos do mapa. Em ordem: perto do início, um parque à extrema esquerda, um quarteirão no meio do trajeto, um parque à extrema direita, o rio. Use nomes que combinem com a cidade do usuário, ou `""` para ocultar um. São decoração, não geografia real.
- **`accent`**: a rota, o ponto em movimento e o ícone do ETA (hex). O pino continua vermelho.
- **`seed`**: outro número inteiro gera outra disposição de prédios e parques.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

## Mudar a rota
O formato da rota é fixo: para cima, direita, para cima, direita, terminando no pino. Para mudá-lo, copie `"$SKILL_DIR/template.html"` ao lado da spec, edite `WP` na cópia (pontos `[x, z]`; cada esquina deve estar sobre uma rua, que corre em múltiplos de 4; `x` de -36 a 36, `z` de -88 a 24, e o norte é `z` negativo) e adicione `"template": "template.html"` à spec. O alvo do afastamento final da câmera (`new THREE.Vector3(3, 0, -27)`) e os pontos dos rótulos (`LBL`) foram calibrados para a rota padrão, então mova-os junto e confira com `--snap`.

## Gosto
- Nomes curtos e que soem reais. O cartão de destino comporta cerca de 26 caracteres.
- Mantenha a calma: uma rota, um pino, sem setas ou chamadas extras.

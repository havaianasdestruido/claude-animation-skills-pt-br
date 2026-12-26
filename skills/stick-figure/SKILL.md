---
name: stick-figure
description: Cria um reel de explainer em animação de bonecos de palito feito por código (9:16, 30 a 45 s) a partir de uma pergunta ou tema. Um mundo cartoon colorido com traços grossos, bonecos de cabeça branca e expressiva, câmera em movimento constante, transições rápidas, legendas de 1 a 2 palavras, trilha leve e efeitos sonoros, tudo gerado em código e sincronizado palavra por palavra com a narração. Use quando o usuário executar /stick-figure ou pedir um explainer em desenho animado com bonecos de palito ou no formato "e se...".
---

# /stick-figure

```
┌──────────────────────┐
│   ☀      ☁           │  céu claro, mar e adereços desenhados por código
│      ◯   ◯           │  bonecos de palito com cabeças brancas grandes e rostos expressivos
│     /|\ /|\          │
│     / \ / \  🛢       │  legendas de 1-2 palavras, minúsculas, a ~70% da altura
│     eye patch        │
└──────────────────────┘
```

Acompanha um exemplo pronto: `engine/template` é um reel finalizado de 37 s em português, "E se os tapa-olhos dos piratas não tivessem nada a ver com olhos perdidos?", já alinhado com a voz padrão em PT-BR. Para narrar em inglês, rode `tts_kokoro.py am_michael 1.12 en-us` e ajuste `script.json`.

## Primeiro uso
A pasta deste skill é o "Base directory" que o Claude Code mostra ao carregá-lo.
```bash
SKILL_DIR="<base directory of this skill>"
ENGINE="$SKILL_DIR/engine"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
PY="$KIT/.venv/bin/python"; [ -x "$PY" ] || PY="$KIT/.venv/Scripts/python.exe"
[ -x "$PY" ] && [ -d "$KIT/models" ] || { if [ -x "$KIT/.venv/Scripts/python.exe" ]; then powershell -ExecutionPolicy Bypass -File "$KIT/setup.ps1" -Voice; else bash "$KIT/setup.sh" --voice; fi; }   # ~600 MB de modelos de voz e alinhamento, uma vez
export NODE_PATH="$KIT/node_modules"
```
Precisa de ffmpeg, Node e Python 3.9+; para a voz e o alinhamento, Python 3.10 a 3.13. No macOS/Linux, `./install.sh --voice` (ou o comando acima) baixa os modelos de voz e alinhamento — cerca de 600 MB, uma única vez. Se o `python3` do macOS for 3.9, instale `brew install python@3.12`; o setup encontra a versão nova. Para ver o exemplo: `cp -r "$ENGINE/template" ~/reels/pirate && bash "$ENGINE/make.sh" ~/reels/pirate`.

### No Windows (PowerShell)
```powershell
powershell -ExecutionPolicy Bypass -File .\kit\setup.ps1 -Voice
```
O `setup.ps1` instala o ffmpeg com winget se ele estiver faltando; sem winget, instale o ffmpeg e o Python 3.10 a 3.13 manualmente (além do Node.js 18+). Depois, aponte `$KIT` para a pasta `kit` do repositório e use `$PY = "$KIT\.venv\Scripts\python.exe"` no lugar de `$KIT/.venv/bin/python`.

## Como tudo se encaixa
Um reel é uma pasta:
- `script.json`: a narração, uma frase por entrada. Aceita acentos em UTF-8.
- `captions.json`: substituições opcionais de texto nas legendas (`{"vinte e cinco": "25"}`).
- `web/shots.js`: a lista de planos. Cada plano é `SHOTS.push({start, end, tr, draw(ctx, lt, t)})` em segundos da narração; `lt` é o tempo dentro do plano, `tr` é a transição de saída (`'whip'` ou `'cut'`).
- `web/lib.js` (easing, keyframes `kf`, formas, texto), `web/chars.js` (o esqueleto `drawStick`, chapéus, rostos, IK dos braços, o tapa-olho), `web/env.js` (céu, nuvens, mar, navios, convés, barris, canhão, lanterna, porão), `web/main.js` (desfoque do whip, vinheta, grão, legendas). Adicione novos adereços em `env.js` ou num novo `env2.js` (liste-o em `web/index.html`).
- `audio.py`: música e efeitos sonoros, todos sintetizados por código e posicionados em segundos da narração.

`make.sh` gera a voz, alinha cada palavra (`audio/words_new.json`), mistura o som, renderiza os planos em paralelo e grava `<folder>/<folder name>.mp4`.

**Sincronização:** `audio/words_ref.json` é a voz em relação à qual os planos foram marcados. Quando a voz muda mas o texto não, `make.sh` adapta os planos à nova gravação, sem precisar editar nada. Se o roteiro mudar, apague `audio/words_ref.json` (a próxima gravação vira a referência) e remarque `shots.js`.

## Passos
1. **Roteiro.** Cerca de 110 a 120 palavras para 38 a 40 segundos, uma ideia por frase: gancho de "e se...", a crença comum, uma virada no "Mas", exemplos que se acumulam, um plano que mostre o mecanismo e uma conclusão que responda ao gancho. Mostre ao usuário antes de animar.
2. **Fatos.** Confira cada afirmação com fontes. Suavize teorias ("os cientistas acham").
3. **Pasta.** `cp -r "$ENGINE/template" <reel>`, depois esvazie `audio/` e substitua `script.json` (e `captions.json`). Escreva o roteiro em português para usar a voz padrão em PT-BR; acentos são aceitos.
4. **Voz.** Na pasta do reel: `"$PY" "$ENGINE/tools/tts_kokoro.py"` (gratuita; padrão `pf_dora`, `lang="pt-br"`, velocidade `1.0`) ou a gravação do próprio usuário, ou ElevenLabs com `ELEVENLABS_API_KEY` (`"$PY" "$ENGINE/tools/tts_elevenlabs.py" audio/vo_el.mp3`). O `tts_kokoro.py` aceita `[voice] [speed] [lang]`; outras vozes em PT-BR no kokoro v1.0 são `pm_alex` e `pm_santa`, e para inglês há `tts_kokoro.py am_michael 1.12 en-us`. Também é possível definir `KOKORO_VOICE`, `KOKORO_SPEED` e `KOKORO_LANG` no ambiente. Coloque a gravação em `audio/vo.wav`, rode `"$PY" "$ENGINE/tools/align.py" audio/vo.wav` e leia os tempos das palavras em `audio/words_new.json`. O alinhamento usa `faster-whisper` multilíngue via `kit/ptbr_asr.py` (`language="pt"`, `word_timestamps=True`), configurável por `ASR_MODEL` (`base`), `ASR_LANG` (`pt`) e `ASR_COMPUTE_TYPE` (`int8`); `align.py` e `kit/words.py` aceitam texto português acentuado e ignoram acentos ao casar as palavras com o áudio.
5. **Planos.** Reescreva `web/shots.js`: cerca de 10 a 12 cenários, a maioria de 2 a 4 s, com o plano do mecanismo mais longo. Cada ideia nova ganha um cenário novo. Comece o gancho em ação no primeiro frame. Mantenha rostos e adereços-chave fora da faixa das legendas (y cerca de 1250 a 1420) e dentro da área segura do Instagram (x 100 a 980, y 220 a 1500).
6. **Stills.** A partir da pasta: `node "$ENGINE/tools/render.js" stills 1.5,4.2,9.0` grava em `stills/`. Olhe os momentos mais cheios e corrija-os antes de renderizar tudo.
7. **Som.** Ajuste os cues em `audio.py` usando os tempos das palavras.
8. **Build.** `bash "$ENGINE/make.sh" <reel>` (mantém `audio/vo.wav`; passe `kokoro`, `elevenlabs` ou um arquivo para substituí-la). Use `WORKERS=8` em máquinas com mais núcleos. `AUDIO_ONLY=1` remixa o som sem renderizar de novo.
9. **Entrega.** Passe `<reel>/<name>.mp4`.

## Estilo
- Legendas: Poppins Bold, brancas com contorno escuro, 1 a 2 palavras, minúsculas, sem pontuação (`capText()` em `main.js` faz isso; letras acentuadas, dígitos e `%` ficam). Nenhum travessão em tela.
- Paleta viva e saturada, contornos de tinta (`#221c22`), sombras de contato suaves, aproximações lentas com leve tremor de mão, transições whip com desfoque de movimento. Um impacto é um estouro, um tremor e um flash.
- Os efeitos sonoros ficam abaixo da voz (ganho cerca de 0.38). A trilha é um dedilhado discreto, abaixado sob a voz, nunca um loop alto no início.

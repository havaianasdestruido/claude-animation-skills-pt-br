---
name: low-poly
description: Cria uma animação 3D low-poly era PS1/N64 para um reel, com legendas em português do Brasil, no estilo de "low poly shorts". Pixels grandes e grosseiros, vértices oscilantes, dithering, iluminação quente e plana e legendas amarelas pequenas com contorno preto fino. A cena embutida é uma plataforma de trem: um cachorro sentado espera, o trem freia e parte, e ele continua lá na neve. Use quando o usuário executar /low-poly ou pedir uma animação low-poly, estilo PS1, 3D retrô ou "low poly shorts".
---

# /low-poly

```
┌──────────────────────┐
│  [ SHIBUYA ]         │  placa da estação em fonte pixel (nomes seus)
│  <EBISU  HARAJUKU>   │
│        ▟▙            │  um cachorro creme low-poly, sentado
│ ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬   │  faixa tátil amarela
│  por quase 10 anos   │  legenda amarela pequena, contorno preto fino
│ ═╪══╪══╪══╪══╪══╪═   │  o trem passa por aqui; neve depois dele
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
1. **Palavras.** Duas legendas: a preparação enquanto o cachorro espera e a virada depois que o trem vai embora ("ele esperava todo dia" / "por quase 10 anos"). Em minúsculas, sem ponto final, como as legendas do canal. Confira os fatos da história.
2. **Spec.** Escreva `<name>.lowpoly.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 1,5 minuto (WebGL no Chrome headless). Adicione `--snap 3.0` para um PNG rápido.
4. **Confira** a folha: o cachorro e as legendas ficam dentro da moldura vermelha.
5. **Entregue** o caminho do mp4.

## Spec
```json
{"lines": ["ele esperava todo dia", "por quase 10 anos"], "sign": "SHIBUYA", "prev": "EBISU", "next": "HARAJUKU", "snow": true}
```
- **`lines`**: a primeira aparece a partir de 0,3 s, a segunda a partir de 2,6 s, pouco antes de o trem sair de cena.
- **`sign`**, **`prev`**, **`next`**: a placa da estação e as estações vizinhas. Fonte pixel minúscula, então apenas letras, dígitos, espaços, pontos e hífens. Até 10 caracteres em tamanho grande, até 20 em tamanho pequeno.
- **`snow`**: depois que o trem passa, as pétalas viram neve caindo e um pouco de neve fica sobre o cachorro (passou o tempo). `false` mantém a primavera.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

Linha do tempo: o cachorro espera (0–1,2 s), o trem o esconde (1,2–2,67 s), ele reaparece (2,67 s) e vira a cabeça na direção da plataforma (3,45–3,95 s). Para um reel que mostra só parte do clipe, comece por volta de 2,75 s para abrir com o cachorro.

## Fazer outra cena
Copie `template.html` ao lado da spec, defina `"template": "my-scene.html"` e mude os modelos. Mantenha o que faz o estilo:
- Renderize a cena em 360x640 e exiba 3x com escala nearest-neighbour.
- Ajuste levemente os vértices no shader e faça dithering das cores.
- Desenhe as texturas em código a 16–64 px com filtragem nearest, e mantenha os modelos em poucas caixas, cones e cilindros.
- Use lente grande perto do assunto e uma legenda amarela pequena cerca de dois terços abaixo.

## Gosto
- Histórias verdadeiras, levemente melancólicas ou estranhas combinam: animais, história, fatos curiosos.
- Nomeado a partir do estilo dos vídeos de "low poly shorts"; sem afiliação com nenhum canal.

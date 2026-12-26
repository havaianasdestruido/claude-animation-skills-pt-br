---
name: kurzgesagt
description: Cria um quadro explicativo vetorial plano no estilo Kurzgesagt para um reel, com legendas em português do Brasil. Espaço azul-marinho profundo com estrelas cintilantes, planetas planos iluminados de um lado com uma meia-lua escura e halo suave, etiquetas arredondadas vibrantes e uma legenda branca na parte de baixo. A cena embutida empilha os sete planetas, em escala, entre a Terra e a Lua na maior distância. Use quando o usuário executar /kurzgesagt ou pedir uma animação no estilo Kurzgesagt, um quadro explicativo espacial ou científico em vetor plano, ou uma visualização de planetas em escala.
---

# /kurzgesagt

```
┌──────────────────────┐
│    [✓ Todos cabem]   │  uma etiqueta viva aparece no payoff
│      ◐ Terra         │
│    (  ◖◗  ) Júpiter  │  planetas planos, iluminados pela direita, halo
│  =(  ◖◗  )= Saturno  │  cada um entra pela lateral com sua etiqueta
│       ◐  Urano       │
│       ◐  Netuno      │
│ [folga]· Lua         │
│ Na maior distância, sim │  legenda branca, baixa e centralizada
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
1. **Palavras.** Até três legendas curtas: uma pergunta em duas partes e a resposta, que aparece quando o último planeta chega. Mantenha os fatos corretos (veja abaixo).
2. **Spec.** Escreva `<name>.kurz.json` (abaixo).
3. **Build.** Execute `python3 "$SKILL_DIR/build.py" <spec.json>`. Leva cerca de 10 segundos. Adicione `--snap 2.7` para um PNG rápido.
4. **Confira** a folha: as legendas cabem em uma linha e a etiqueta não cobre nenhum planeta.
5. **Entregue** o caminho do mp4.

## Spec
```json
{"lines": ["Todos os planetas cabem", "entre a Terra e a Lua?", "Na maior distância, sim."], "tag": "Todos cabem"}
```
- **`lines`**: de 1 a 3 legendas. Aparecem em 0,15 s, 1,3 s e 2,5 s (o payoff).
- **`tag`**: a pílula que surge no payoff, com menos de ~18 caracteres.
- **`hold`** (opcional): segundos extras no fim. **`out`** (opcional): caminho de saída.

## A cena e seus fatos
O template é uma cena resolvida em escala: do centro da Terra ao centro da Lua na maior distância (406.700 km), e os diâmetros dos sete planetas (de Mercúrio, 4.879 km, a Júpiter, 139.820 km; 380.010 km no total) empilhados no intervalo, sobrando cerca de 18.600 km. Na distância média da Lua eles não cabem exatamente de superfície a superfície, então mantenha "na maior distância" nas palavras.

Para outro assunto (tamanhos de estrelas, distância da ISS, luas de um planeta), copie `template.html` ao lado da spec, defina `"template": "my-scene.html"` e construa a nova cena no mesmo estilo:
- Fundo: gradiente vertical de aproximadamente `#140c3f` a `#0c0830`, névoa roxa suave, estrelas pequenas roxas e brancas e alguns brilhos de quatro pontas que cintilam.
- Corpos: cor base plana, manchas ou faixas mais escuras, lado noturno escuro à esquerda (uma única direção de luz para tudo) e halo desfocado.
- Etiquetas: pílulas arredondadas em cores vivas com Poppins 600 branca, e uma etiqueta principal no payoff.
- Movimento: os elementos caem ou deslizam com um pouco de exagero, um de cada vez, e o payoff chega com uma pequena pulsação.
- Texto: uma legenda branca por vez, baixa no quadro, em frases simples.

## Gosto
- Confira todo número. Visuais no estilo Kurzgesagt parecem autoritativos, então um dado errado é pior aqui do que em qualquer outro lugar.
- Uma ideia por quadro, sem parágrafos na tela.
- Nomeado a partir do estilo dos vídeos da Kurzgesagt; sem afiliação com eles. Não copie os personagens (os pássaros) nem as artes deles.

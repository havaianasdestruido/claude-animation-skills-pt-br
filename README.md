# Claude animation skills

Digite `/ps2 vovó corre mais que a polícia` no Claude Code e ganhe uma animação vertical pronta. Sem filmagens, sem editor de vídeo: tudo é renderizado no seu próprio computador.

![Todos os estilos, em loop: ps2, sims, roblox, anthropic, vox, low-poly, minecraft, zach-3d-films, kurzgesagt, dan-koe, stick-figure, map-route, breakdown, graph, minimalistic-graphics](docs/all-styles.gif)

## Os estilos

| Skill | O que faz | Experimente com |
|---|---|---|
| `/ps2` **novo** | Uma cena de jogo da era do PlayStation 2, com radar, estrelas de "procurado" e MISSION PASSED | `vovó corre mais que a polícia` |
| `/sims` **novo** | Um simulador de vida de 2004: casa em corte, cristal flutuante e barras de necessidades | `meu Sim tenta fazer torrada` |
| `/roblox` **novo** | Uma história em mundo de blocos, com legendas de uma palavra | `o chão é lava, na escola` |
| `/anthropic` **novo** | Um filme de lançamento contemplativo: um horizonte fixo enquanto mundos inteiros cortam ao redor dele | `todo horizonte que a humanidade cruzou` |
| `/vox` **novo** | Um explainer em colagem de papel: mapa pop-up, linha vermelha e marca-texto | `por que aviões evitam o Tibete` |
| `/low-poly` | 3D da era do PS1, com pixels grossos e bordas tremidas | `o cachorro que esperou 10 anos na estação` |
| `/minecraft` | Uma construção em voxel que se monta bloco por bloco | `construa uma cabaninha bloco por bloco` |
| `/zach-3d-films` | Um explainer 3D em desenho animado no estilo "e se...?", sincronizado com a sua narração (também `/zach-d-films`) | `armadura antiga poderia parar uma flecha?` |
| `/kurzgesagt` | Espaço em vetor plano, com planetas luminosos e etiquetas | `todos os planetas cabem entre a Terra e a Lua?` |
| `/dan-koe` | Traço preto e branco: um ponto se transforma em uma árvore | `uma escolha, e depois a próxima` |
| `/stick-figure` | Um explainer com bonecos de palito, música e efeitos sonoros | `por que piratas usavam tapa-olho?` |
| `/map-route` | Um mapa 3D de uma cidade com uma rota que se desenha sozinha | `de casa para a academia, 2,8 km` |
| `/breakdown` | Um celular que se abre em pedaços, com cada parte rotulada | `meu celular, cada peça rotulada` |
| `/graph` | Uma linha e um número grande que vai subindo | `de 0 a 100 mil seguidores em 9 meses` |
| `/minimalistic-graphics` | Degraus de traço fino e um ponto branco | `cada passo parece pequeno até você olhar para trás` |

## Instalação

Você precisa de **ffmpeg**, **Node.js 18+** e **Python**. Para os skills rápidos, Python 3.9+ é suficiente; para a voz e os tempos de palavras, é preciso **Python 3.10 a 3.13**.

### macOS e Linux

```bash
brew install ffmpeg node        # se você ainda não tiver
git clone https://github.com/havaianasdestruido/claude-animation-skills-pt-br.git ~/claude-animation-skills-pt-br
cd ~/claude-animation-skills-pt-br && ./install.sh
```

Depois abra o Claude Code em qualquer pasta e digite o nome de um skill com a sua ideia.

### Windows

```powershell
git clone https://github.com/havaianasdestruido/claude-animation-skills-pt-br.git
cd claude-animation-skills-pt-br
powershell -ExecutionPolicy Bypass -File .\kit\setup.ps1 -Voice
```

O `setup.ps1` instala o **ffmpeg** automaticamente com winget se ele não estiver no PATH; se o winget não estiver disponível, instale o **ffmpeg** e o **Python 3.10 a 3.13** manualmente (além do Node.js 18+).

- **Atualização:** `git pull && ./install.sh` (no Windows, rode `powershell -ExecutionPolicy Bypass -File .\kit\setup.ps1` de novo).
- **Voz:** `/stick-figure` e `/zach-3d-films` (e, por extensão, `/zach-d-films`) precisam de voz e tempos de palavras. Tudo roda no seu computador, sem chave de API. Por padrão, a narração é em português do Brasil com Kokoro `pf_dora` (`lang="pt-br"`, velocidade `1.0`), e o alinhamento palavra por palavra usa `faster-whisper` (`language="pt"`). Rode `./install.sh --voice` uma vez (cerca de 600 MB de modelos); no Windows, use `powershell -ExecutionPolicy Bypass -File .\kit\setup.ps1 -Voice`. A voz exige Python 3.10 a 3.13; o `python3` nativo do macOS é 3.9, então rode `brew install python@3.12` se não tiver nada mais novo — o setup encontra essa instalação sozinho.
- **Downloads lentos:** se o IPv6 travar na sua rede, o setup muda para IPv4 automaticamente. `ANIM_IPV4=1 ./install.sh` força o IPv4.
- **Como plugin:** rode `/plugin marketplace add havaianasdestruido/claude-animation-skills-pt-br` e depois `/plugin install animation-skills@claude-animation-skills`. Os nomes ganham um prefixo (`/animation-skills:graph`). O clone via git acima é o caminho testado de ponta a ponta.

## O que esperar

- **A maioria dos skills é rápida.** Você recebe um mp4 (1080x1920, 30 fps, sem som) e uma folha de contato com a área segura do Instagram marcada. Os 2D renderizam em cerca de 10 segundos; os 3D, em cerca de 1,5 a 2,5 minutos.
- **Os cinco novos vêm com um kit de peças:** pessoas, carros, cômodos, mundos e papel, listados em cada `SKILL.md`. Trocar as palavras é rápido. Para uma história própria, o Claude mantém o kit e escreve uma cena nova, então conte com algumas rodadas.
- **`/stick-figure` e `/zach-3d-films` são reels completos de explainer**, com roteiro, narração e legendas sincronizadas. Reserve uma sessão de trabalho, não um único comando.

<details>
<summary>Como é montado, e como criar o seu</summary>

```
skills/<name>/SKILL.md          o que o Claude segue: passos, especificação, regras de estilo
skills/<name>/build.py          spec.json -> template.html -> HyperFrames -> mp4   (todos os skills rápidos)
skills/<name>/template.html     a animação (GSAP, ou three.js nos 3D)
skills/stick-figure/engine/     engine em canvas, ferramentas de voz e tempo, make.sh e o reel do pirata como modelo
skills/zach-d-films/engine/     engine three.js (pessoas, adereços, efeitos, renderizador) e o curto da armadura como exemplo
kit/anim.py                     compartilhado: preenche o template, renderiza, snapshots, folha de contato
kit/words.py                    tempos de palavras da narração (faster-whisper, padrão PT-BR; aceita texto acentuado)
kit/ptbr_asr.py                 helper de ASR compartilhado: faster-whisper multilíngue, language="pt" e word_timestamps=True
kit/setup.sh                    configuração única (macOS/Linux)
kit/setup.ps1                   configuração única (Windows)
```

`kit/words.py` e `skills/stick-figure/engine/tools/align.py` leem arquivos UTF-8 com acentos (inclusive com BOM) e comparam as palavras sem diferenciar acentos. O reconhecimento passa por `kit/ptbr_asr.py`, configurável por `ASR_MODEL` (`base`), `ASR_LANG` (`pt`) e `ASR_COMPUTE_TYPE` (`int8`), no lugar do Parakeet/sherpa-onnx só em inglês do projeto original.

`install.sh` cria links de todos os skills em `~/.claude/skills/` e roda a configuração única. Para criar um skill rápido, copie uma pasta como `skills/graph`, altere `template.html` (que lê a especificação de `const SPEC = __SPEC__`) e o `DEFAULTS` em `build.py`, e rode `./install.sh` de novo.

</details>

## Complementos da comunidade

- [castfig](https://github.com/BarakBurger/castfig), de BarakBurger, dá ao `/stick-figure` mais de um tipo de corpo: físicos, roupas, cabelos, barbas, óculos, animais e pets, sobre o mesmo esqueleto. Ele carrega depois de `chars.js` e não altera mais nada. Acompanha também uma versão 3D para `/zach-d-films`.

## Créditos

- [HyperFrames](https://github.com/heygen-com/hyperframes), da HeyGen, renderiza os skills rápidos. [three.js](https://threejs.org) desenha o 3D, [GSAP](https://gsap.com) move a animação 2D e [Playwright](https://playwright.dev) roda o Chrome headless das engines. Tudo é instalado na configuração, não vem incluído aqui.
- A voz gratuita é [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) (padrão PT-BR: `pf_dora`), e os tempos de palavras vêm do [faster-whisper](https://github.com/SYSTRAN/faster-whisper), multilíngue e com `language="pt"` por padrão, que substitui o Parakeet via [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), restrito ao inglês no projeto original. Ambos são baixados na configuração.
- As fontes são Inter, Inter Tight, Poppins, JetBrains Mono, Montserrat, Pixelify Sans, Newsreader, Archivo Black e Lora, todas sob a SIL Open Font License 1.1 (veja os arquivos `OFL-*.txt` em `kit/fonts`).
- O mapa de `/vox` usa litorais de [Natural Earth](https://www.naturalearthdata.com) e relevo do ETOPO1 da NOAA, ambos em domínio público.
- Os skills recebem o nome dos estilos que produzem. Não têm vínculo nem endosso de Sony, Electronic Arts, Roblox Corporation, Anthropic, Vox Media, Mojang, Kurzgesagt ou Zack D. Films, e não incluem arquivos de jogo, logotipos ou filmagens deles.

Feito por [Artem Novitckii](https://novitckii.com). Licença MIT. Esta versão em português do Brasil é um fork do projeto original.

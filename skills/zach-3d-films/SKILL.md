---
name: zach-3d-films
description: Cria um curto de explainer 3D em desenho animado no estilo "e se...?" (9:16), inteiramente por código com three.js, no espírito dos vídeos de Zack D. Films. É o mesmo skill que /zach-d-films, sob o nome usado no reel. Pessoas, adereços e efeitos procedurais, impactos em câmera lenta, uma onda de força vermelha e legendas de 1 a 3 palavras sincronizadas com a narração. Use quando o usuário executar /zach-3d-films ou pedir um explainer 3D em desenho animado ou um curto do tipo "isso poderia parar aquilo?".
---

# /zach-3d-films

Este é o `/zach-d-films` sob outro nome: mesma engine, mesmo exemplo pronto (o curto da armadura, em que a flecha acerta a placa e o queixo do cara cai) e mesmos passos. Por isso, herda também a voz padrão em PT-BR (Kokoro `pf_dora`, `lang="pt-br"`, velocidade `1.0`) e o alinhamento de palavras com `faster-whisper` (`language="pt"`).

1. Aponte para a pasta real do skill:
   ```bash
   SKILL_DIR=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","zach-d-films")))' "<base directory of this skill>")
   ```
2. Leia `$SKILL_DIR/SKILL.md` e siga-o exatamente, usando esse `SKILL_DIR`.

Se `$SKILL_DIR/SKILL.md` não existir, o repositório foi copiado sem `skills/zach-d-films`. Instale o repositório inteiro (veja o README dele).

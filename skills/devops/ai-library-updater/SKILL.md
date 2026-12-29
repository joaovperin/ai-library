---
name: ai-library-updater
metadata:
  version: "1.0.0"
description: Atualizar ou sincronizar skills instaladas a partir do repositório joaovperin/ai-library. Use quando o usuário pedir para atualizar skills da AI Library, verificar novas versões disponíveis ou escolher entre atualizar todas, um tema específico ou uma skill individual.
---

# Atualizador de skills da AI Library

Atualize skills instaladas com segurança a partir da fonte oficial [joaovperin/ai-library](https://github.com/joaovperin/ai-library), preservando alterações locais e exibindo o resumo de cada versão pelo `CHANGELOG.md`.

## Fluxo de atualização

1. **Localizar e sincronizar o repositório de origem.**
   - Use o clone local informado pelo usuário ou localize o clone existente de `joaovperin/ai-library`. Se não houver clone local, peça autorização para clonar `https://github.com/joaovperin/ai-library.git` na branch `main` em um diretório escolhido ou temporário.
   - Verifique `git status -sb` no clone. Se a árvore estiver limpa na branch de origem, execute `git fetch origin` e `git pull --ff-only`. Se houver alterações locais não commitadas ou outra branch ativa, informe o estado e confirme com o usuário se deve usar o estado atual ou sincronizar antes. Nunca descarte alterações locais.
   - Critério de conclusão: caminho do clone e revisão Git atual confirmados.

2. **Identificar a ferramenta de destino e consultar versões.**
   - Identifique qual provedor do script `scripts/skills.py` corresponde à ferramenta ativa (`antigravity`, `codex`, `orca` ou `claude`). Se houver mais de uma ferramenta em uso ou dúvida sobre o destino, pergunte ao usuário em qual(is) provedor(es) atualizar.
   - Na raiz do repositório, execute:
     ```sh
     python scripts/skills.py themes
     python scripts/skills.py status <provider>
     ```
   - Critério de conclusão: lista de temas/tipos, versões instaladas e versões disponíveis no repositório obtidas.

3. **Perguntar o escopo da atualização.**
   - Sempre pergunte ao usuário qual escopo deseja atualizar (salvo quando o pedido inicial já definiu explicitamente o escopo):
     1. **Todas as skills** do catálogo (`--all`)
     2. **Somente de um tipo/tema específico** — apresente os temas retornados por `themes` (por exemplo: `devops`, `game-dev`) e pergunte qual tema atualizar (`--theme <tema>`)
     3. **Somente uma skill específica** — apresente as skills disponíveis com versão instalada vs. versão do repositório e pergunte qual atualizar
   - Quando houver skills ainda não instaladas no escopo escolhido, confirme se o usuário quer instalar também as novas skills ou atualizar apenas as já instaladas (`--installed-only`).
   - Critério de conclusão: escopo exato (todas, tema específico ou skill específica) e destino(s) confirmados pelo usuário.

4. **Revisar novidades e validar com o hook NVIDIA SkillSpector.**
   - Para cada skill elegível no escopo escolhido, leia `CHANGELOG.md` na pasta da skill e mostre de forma resumida: nome, tema, versão instalada → versão do repositório e o que mudou nas versões mais novas.
   - O gerenciador `scripts/skills.py` executa automaticamente o hook de segurança do **NVIDIA SkillSpector** (`scripts/skillspector_hook.py`, com `--no-llm`) em todas as skills pendentes antes de copiar ou substituir qualquer arquivo:
     - `APPROVE`: prossegue automaticamente.
     - `CAUTION`: pausa antes de modificar arquivos e exibe os achados; apresente os detalhes ao usuário e só reexecute com `--allow-caution` após confirmação explícita.
     - `REJECT` ou falha do scanner: bloqueia a instalação/atualização.
   - Se alguma cópia local estiver sem versão compatível ou for um vínculo simbólico, pare nesse item e peça revisão manual.

5. **Aplicar a atualização.**
   - Execute na raiz do repositório o comando correspondente ao escopo escolhido:
     - Todas as skills:
       ```sh
       python scripts/skills.py update <provider> --all
       ```
     - Somente um tema/tipo específico:
       ```sh
       python scripts/skills.py update <provider> --theme <tema>
       ```
     - Somente uma skill específica:
       ```sh
       python scripts/skills.py update <provider> <nome-da-skill>
       ```
   - Acrescente `--installed-only` se o usuário optou por atualizar apenas skills que já estavam instaladas.
   - O script mantém versões locais iguais ou superiores e cria backup automático antes de substituir versões antigas.

6. **Entregar relatório final.**
   - Informe para cada skill processada: nome, tema, resultado (`instalada`, `atualizada`, `mantida` ou `ignorada`), versão anterior → final, caminho de destino, caminho do backup (se gerado) e resumo das novidades.
   - Oriente o usuário a recarregar as skills ou iniciar uma nova sessão na ferramenta para ativar as versões atualizadas.

## Manutenção da skill

Mantenha a origem desta skill em `skills/devops/ai-library-updater` no repositório `joaovperin/ai-library`. Ao aprimorá-la, incremente `metadata.version`, registre um resumo curto em `CHANGELOG.md` e valide com `python scripts/skills.py check --base origin/main`.

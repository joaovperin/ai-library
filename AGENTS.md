# Instruções da AI Library

## Instalação e atualização de skills

Use `scripts/skills.py` (Python 3.10+, biblioteca padrão) a partir da raiz do repositório. Provedores suportados: `antigravity`, `codex`, `orca` e `claude`.

- Antes de instalar ou atualizar a partir de um clone existente, sincronize com o remoto (`git fetch origin` e `git pull --ff-only` quando a árvore estiver limpa; preserve alterações locais antes de sincronizar).
- Consulte temas e versões instaladas vs. catálogo:
  - `python scripts/skills.py themes`
  - `python scripts/skills.py list [--theme <tema>]`
  - `python scripts/skills.py status <provider> [--theme <tema>]`
- Instale ou atualize conforme o escopo escolhido:
  - Todas as skills: `python scripts/skills.py install <provider> --all` ou `python scripts/skills.py update <provider> --all`
  - Por tema/tipo: `python scripts/skills.py install <provider> --theme <tema>` ou `python scripts/skills.py update <provider> --theme <tema>`
  - Uma ou mais skills específicas: `python scripts/skills.py install <provider> <nome>` ou `python scripts/skills.py update <provider> <nome>`
  - Apenas skills já instaladas (sem instalar novas): adicione `--installed-only` ao comando `update`.
- **Hook de segurança pré-instalação/atualização ([NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector))**:
  - Todo `install` e `update` em `scripts/skills.py` executa automaticamente `scripts/skillspector_hook.py` (`skillspector scan <pasta> --no-llm --format json`) em todas as skills pendentes antes de modificar qualquer arquivo no destino.
  - Veredictos: `APPROVE` prossegue; `CAUTION` bloqueia até revisão manual e confirmação explícita via `--allow-caution`; `REJECT` ou erro/ausência do binário bloqueia sempre. Use `python scripts/skills.py inspect --all` (ou `--theme <tema>` / `<nome>`) para auditar sem instalar, e `--skip-security-check` apenas em testes isolados/ambientes sem `skillspector`.
- Comportamento de segurança de arquivos: o script compara `metadata.version`, mantém versões locais iguais ou superiores, cria backup automático antes de substituir uma versão anterior e interrompe para revisão manual se encontrar cópia local modificada sem versão ou vínculo simbólico.
- Para fluxos guiados por agente, use a skill `ai-library-updater` (`skills/devops/ai-library-updater/`), que pergunta ao usuário se deseja atualizar todas as skills, somente um tema específico ou somente uma skill.

## Manutenção, versionamento e changelog das skills

- O repositório `joaovperin/ai-library` é a fonte oficial das skills. Para melhorar uma cópia instalada, aplique a mudança aqui, incremente a versão, atualize o `CHANGELOG.md` e valide. Com autorização, faça push ou abra um pull request e confira o CI. Sincronize as instalações a partir da revisão aprovada no Git.
- Estrutura obrigatória por skill:
  - `skills/<tema>/<nome>/SKILL.md` com nome globalmente único em kebab-case (até 64 caracteres), `name`, `description` de uma linha e `metadata.version` como primeira chave de `metadata`, entre aspas duplas SemVer (`"X.Y.Z"`). Comece em `"1.0.0"`.
  - `skills/<tema>/<nome>/CHANGELOG.md` com histórico bem resumido por versão (`## X.Y.Z` seguido de itens `- ...`, sem pendências `TODO:`).
  - `skills/<tema>/<nome>/agents/openai.yaml` para os metadados de interface do Codex (mantenha as instruções comuns no `SKILL.md`).
- Toda alteração distribuída na pasta de uma skill exige:
  1. Incrementar `metadata.version` acima da versão publicada; e
  2. Registrar um resumo curto do que foi implementado nessa versão no `CHANGELOG.md` da skill.
- Use `python scripts/skills.py bump <nome> <patch|minor|major> --note "<resumo curto>"` (`patch` para ajustes, `minor` para funcionalidades compatíveis, `major` para mudanças incompatíveis). Um conjunto de alterações na mesma publicação recebe um único incremento. Mantenha a versão independente das demais skills.
- Ao incluir ou mover uma skill, atualize o catálogo e os links no `README.md` da raiz e em `skills/README.md`. Use exemplos portáveis, sem caminhos pessoais ou segredos.
- Antes de publicar ou abrir PR, revise a diff e execute:
  - `python scripts/skills.py check --base origin/main` (em repositório sem histórico, `python scripts/skills.py check`) — valida metadados, incremento de versão e entradas correspondentes no `CHANGELOG.md`.
  - `python -B -m unittest discover -s tests -v`
  - Teste instalações em um diretório temporário usando `--dest <diretorio-temporario>`.
- Não publique alterações (push, tag ou PR) sem autorização explícita do usuário.

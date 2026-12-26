<div align="center">

# 🧰 AI Library

**Uma biblioteca pessoal de recursos para trabalhar com IA**

[![Skills](https://github.com/joaovperin/ai-library/actions/workflows/skills.yml/badge.svg)](https://github.com/joaovperin/ai-library/actions/workflows/skills.yml)
[![Agent Skills](https://img.shields.io/badge/formato-Agent%20Skills-0F766E)](https://agentskills.io/specification)
[![SemVer](https://img.shields.io/badge/versões-SemVer-5755D9)](https://semver.org/lang/pt-BR/)

[Catálogo](#catalogo) · [Instalação](#instalacao) · [Atualizações](#atualizacoes) · [Criar uma skill](#criar)

</div>

A coleção começa com skills e poderá incluir agentes e servidores MCP. Cada skill ensina ao agente como executar uma tarefa recorrente. Por exemplo, ao preparar um aplicativo novo, você pode pedir que ele configure releases e atualizações automáticas sem repetir as decisões de distribuição em cada projeto.

O repositório organiza as skills por tema. Cada pasta contém as instruções em `SKILL.md`, sua própria versão e os arquivos auxiliares necessários. Você escolhe quais instalar.

<a id="catalogo"></a>
## 📚 Catálogo

| Tema | Skill | Quando usar |
| --- | --- | --- |
| DevOps | [`github-auto-updater`](skills/devops/github-auto-updater/SKILL.md) | Configurar releases no push da `main`, validar downloads e atualizar o aplicativo preservando os dados do usuário. |

A versão publicada fica em [`metadata.version`](skills/devops/github-auto-updater/SKILL.md). Para listar todas as versões do clone, use `python scripts/skills.py list`.

<a id="instalacao"></a>
## 🚀 Instalação

### Peça diretamente ao agente

Cole o pedido abaixo em uma sessão local com acesso ao GitHub e ao sistema de arquivos. O agente deve copiar a pasta inteira da skill, sem criar o nível `devops` no destino.

```text
Instale a skill github-auto-updater para meu usuário nesta ferramenta.
Use https://github.com/joaovperin/ai-library.git na branch main.
A pasta da skill é skills/devops/github-auto-updater.
Revise o conteúdo, confira a versão instalada e siga o README do repositório.
Preserve alterações locais e informe a versão instalada e o caminho final.
```

No Codex com o instalador de skills disponível, também é possível usar o link direto.

```text
$skill-installer https://github.com/joaovperin/ai-library/tree/main/skills/devops/github-auto-updater
```

### Pelo terminal

Use Git e Python 3.10 ou superior. Os exemplos usam `python`. Se necessário, substitua por `python3` ou `py -3`. O script usa apenas a biblioteca padrão.

```sh
git clone https://github.com/joaovperin/ai-library.git
cd ai-library
python scripts/skills.py list
```

Execute o comando do seu ambiente na raiz do clone. A instalação é global para seu usuário. O símbolo `~` representa a pasta pessoal.

#### Codex

```sh
python scripts/skills.py install codex github-auto-updater
```

O script usa `~/.agents/skills/`, diretório pessoal do [Codex](https://developers.openai.com/codex/skills/). Abra uma nova sessão e digite `$github-auto-updater`. O instalador nativo pode usar `$CODEX_HOME/skills/`. Escolha um método por instalação para evitar cópias duplicadas.

#### Google Antigravity

```sh
python scripts/skills.py install antigravity github-auto-updater
```

Usa `~/.gemini/config/skills/`. No CLI, execute `/skills reload`. No app, inicie uma nova conversa. Use `/github-auto-updater` ou peça a tarefa pelo nome. O [Antigravity](https://antigravity.google/docs/skills/) também pode descobrir a pasta compartilhada `~/.agents/skills/`. Confira se a skill já aparece antes de instalar outra cópia.

#### Orca com Codex local

```sh
python scripts/skills.py install orca github-auto-updater
```

Execute no terminal da conta Codex ativa no Orca. O script usa `$CODEX_HOME/skills/` quando a variável está definida e `~/.codex/skills/` nos demais casos. Abra uma nova conversa e peça `Use $github-auto-updater neste projeto`. Se a conta usa outro diretório de perfil, confira o destino impresso pelo script. Essas instruções cobrem o [Orca com o agente Codex](https://orca.dev/docs/agents/codex).

#### Claude Code

```sh
python scripts/skills.py install claude github-auto-updater
```

Usa `~/.claude/skills/` no perfil padrão do [Claude Code](https://code.claude.com/docs/en/skills). Consulte `/skills` e execute `/github-auto-updater`.

> [!TIP]
> Para instalar manualmente, copie a pasta [github-auto-updater](skills/devops/github-auto-updater) para o diretório da ferramenta. Verifique se o caminho termina em `github-auto-updater/SKILL.md`. Mantenha a subpasta `agents/` junto com o arquivo.

<a id="atualizacoes"></a>
## 🔄 Atualizar uma skill

No clone local, baixe as mudanças, confira a versão e repita a instalação. Troque `codex` por `orca`, `antigravity` ou `claude` conforme o destino original.

```sh
git pull --ff-only
python scripts/skills.py list
python scripts/skills.py install codex github-auto-updater
```

| Situação | Resultado |
| --- | --- |
| Primeira instalação | Copia somente a skill escolhida. |
| Versão local igual ou superior | Mantém os arquivos existentes. |
| Versão do repositório superior | Guarda um backup da pasta anterior e mostra seu caminho antes de concluir a troca. |
| Cópia antiga sem versão | Se o conteúdo do SKILL.md for idêntico fora do campo de versão, guarda um backup e atualiza. Se houver diferenças, interrompe para revisão manual. |

A atualização ocorre quando você executa o comando. Cada ferramenta lê a cópia instalada. Revise as mudanças antes de usar uma nova versão, especialmente se a skill incluir scripts.

<a id="criar"></a>
## 🛠️ Criar e versionar skills

```text
skills/
└── devops/
    └── github-auto-updater/
        ├── SKILL.md
        └── agents/
            └── openai.yaml
```

Crie `skills/<tema>/<nome>/SKILL.md` com um nome único. O formato mínimo segue a [especificação Agent Skills](https://agentskills.io/specification).

```markdown
---
name: exemplo
metadata:
  version: "1.0.0"
description: Descreva a tarefa e quando o agente deve usar esta skill.
---

# Instruções

Explique as decisões, os limites e como verificar o resultado.
```

Cada skill segue [SemVer](https://semver.org/lang/pt-BR/) de forma independente. Use `patch` para correções, `minor` para adições compatíveis e `major` para mudanças incompatíveis. Ao modificar uma skill, incremente a versão antes da publicação.

```sh
python scripts/skills.py bump github-auto-updater patch
python scripts/skills.py check --base origin/main
```

O [GitHub Actions](.github/workflows/skills.yml) verifica o catálogo e acusa mudanças em arquivos de uma skill sem incremento de versão nos pushes e pull requests da `main`. Mudanças apenas na documentação geral não exigem alterar versões. Veja também as [orientações de manutenção](AGENTS.md).

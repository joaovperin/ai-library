<div align="center">

# 🧰 AI Library

**Skills, agentes e integrações para usar em diferentes projetos de IA**

[![Skills](https://github.com/joaovperin/ai-library/actions/workflows/skills.yml/badge.svg)](https://github.com/joaovperin/ai-library/actions/workflows/skills.yml)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-0F766E)](https://agentskills.io/specification)
[![MCP](https://img.shields.io/badge/Model_Context_Protocol-334155)](https://modelcontextprotocol.io/)

[Catálogo](#catalogo) · [Como usar](#instalacao) · [Atualizações](#atualizacoes) · [Adicionar recursos](#criar)

</div>

A **AI Library** reúne recursos que reutilizo ao trabalhar com assistentes de IA. A ideia é levar instruções, papéis de agentes e conexões com ferramentas de um projeto para outro, mantendo cada recurso independente.

<a id="catalogo"></a>
## 📚 Catálogo

| Categoria | Para que serve | Disponibilidade |
| --- | --- | --- |
| [Skills](skills/README.md) | Ensinar um procedimento ao assistente, como publicar uma nova versão de um app. | Disponível |
| Agentes | Definir um papel, as ferramentas permitidas e o resultado esperado para uma tarefa. | Planejado |
| Servidores MCP | Conectar assistentes a ferramentas e fontes de dados pelo Model Context Protocol. | Planejado |

### Disponível para instalar

| Recurso | Tipo | Tema | O que faz |
| --- | --- | --- | --- |
| [`github-auto-updater`](skills/devops/github-auto-updater/SKILL.md) | Skill | DevOps | Publicação de releases, verificação manual e periódica, aviso de versão nova e instalação por escolha do usuário. |

### 🎮 Game Dev

| Recurso | O que faz |
| --- | --- |
| [`electron-game-release`](skills/game-dev/electron-game-release/SKILL.md) | Inspeciona o projeto atual, confirma os dados e gera scripts de build, empacotamento, assinatura e release para jogos Electron. |

Para usar depois de instalar a skill, abra o repositório do jogo e peça “Use $electron-game-release para preparar os scripts de distribuição deste projeto”. Veja [como funciona a confirmação](skills/README.md#game-dev).

<a id="instalacao"></a>
## 🚀 Como usar

Escolha um recurso no catálogo e siga o guia da categoria. Para instalar a primeira skill, cole este pedido em uma sessão local do seu assistente com acesso ao GitHub e aos seus arquivos.

```text
Instale a skill github-auto-updater para meu usuário nesta ferramenta.
Use https://github.com/joaovperin/ai-library.git na branch main.
Siga skills/README.md e copie a pasta skills/devops/github-auto-updater.
Confira a versão existente, preserve alterações locais e informe o destino final.
```

**Instalação de skills por ferramenta**<br>
[Codex](skills/README.md#codex) · [Google Antigravity](skills/README.md#google-antigravity) · [Orca](skills/README.md#orca-com-codex-local) · [Claude Code](skills/README.md#claude-code)

Para explorar a biblioteca no terminal, clone o repositório e liste as skills disponíveis.

```sh
git clone https://github.com/joaovperin/ai-library.git
cd ai-library
python scripts/skills.py list
```

O [gerenciador de skills](scripts/skills.py) requer Python 3.10 ou superior. Os comandos de instalação e atualização são específicos dessa categoria.

<a id="atualizacoes"></a>
## 🔄 Atualizações

Cada recurso pode evoluir no próprio ritmo. Nas skills, a versão fica em `metadata.version` no arquivo `SKILL.md`. Para atualizar uma cópia instalada, siga o [guia de atualização e backup](skills/README.md#atualizacoes). O comando `git pull` atualiza apenas o clone da biblioteca.

<a id="criar"></a>
## 🛠️ Adicionar recursos

Organize os arquivos por **categoria → tema → nome**. A estrutura abaixo mostra os caminhos adotados para skills e os propostos para as próximas categorias.

| Categoria | Caminho | O que documentar |
| --- | --- | --- |
| Skills | `skills/<tema>/<nome>/` | Quando usar, instruções, versão e como verificar o resultado. |
| Agentes | `agents/<tema>/<nome>/` | Responsabilidades, ferramentas, limites e exemplos de entrada e saída. |
| Servidores MCP | `mcp/<tema>/<nome>/` | Dependências, clientes compatíveis, configuração, permissões e teste de conexão. |

Ao publicar um recurso, adicione um link ao catálogo e inclua um exemplo de uso. Documente os nomes das variáveis de ambiente necessárias e use valores fictícios nos exemplos.

[Como criar e versionar uma skill](skills/README.md#criar) · [Orientações de manutenção](AGENTS.md)

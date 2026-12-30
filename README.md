<div align="center">

# 🧰 AI Library

**Skills, agentes e integrações para usar em diferentes projetos de IA**

[![Skills](https://github.com/joaovperin/ai-library/actions/workflows/skills.yml/badge.svg)](https://github.com/joaovperin/ai-library/actions/workflows/skills.yml)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-0F766E)](https://agentskills.io/specification)
[![MCP](https://img.shields.io/badge/Model_Context_Protocol-334155)](https://modelcontextprotocol.io/)

[Página da Biblioteca](https://joaovperin.github.io/ai-library/) · [Catálogo](#catalogo) · [Instalação](#instalacao) · [Atualizações](#atualizacoes) · [Versionamento e Changelog](#criar)

</div>

A **AI Library** reúne recursos que reutilizo ao trabalhar com assistentes de IA. A ideia é levar instruções, papéis de agentes e conexões com ferramentas de um projeto para outro, mantendo cada recurso independente, versionado e com seu próprio histórico de mudanças (`CHANGELOG.md`).

<a id="catalogo"></a>
## 📚 Catálogo

| Categoria | Para que serve | Disponibilidade |
| --- | --- | --- |
| [Skills](skills/README.md) | Ensinar um procedimento ao assistente, como publicar uma nova versão de um app ou atualizar a própria biblioteca. | Disponível |
| [Agentes](#agentes-game-dev) | Definir um papel, as ferramentas permitidas e o resultado esperado para uma tarefa. | Disponível |
| Servidores MCP | Conectar assistentes a ferramentas e fontes de dados pelo Model Context Protocol. | Planejado |

### ⚙️ DevOps e manutenção

| Recurso | Tipo | Tema | O que faz |
| --- | --- | --- | --- |
| [`ai-library-updater`](skills/devops/ai-library-updater/SKILL.md) | Skill | DevOps | Atualiza skills instaladas a partir da AI Library perguntando se deseja atualizar todas, um tema específico ou uma única skill. |
| [`github-auto-updater`](skills/devops/github-auto-updater/SKILL.md) | Skill | DevOps | Publicação de releases, verificação manual e periódica, aviso de versão nova e instalação por escolha do usuário. |
| [`github-pages-marketing`](skills/devops/github-pages-marketing/SKILL.md) | Skill | DevOps | Cria landing page de marketing no GitHub Pages com GitHub Actions e botões de apoio opt-in (Buy Me a Coffee, Pix, GitHub), perguntando tudo antes de editar. |

### 🎮 Game Dev

<a id="agentes-game-dev"></a>
#### Agentes

| Agente | Perfil para Codex | Especialidade |
| --- | --- | --- |
| [DevOps Tester](agents/game-dev/devops-tester/README.md) | [devops-tester.toml](agents/game-dev/devops-tester/devops-tester.toml) | Diagnóstico de testes em jogos, timeouts, Docker e GitHub Actions. Registra experimentos por projeto e compara tempos por ambiente. |
| [Optimizer](agents/game-dev/optimizer/README.md) | [optimizer.toml](agents/game-dev/optimizer/optimizer.toml) | Desempenho do jogo, comparações de CPU e GPU, fidelidade visual e histórico local de experimentos. |

#### Skills

| Recurso | O que faz |
| --- | --- |
| [`static-environment-art`](skills/game-dev/static-environment-art/SKILL.md) | Prototipa objetos estáticos e vegetação 3D, confere identidade visual e mede lotes instanciados. |
| [`game-render-performance`](skills/game-dev/game-render-performance/SKILL.md) | Localiza gargalos de CPU, GPU e memória, analisa tempos de quadro e inventaria cenas glTF. |
| [`game-lighting-pbr`](skills/game-dev/game-lighting-pbr/SKILL.md) | Compara materiais, iluminação, sombras e alternativas de baking com referências visuais fixas. |
| [`game-post-processing`](skills/game-dev/game-post-processing/SKILL.md) | Mede o custo dos efeitos, avalia HDR e verifica artefatos temporais em movimento. |
| [`game-audio-performance`](skills/game-dev/game-audio-performance/SKILL.md) | Investiga latência, cortes, decodificação, streaming e custo de espacialização. |
| [`blender-local-setup`](skills/game-dev/blender-local-setup/SKILL.md) | Instala e configura Blender e MCP local no Windows, cria o atalho e valida o acesso à cena. |
| [`blender-fine-tuning`](skills/game-dev/blender-fine-tuning/SKILL.md) | Ajusta modelos existentes no Blender e valida pesos, capa, empunhadura e rotação durante a locomoção no jogo. |
| [`comfyui-local`](skills/game-dev/comfyui-local/SKILL.md) | Opera ComfyUI por HTTP local e valida workflows de imagem, vídeo, rig e animação. |
| [`character-animation-generation`](skills/game-dev/character-animation-generation/SKILL.md) | Coordena o rig e as animações de personagens, com Blender para ajustes e Tripo opcional. |
| [`tripo-game-models`](skills/game-dev/tripo-game-models/SKILL.md) | Prepara modelos para jogos usando o servidor MCP do Tripo configurado pelo usuário. |
| [`tripo-game-optimization`](skills/game-dev/tripo-game-optimization/SKILL.md) | Avalia retopologia, texturas e exportações do Tripo por custo na cena e fidelidade. |
| [`glb-asset-pipeline`](skills/game-dev/glb-asset-pipeline/SKILL.md) | Audita geometria, LODs, materiais e texturas e valida a importação na engine. |
| [`game-release`](skills/game-dev/game-release/SKILL.md) | Revisa e executa um fluxo de distribuição existente com testes dos artefatos finais. |
| [`electron-game-release`](skills/game-dev/electron-game-release/SKILL.md) | Inspeciona o projeto atual, confirma os dados e gera scripts de build, empacotamento, assinatura e release para jogos Electron. |

Para usar depois de instalar a skill, abra o repositório do jogo e peça “Use $electron-game-release para preparar os scripts de distribuição deste projeto”. Veja [como funciona a confirmação](skills/README.md#game-dev).

<a id="instalacao"></a>
## 🚀 Como instalar skills

O [gerenciador de skills](scripts/skills.py) requer Python 3.10+ (apenas biblioteca padrão) e suporta os provedores `antigravity`, `codex`, `orca` e `claude`.

### Pelo terminal

O gerenciador executa automaticamente o **hook de segurança com [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)** (`scripts/skillspector_hook.py`, modo `--no-llm`) antes de instalar ou atualizar qualquer skill:

- **`APPROVE`**: instala/atualiza automaticamente.
- **`CAUTION`**: pausa antes de alterar arquivos, exibe os achados e exige revisão + `--allow-caution`.
- **`REJECT`** (ou scanner ausente/com falha): bloqueia a operação.

```sh
git clone https://github.com/joaovperin/ai-library.git
cd ai-library

# Listar temas e skills disponíveis
python scripts/skills.py themes
python scripts/skills.py list

# Inspecionar skills com NVIDIA SkillSpector sem instalar
python scripts/skills.py inspect --all

# Instalar TODAS as skills (executa o hook SkillSpector antes de copiar)
python scripts/skills.py install antigravity --all

# Instalar somente skills de um tema/tipo específico (ex.: game-dev ou devops)
python scripts/skills.py install antigravity --theme game-dev

# Instalar somente uma skill específica
python scripts/skills.py install antigravity github-auto-updater
```

Substitua `antigravity` por `codex`, `orca` ou `claude` conforme a ferramenta usada. Se uma skill retornar `CAUTION` e você confirmar após revisar os achados, adicione `--allow-caution`. Veja os diretórios de destino e detalhes de recarga por ferramenta em [skills/README.md](skills/README.md#instalacao):
[Codex](skills/README.md#codex) · [Google Antigravity](skills/README.md#google-antigravity) · [Orca](skills/README.md#orca-com-codex-local) · [Claude Code](skills/README.md#claude-code)

### Pedindo diretamente ao agente

Cole este pedido em uma sessão local com acesso ao GitHub e aos seus arquivos:

```text
Instale a skill ai-library-updater (ou todas as skills) para meu usuário nesta ferramenta.
Use https://github.com/joaovperin/ai-library.git na branch main.
Siga skills/README.md, confira versões existentes, preserve alterações locais e informe o destino final.
```

<a id="atualizacoes"></a>
## 🔄 Como atualizar skills

Cada skill evolui de forma independente com versão SemVer em `metadata.version` (`SKILL.md`) e histórico resumido em `CHANGELOG.md`.

### Opção 1 — Usando a skill `ai-library-updater`

Depois de instalada, peça ao agente para atualizar as skills da AI Library (ex.: `Use $ai-library-updater`). A skill sincroniza o clone do repositório, consulta versões instaladas e **pergunta se você quer atualizar**:

1. **Todas as skills**;
2. **Somente de um tema/tipo específico** (ex.: `devops`, `game-dev`); ou
3. **Somente uma skill específica**.

Antes de aplicar, ela exibe as novidades do `CHANGELOG.md` e preserva versões locais mais novas criando backup automático de versões substituídas.

### Opção 2 — Pelo terminal

```sh
cd ai-library
git pull --ff-only

# Conferir quais skills estão instaladas ou desatualizadas
python scripts/skills.py status antigravity

# Atualizar TODAS as skills
python scripts/skills.py update antigravity --all

# Atualizar somente um tema/tipo específico
python scripts/skills.py update antigravity --theme game-dev

# Atualizar somente uma skill específica
python scripts/skills.py update antigravity github-auto-updater

# Opcional: atualizar apenas skills já instaladas, sem instalar skills novas
python scripts/skills.py update antigravity --all --installed-only
```

- `git pull --ff-only` atualiza apenas o clone local do repositório.
- `scripts/skills.py update` compara `metadata.version`, mantém versões locais iguais ou superiores, cria backup automático antes de trocar uma versão anterior e mostra o resumo do `CHANGELOG.md` das versões aplicadas.
- Veja a tabela completa de comportamentos em [skills/README.md](skills/README.md#atualizacoes).

<a id="criar"></a>
## 🛠️ Adicionar recursos, versionamento e changelog

**Toda contribuição exige uma branch de trabalho e uma pull request para `main`.** Nunca faça commit ou push diretamente na `main`. Mesmo que você faça o próprio merge, registre na PR o motivo, as mudanças e como verificá-las. Siga o [fluxo de contribuição](AGENTS.md#branch-e-pull-request-obrigatórios).

Organize os arquivos por **categoria → tema → nome**.

| Categoria | Caminho | O que documentar |
| --- | --- | --- |
| Skills | `skills/<tema>/<nome>/` | `SKILL.md` (com `metadata.version`), `CHANGELOG.md` (histórico resumido por versão) e `agents/openai.yaml`. |
| Agentes | `agents/<tema>/<nome>/` | Responsabilidades, ferramentas, limites e exemplos de entrada e saída. |
| Servidores MCP | `mcp/<tema>/<nome>/` | Dependências, clientes compatíveis, configuração, permissões e teste de conexão. |

Sempre que aprimorar uma skill, incremente a versão e registre o resumo da mudança no `CHANGELOG.md`:

```sh
python scripts/skills.py bump <nome-da-skill> patch --note "Resumo curto da alteração."
python scripts/skills.py check --base origin/main
python -B -m unittest discover -s tests -v
```

Ao publicar um recurso, adicione um link ao catálogo e inclua um exemplo de uso. Documente os nomes das variáveis de ambiente necessárias e use valores fictícios nos exemplos.

[Guia completo de skills](skills/README.md#criar) · [Orientações de manutenção (AGENTS.md)](AGENTS.md)

---

## ☕ Autor & Apoio

Criado e mantido de forma independente por **[João V Perin](https://github.com/joaovperin)**.

Se a AI Library ajuda no seu dia a dia e você quiser apoiar a manutenção contínua:
- **Buy Me a Coffee:** https://buymeacoffee.com/joaovperin_dev
- **Pix (chave aleatória):** `81bed730-e279-4074-bcff-2162ac9391f9`

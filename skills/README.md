# Skills da AI Library

[← Voltar ao catálogo](../README.md#catalogo) · [Instalar](#instalacao) · [Atualizar](#atualizacoes) · [Criar, versionar e changelog](#criar)

Cada skill tem uma pasta própria dentro de um tema. O arquivo `SKILL.md` contém as instruções e a versão em `metadata.version`, e o arquivo `CHANGELOG.md` registra de forma resumida o que mudou em cada versão. Execute os comandos abaixo na raiz do repositório.

<a id="devops"></a>
## ⚙️ DevOps e manutenção

| Skill | Quando usar |
| --- | --- |
| [`ai-library-updater`](devops/ai-library-updater/SKILL.md) | Atualiza skills instaladas a partir da AI Library perguntando se deseja atualizar todas, um tema específico ou uma única skill. |
| [`github-auto-updater`](devops/github-auto-updater/SKILL.md) | Publica releases na `main`, verifica atualizações e instala apenas por escolha do usuário. |
| [`github-pages-marketing`](devops/github-pages-marketing/SKILL.md) | Cria landing page de marketing no GitHub Pages com GitHub Actions e botões de apoio opt-in (Buy Me a Coffee, Pix, GitHub), perguntando tudo antes de editar. |

<a id="game-dev"></a>
## 🎮 Game Dev

Escolha as skills conforme a tarefa. Para uma primeira análise, registre a cena, o hardware e o orçamento por quadro. Use a mesma câmera e qualidade para verificar as mudanças.

| Skill | Quando usar |
| --- | --- |
| [`static-environment-art`](game-dev/static-environment-art/SKILL.md) | Prototipa objetos estáticos e vegetação 3D, confere identidade visual e mede lotes instanciados. |
| [`game-render-performance`](game-dev/game-render-performance/SKILL.md) | Localiza gargalos de CPU, GPU e memória, analisa tempos de quadro e inventaria cenas glTF. |
| [`game-lighting-pbr`](game-dev/game-lighting-pbr/SKILL.md) | Compara materiais, iluminação, sombras e alternativas de baking com referências visuais fixas. |
| [`game-post-processing`](game-dev/game-post-processing/SKILL.md) | Mede o custo dos efeitos, avalia HDR e verifica artefatos temporais em movimento. |
| [`game-audio-performance`](game-dev/game-audio-performance/SKILL.md) | Investiga latência, cortes, decodificação, streaming e custo de espacialização. |
| [`blender-local-setup`](game-dev/blender-local-setup/SKILL.md) | Instala e configura Blender e MCP local no Windows, cria o atalho e valida o acesso à cena. |
| [`blender-fine-tuning`](game-dev/blender-fine-tuning/SKILL.md) | Ajusta modelos existentes no Blender e valida pesos, capa, empunhadura e rotação durante a locomoção no jogo. |
| [`comfyui-local`](game-dev/comfyui-local/SKILL.md) | Opera ComfyUI por HTTP local e valida workflows de imagem, vídeo, rig e animação. |
| [`character-animation-generation`](game-dev/character-animation-generation/SKILL.md) | Coordena o rig e as animações de personagens, com Blender para ajustes e Tripo opcional. |
| [`tripo-game-models`](game-dev/tripo-game-models/SKILL.md) | Prepara modelos para jogos usando o servidor MCP do Tripo configurado pelo usuário. |
| [`tripo-game-optimization`](game-dev/tripo-game-optimization/SKILL.md) | Avalia retopologia, texturas e exportações do Tripo por custo na cena e fidelidade. |
| [`glb-asset-pipeline`](game-dev/glb-asset-pipeline/SKILL.md) | Audita geometria, LODs, materiais e texturas e valida a importação na engine. |
| [`game-release`](game-dev/game-release/SKILL.md) | Revisa e executa um fluxo de distribuição existente com testes dos artefatos finais. |
| [`electron-game-release`](game-dev/electron-game-release/SKILL.md) | Cria o fluxo de distribuição e assinatura de um jogo Electron após confirmação. |

> Use $game-render-performance para identificar por que o corredor perde quadros. Compare a câmera parada e em movimento. Preserve a resolução e as sombras.

> Use $tripo-game-models para preparar uma cadeira de madeira e $glb-asset-pipeline para avaliar a silhueta e o custo de 50 instâncias. Mostre o orçamento antes de gerar.

Cada skill pode ser instalada separadamente, por tema ou todas de uma vez. As do Tripo precisam de um servidor MCP configurado e pedem a configuração quando ele está ausente. Os testes do catálogo usam dados sintéticos e não geram ativos nem consomem créditos.

### Criar scripts para um jogo Electron

A skill [`electron-game-release`](game-dev/electron-game-release/SKILL.md) cria scripts sob medida para o repositório aberto. Para instalar somente essa skill, selecione a pasta `skills/game-dev/electron-game-release` conforme o guia abaixo.

> Use $electron-game-release para gerar scripts de release deste jogo. Quero comparar a versão portable com a pasta desempacotada e preparar assinatura no Windows.

A primeira resposta traz os dados inferidos de manifestos como `package.json` e `Cargo.toml`, perguntas sobre lacunas e um pedido de confirmação. A criação de arquivos só começa após a aprovação. Veja os [critérios de empacotamento](game-dev/electron-game-release/references/implementacao.md) e as [opções de assinatura](game-dev/electron-game-release/references/assinatura.md).

<a id="instalacao"></a>
## 🚀 Instalação

### Peça diretamente ao agente

Cole o pedido abaixo em uma sessão local com acesso ao GitHub e ao sistema de arquivos. O agente deve copiar a pasta inteira da skill, sem criar o nível do tema (`devops` ou `game-dev`) no destino.

```text
Instale a skill ai-library-updater (ou todas as skills) para meu usuário nesta ferramenta.
Use https://github.com/joaovperin/ai-library.git na branch main.
Revise o conteúdo, confira as versões instaladas e siga o guia em skills/README.md.
Preserve alterações locais e informe as versões instaladas e o caminho final.
```

No Codex com o instalador de skills disponível, também é possível usar o link direto.

```text
$skill-installer https://github.com/joaovperin/ai-library/tree/main/skills/devops/ai-library-updater
```

### Pelo terminal

Use Git, Python 3.10 ou superior e o **[NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)** (`skillspector` no `PATH`). Os exemplos usam `python`. Se necessário, substitua por `python3` ou `py -3`. O script usa apenas a biblioteca padrão e executa automaticamente o hook `scripts/skillspector_hook.py` (`--no-llm`) antes de instalar ou atualizar qualquer skill (`APPROVE` prossegue; `CAUTION` pausa e exige revisão + `--allow-caution`; `REJECT` bloqueia).

```sh
git clone https://github.com/joaovperin/ai-library.git
cd ai-library
python scripts/skills.py themes
python scripts/skills.py list
python scripts/skills.py inspect --all
```

Execute o comando do seu ambiente na raiz do clone. Você pode instalar **todas** (`--all`), **por tema/tipo** (`--theme <tema>`) ou **uma skill específica** (`<nome>`). A instalação é global para seu usuário. O símbolo `~` representa a pasta pessoal.

#### Codex

```sh
python scripts/skills.py install codex --all
python scripts/skills.py install codex --theme game-dev
python scripts/skills.py install codex github-auto-updater
```

O script usa `~/.agents/skills/`, diretório pessoal do [Codex](https://developers.openai.com/codex/skills/). Abra uma nova sessão e digite `$github-auto-updater`. O instalador nativo pode usar `$CODEX_HOME/skills/`. Escolha um método por instalação para evitar cópias duplicadas.

#### Google Antigravity

```sh
python scripts/skills.py install antigravity --all
python scripts/skills.py install antigravity --theme game-dev
python scripts/skills.py install antigravity github-auto-updater
```

Usa `~/.gemini/config/skills/`. No CLI, execute `/skills reload`. No app, inicie uma nova conversa. Use `/github-auto-updater` ou peça a tarefa pelo nome. O [Antigravity](https://antigravity.google/docs/skills/) também pode descobrir a pasta compartilhada `~/.agents/skills/`. Confira se a skill já aparece antes de instalar outra cópia.

#### Orca com Codex local

```sh
python scripts/skills.py install orca --all
python scripts/skills.py install orca --theme game-dev
python scripts/skills.py install orca github-auto-updater
```

Execute no terminal da conta Codex ativa no Orca. O script usa `$CODEX_HOME/skills/` quando a variável está definida e `~/.codex/skills/` nos demais casos. Abra uma nova conversa e peça `Use $github-auto-updater neste projeto`. Se a conta usa outro diretório de perfil, confira o destino impresso pelo script. Essas instruções cobrem o [Orca com o agente Codex](https://orca.dev/docs/agents/codex).

#### Claude Code

```sh
python scripts/skills.py install claude --all
python scripts/skills.py install claude --theme game-dev
python scripts/skills.py install claude github-auto-updater
```

Usa `~/.claude/skills/` no perfil padrão do [Claude Code](https://code.claude.com/docs/en/skills). Consulte `/skills` e execute `/github-auto-updater`.

> [!TIP]
> Para instalar manualmente, copie a pasta da skill (ex.: [github-auto-updater](devops/github-auto-updater)) para o diretório da ferramenta. Verifique se o caminho termina em `<nome>/SKILL.md`. Mantenha `CHANGELOG.md`, `references/`, `scripts/` e `agents/` juntos com o arquivo.

<a id="atualizacoes"></a>
## 🔄 Atualizar skills

### Pela skill `ai-library-updater`

Peça ao agente para atualizar as skills da AI Library (`Use $ai-library-updater`). A skill sincroniza o repositório, consulta o status e pergunta se você quer atualizar **todas**, **somente de um tema específico** ou **somente uma skill**.

### Pelo terminal

No clone local, baixe as mudanças, confira o status e execute `update`. Troque `antigravity` por `codex`, `orca` ou `claude` conforme o destino original.

```sh
git pull --ff-only
python scripts/skills.py status antigravity

# Todas as skills
python scripts/skills.py update antigravity --all

# Somente um tema/tipo específico
python scripts/skills.py update antigravity --theme game-dev

# Somente uma skill específica
python scripts/skills.py update antigravity github-auto-updater

# Apenas skills já instaladas (ignora novas skills do catálogo)
python scripts/skills.py update antigravity --all --installed-only
```

| Situação | Resultado |
| --- | --- |
| Primeira instalação | Copia a(s) skill(s) selecionada(s) (ou ignora se `--installed-only` estiver ativo). |
| Versão local igual ou superior | Mantém os arquivos existentes. |
| Versão do repositório superior | Guarda um backup da pasta anterior, mostra seu caminho, atualiza e imprime o resumo do `CHANGELOG.md`. |
| Cópia antiga sem versão | Se o conteúdo do `SKILL.md` for idêntico fora do campo de versão, guarda um backup e atualiza. Se houver diferenças, interrompe para revisão manual. |

A atualização ocorre quando você executa o comando. Cada ferramenta lê a cópia instalada. Revise as mudanças no `CHANGELOG.md` antes de usar uma nova versão, especialmente se a skill incluir scripts.

<a id="criar"></a>
## 🛠️ Criar, versionar e registrar changelog

```text
skills/
└── devops/
    └── github-auto-updater/
        ├── SKILL.md
        ├── CHANGELOG.md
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

Crie também `skills/<tema>/<nome>/CHANGELOG.md` registrando de forma resumida cada versão:

```markdown
# Changelog

## 1.0.0
- Versão inicial com resumo curto do que a skill entrega.
```

Cada skill segue [SemVer](https://semver.org/lang/pt-BR/) de forma independente. Use `patch` para correções, `minor` para adições compatíveis e `major` para mudanças incompatíveis. Ao modificar uma skill, incremente a versão e atualize o `CHANGELOG.md` antes da publicação:

```sh
python scripts/skills.py bump github-auto-updater patch --note "Resumo curto da melhoria."
python scripts/skills.py check --base origin/main
```

Este repositório é a fonte oficial. Se você melhorou uma cópia instalada, crie uma branch de trabalho, traga a mudança para a pasta correspondente e valide. Com autorização, envie a branch e abra uma PR para `main`, explicando a motivação, a alteração e os testes. Nunca faça commit ou push diretamente na `main`. Confira a CI e distribua a revisão após o merge da PR.

O [GitHub Actions](../.github/workflows/skills.yml) verifica o catálogo, a presença e validade do `CHANGELOG.md` e acusa mudanças em arquivos de uma skill sem incremento de versão nos pushes e pull requests da `main`. Mudanças apenas na documentação geral não exigem alterar versões. Veja também as [orientações de manutenção](../AGENTS.md).

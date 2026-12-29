# Skills da AI Library

[← Voltar ao catálogo](../README.md#catalogo) · [Instalar](#instalacao) · [Atualizar](#atualizacoes) · [Criar e versionar](#criar)

Cada skill tem uma pasta própria dentro de um tema. O arquivo [SKILL.md](devops/github-auto-updater/SKILL.md) contém as instruções e a versão em `metadata.version`. Os exemplos usam a skill `github-auto-updater`. Execute os comandos na raiz do repositório.

<a id="game-dev"></a>
## 🎮 Game Dev

Escolha as skills conforme a tarefa. Para uma primeira análise, registre a cena, o hardware e o orçamento por quadro. Use a mesma câmera e qualidade para verificar as mudanças.

| Skill | Quando usar |
| --- | --- |
| [`game-render-performance`](game-dev/game-render-performance/SKILL.md) | Localiza gargalos de CPU, GPU e memória, analisa tempos de quadro e inventaria cenas glTF. |
| [`game-lighting-pbr`](game-dev/game-lighting-pbr/SKILL.md) | Compara materiais, iluminação, sombras e alternativas de baking com referências visuais fixas. |
| [`game-post-processing`](game-dev/game-post-processing/SKILL.md) | Mede o custo dos efeitos, avalia HDR e verifica artefatos temporais em movimento. |
| [`game-audio-performance`](game-dev/game-audio-performance/SKILL.md) | Investiga latência, cortes, decodificação, streaming e custo de espacialização. |
| [`comfyui-local`](game-dev/comfyui-local/SKILL.md) | Inspeciona o servidor local e adapta fluxos de geração de imagens e modelos 3D. |
| [`tripo-game-models`](game-dev/tripo-game-models/SKILL.md) | Prepara modelos para jogos usando o servidor MCP do Tripo configurado pelo usuário. |
| [`tripo-game-optimization`](game-dev/tripo-game-optimization/SKILL.md) | Avalia retopologia, texturas e exportações do Tripo por custo na cena e fidelidade. |
| [`glb-asset-pipeline`](game-dev/glb-asset-pipeline/SKILL.md) | Audita geometria, LODs, materiais e texturas e valida a importação na engine. |
| [`game-release`](game-dev/game-release/SKILL.md) | Revisa e executa um fluxo de distribuição existente com testes dos artefatos finais. |
| [`electron-game-release`](game-dev/electron-game-release/SKILL.md) | Cria o fluxo de distribuição e assinatura de um jogo Electron após confirmação. |

> Use $game-render-performance para identificar por que o corredor perde quadros. Compare a câmera parada e em movimento. Preserve a resolução e as sombras.

> Use $tripo-game-models para preparar uma cadeira de madeira e $glb-asset-pipeline para avaliar a silhueta e o custo de 50 instâncias. Mostre o orçamento antes de gerar.

Cada skill pode ser instalada separadamente. As do Tripo precisam de um servidor MCP configurado e pedem a configuração quando ele está ausente. Os testes do catálogo usam dados sintéticos e não geram ativos nem consomem créditos.

### Criar scripts para um jogo Electron

A skill [`electron-game-release`](game-dev/electron-game-release/SKILL.md) cria scripts sob medida para o repositório aberto. Para instalar somente essa skill, selecione a pasta `skills/game-dev/electron-game-release` conforme o guia abaixo.

> Use $electron-game-release para gerar scripts de release deste jogo. Quero comparar a versão portable com a pasta desempacotada e preparar assinatura no Windows.

A primeira resposta traz os dados inferidos de manifestos como `package.json` e `Cargo.toml`, perguntas sobre lacunas e um pedido de confirmação. A criação de arquivos só começa após a aprovação. Veja os [critérios de empacotamento](game-dev/electron-game-release/references/implementacao.md) e as [opções de assinatura](game-dev/electron-game-release/references/assinatura.md).

<a id="instalacao"></a>
## 🚀 Instalação

### Peça diretamente ao agente

Cole o pedido abaixo em uma sessão local com acesso ao GitHub e ao sistema de arquivos. O agente deve copiar a pasta inteira da skill, sem criar o nível `devops` no destino.

```text
Instale a skill github-auto-updater para meu usuário nesta ferramenta.
Use https://github.com/joaovperin/ai-library.git na branch main.
A pasta da skill é skills/devops/github-auto-updater.
Revise o conteúdo, confira a versão instalada e siga o guia em skills/README.md.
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
> Para instalar manualmente, copie a pasta [github-auto-updater](devops/github-auto-updater) para o diretório da ferramenta. Verifique se o caminho termina em `github-auto-updater/SKILL.md`. Mantenha a subpasta `agents/` junto com o arquivo.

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

Este repositório é a fonte oficial. Se você melhorou uma cópia instalada, traga a mudança para a pasta correspondente aqui, valide e, com autorização, faça push ou abra um pull request. Confira o CI e distribua a revisão aprovada a partir do Git.

```sh
python scripts/skills.py bump github-auto-updater patch
python scripts/skills.py check --base origin/main
```

O [GitHub Actions](../.github/workflows/skills.yml) verifica o catálogo e acusa mudanças em arquivos de uma skill sem incremento de versão nos pushes e pull requests da `main`. Mudanças apenas na documentação geral não exigem alterar versões. Veja também as [orientações de manutenção](../AGENTS.md).

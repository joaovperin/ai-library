# Manutenção das skills

- O repositório joaovperin/ai-library é a fonte oficial das skills. Para melhorar uma cópia instalada, aplique a mudança aqui e valide a versão. Com autorização, faça push ou abra um pull request e confira o CI. Sincronize as instalações a partir da revisão aprovada no Git.

- Use `skills/<tema>/<nome>/SKILL.md` com nome globalmente único em kebab-case. Inclua no cabeçalho `name`, uma `description` de uma linha e `metadata.version` como primeira chave de metadata, entre aspas duplas. Comece em `1.0.0`.
- Toda alteração distribuída na pasta de uma skill exige uma versão superior à publicada. Execute `python scripts/skills.py bump <nome> patch` para ajustes, `minor` para funcionalidades compatíveis ou `major` para mudanças incompatíveis. Um conjunto de alterações na mesma publicação recebe um incremento. Mantenha a versão independente das demais skills.
- Ao incluir ou mover uma skill, atualize o catálogo e os links no README. Use exemplos portáveis, sem caminhos pessoais ou segredos. Mantenha as instruções comuns no SKILL.md e os metadados de interface do Codex em agents/openai.yaml.
- Revise a diff e execute `python scripts/skills.py check --base origin/main` antes do push. Em um repositório sem histórico use `python scripts/skills.py check`. Teste instalações em um diretório pessoal temporário. Não publique alterações sem autorização.

# DevOps Tester para jogos

O [perfil devops-tester](devops-tester.toml) investiga falhas de teste, configura ambientes e calibra a relação entre cobertura, tempo e custo. Inclui **30 casos** de diagnóstico e funciona com o TOML sozinho. A memória fica no projeto do jogo. O [laboratório opcional](laboratorio.py) cria e localiza fichas e resume medições. A versão e as mudanças estão no [histórico](CHANGELOG.md).

## Usar no projeto

Revise o perfil. No Codex, siga o [guia de subagentes](https://developers.openai.com/codex/subagents/) e coloque uma cópia em `.codex/agents/devops-tester.toml` no jogo, preservando qualquer personalização existente. O perfil não seleciona modelo nem eleva permissões. Para outro assistente, use o conteúdo de `developer_instructions` como instruções de papel. Para usar o laboratório, mantenha o diretório completo da biblioteca acessível, fora das pastas de skills. O gerenciador de skills é independente.

Os exemplos abaixo mostram como delimitar o trabalho.

> Use o agente devops-tester. Analise em modo somente leitura por que a missão passa no PC e trava na CI. Compare as duas últimas execuções disponíveis. Estime custo e diga qual hipótese testaria primeiro. Não dispare jobs.

> Use o devops-tester para implementar uma reprodução local da CI em Linux. Compartilhe a imagem entre perfis de CPU. Quero os testes rápidos em PRs e navegador sob demanda. Preserve o gameplay. Rode somente localmente e mostre o relatório antes do commit.

> Use o devops-tester. Consulte as fichas sobre salvamento e recarga. Reproduza com as mesmas condições, procure um contraexemplo à última decisão e registre o resultado. Se houver evidência suficiente, proponha a atualização da diretiva.

O agente usa as ferramentas autorizadas do projeto, como Git, relator de testes, profiler, Docker e GitHub CLI. Quando o gargalo é o próprio quadro do jogo, o [Optimizer](../optimizer/README.md) cobre a análise de renderização e fidelidade. Um processo headless pode confirmar regras e saves. Entrada física, apresentação e áudio precisam das provas correspondentes.

## Aprendizado por uso

1. **Antes de trabalhar**, consulte incidentes e fichas em `docs/validation/devops-tester/`, incluindo sinônimos, casos rejeitados e decisões superadas. Registre a previsão e o que a refutaria. Em uma retomada, reconcilie processos e logs com a ficha que já existe.
2. **Durante a execução**, registre uma tentativa por abordagem. Inclua comandos, limites, motivo, prós e contras, custos, invariantes, medições, erros e rollback. Separe resultados de primeira tentativa e retestes. Preserve o histórico quando duas hipóteses se contradisserem.
3. **Ao concluir**, registre a decisão, grau de confiança e condição de validade. Com escrita autorizada, complete uma [ficha](ficha.md) no jogo. Em modo somente leitura, entregue o conteúdo na resposta. Um caso inconclusivo ainda deve indicar a próxima prova. Veja a [ficha preenchida](exemplo.md).
4. **No próximo uso**, comece pelas condições da decisão anterior. Se a estratégia falhar, registre o contraexemplo e a revisão proposta. A memória muda a ordem das investigações e os critérios locais por meio de arquivos que o agente lê. A biblioteca não recebe dados automaticamente. Antes de incorporar uma descoberta à biblioteca, remova dados privados, reproduza o resultado e submeta a alteração do TOML à aprovação do responsável.

O agente não precisa de serviço em segundo plano. Sem acesso ao histórico em outra máquina, um novo uso começa apenas com os casos embutidos no perfil. Revise fichas antes de compartilhá-las e exclua logs brutos, identificadores pessoais, credenciais, imagens de jogadores e caminhos privados.

## Mapa dos 30 casos

| Casos | Primeiro sinal | O que observar |
| --- | --- | --- |
| 01–07 | Minutos de CI altos, jobs obsoletos, workflow verde sem testes | Eventos, origem da PR, concorrência, seleção e união dos IDs |
| 08–14 | Linux lento, falha intermitente, disco ou log duplicado | Perfil real, cgroup, isolamento, pressão de memória, recuperação |
| 15–18 | p95 enganoso, redução de prazo, personagem mais lento | Censura, limite que venceu, cache, dispersão e recuperações |
| 19–24 | Ponte ultrapassada, combate perdido e teste ainda ativo | Tempo de simulação, estado terminal, foco, alcance e entradas por quadro |
| 25–30 | Missão some após recarga, upload trava, automação não reproduz input | Transação confirmada, checkpoint, polling assíncrono e dispositivo real |

## Laboratório opcional

Requer Python 3.10+ e somente biblioteca padrão. Os exemplos usam a raiz do jogo como diretório corrente e uma cópia da pasta em `tools/devops-tester/`. Ajuste o caminho ao clone real. Para criar uma ficha, o diretório do jogo precisa existir. A ferramenta nunca executa os comandos de uma ficha.

```sh
python tools/devops-tester/laboratorio.py buscar --raiz . indexeddb recarga
python tools/devops-tester/laboratorio.py nova save-lento --raiz .
python tools/devops-tester/laboratorio.py medir tentativas.jsonl --limite-ms 240000
```

`buscar` lista caminhos que contêm todos os termos no nome ou no conteúdo, ignorando acentos e caixa. Sem termos lista todas as fichas. `nova` requer assunto em kebab-case, inclui hora UTC e sufixo exclusivo e não sobrescreve registros prévios. O agente preenche o arquivo com o resultado. Com uma convenção diferente de diretório, use a ficha manual.

### Medições normalizadas

Prefira o relatório nativo do jogo se já houver um. Para usar `medir`, normalize a saída em JSONL UTF-8, um objeto por tentativa. Dados ilustrativos para `tentativas.jsonl` seguem abaixo.

```jsonl
{"execucao":"lote-a","revisao":"rev1","runner":"docker","perfil":"2cpu-8g-serial","cache":"quente","caso":"inventario/remocao","tentativa":1,"estado":"timedOut","ms":180000,"completa":true}
{"execucao":"lote-a","revisao":"rev1","runner":"docker","perfil":"2cpu-8g-serial","cache":"quente","caso":"inventario/remocao","tentativa":2,"estado":"passed","ms":252056,"completa":true}
{"execucao":"lote-b","revisao":"rev1","runner":"docker","perfil":"2cpu-8g-serial","cache":"quente","caso":"inventario/remocao","tentativa":1,"estado":"passed","ms":237000,"completa":true}
```

- `execucao` identifica uma sessão de runner e lote de forma única. `completa` é um booleano que indica se o fim da sessão foi comprovado. Uma sessão concluída pode conter falhas. Sessões truncadas ficam fora dos cálculos. Se nenhuma estiver completa o comando sinaliza erro.
- `revisao` identifica também mudanças locais relevantes. `runner` separa cada PC, provedor e simulação. Em `perfil` inclua o necessário para não misturar backend, versão, quota e concorrência distintas. `cache` diferencia frio de quente. `caso` inclui arquivo relativo, projeto, título e variante estável.
- `tentativa` começa em 1 por caso em cada execução. `estado` aceita `passed`, `failed`, `timedOut`, `skipped`, `cancelled` e `interrupted`. Use `ms` finito e não negativo. Preserve a duração observada da tentativa. Uma medida ausente não deve virar aprovação de zero ms.
- `medir` imprime JSON sem editar o catálogo ou alterar prazos. Separa revisões, ambientes e casos. Deduplica a mesma tentativa e recusa identidades conflitantes. Média, mediana, p95 e máximo usam só aprovações. Sem sucesso a duração resumida é nula. A contagem de retestes usa o índice da tentativa dentro da execução. Para retestes em novas execuções, vincule também as fichas.

No exemplo há um timeout, duas aprovações, mediana de 244.528 ms e uma aprovação no limite proposto ou acima. A amostra é insuficiente para recomendar um novo teto. Um resumo de tempos não substitui o código de saída nem comprova que todos os casos foram executados.

## Exemplo de entrega

> O teste de persistência passou no PC e falhou após a recarga no Linux. O HUD já mostrava dois resgates e o banco ainda registrava um. Aguardamos o estado confirmado da campanha ativa, preservamos as asserções após recarregar e repetimos as seis variantes. Registrei a mudança e a hipótese descartada na ficha. O comportamento de fechar o jogo antes da confirmação ainda requer um teste separado.

## Referências para revisar a configuração

Confira a [capacidade dos runners hospedados](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) e a [concorrência de workflows](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency) antes de escolher limites de CI. Para a réplica local, consulte os [limites de recursos do Docker](https://docs.docker.com/engine/containers/resource_constraints/). Para o navegador, compare os [prazos do Playwright](https://playwright.dev/docs/test-timeouts) com a [espera por asserções](https://playwright.dev/docs/test-assertions). As medições incorporadas ao TOML são de laboratório e não constituem promessas de desempenho.

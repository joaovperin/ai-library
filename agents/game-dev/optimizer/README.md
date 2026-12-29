# Optimizer para jogos

O [perfil optimizer](optimizer.toml) é autocontido. Inclui roteiro de diagnóstico, critérios de fidelidade, histórico de experimentos e 29 casos do primeiro laboratório. Adapte o percurso à plataforma. Os valores medidos descrevem uma cena específica.

## Usar em um projeto

Revise o TOML e siga o [guia de agentes do Codex](https://developers.openai.com/codex/subagents/). Para usar no escopo de um jogo, copie o arquivo para `.codex/agents/optimizer.toml` nesse repositório, preservando personalizações locais. O agente herda o modelo e as permissões da sessão. Para outros assistentes, use o texto de `developer_instructions` como instruções do papel. As [skills de Game Dev](../../../skills/README.md#game-dev) são opcionais.

> Use o agente optimizer neste jogo. Quero 120 FPS em 1080p nativo com o preset atual. Reproduza o pior trecho, implemente correções, compare imagens e registre inclusive as hipóteses descartadas. Não publique o projeto.

## Memória durável

O histórico vive em arquivos versionáveis do jogo. Ao começar, o agente procura relatórios e fichas anteriores, incluindo decisões superadas. Com permissão de escrita, adiciona uma ficha por experimento ou réplicas identificadas no mesmo documento. O próximo uso pode recuperar esse contexto mesmo em uma sessão nova. Para revisar uma hipótese, procure no diretório `docs/performance/optimizer/` pelo sintoma, backend ou título do caso. Não há serviço de fundo, treinamento de pesos ou envio automático de dados.

O [modelo de ficha](ficha.md) explicita as seis seções. Um caso rejeitado evita repetir uma tentativa nas mesmas condições. Uma contradição preserva os dados dos dois ensaios e delimita onde cada conclusão vale. Para reutilizar uma descoberta entre projetos, remova dados privados, confira sua reprodução, inclua limitações e apresente uma alteração revisável no TOML. Atualize a cópia instalada depois da revisão.

## Índice de diagnóstico

| Casos | Primeiro sinal | Evidência decisiva |
| --- | --- | --- |
| 01–04 | Travada, erro de shader, consumo ou troca de placa | Pipelines, limites negociados, submissões, residência e adaptador |
| 05–07 | Aviso no console ou falha de entrada | Instante de criação dos contextos, captura do ponteiro e origem WASM |
| 08–12 | Salas caras e modelos pesados | Cobertura, passagens, topologia, trios orientados e cache pós-transformação |
| 13–16 | Iluminação, materiais e efeitos | Invalidação, BRDF, custo por passe e precisão |
| 17–18 | Meta enganosa ou degradação visual | Distribuição temporal, movimento, comparação de pixels e Hz |
| 19–22 | Build, distribuição e integração de ativos | Grafo de dependências, árvore de arquivos, manifesto e grafo da cena |
| 23–25 | Passe principal acima do orçamento | Alvo HDR, isolamento de luzes, meia direção e alternativas rejeitadas |
| 26–28 | Custo de opacos e pós-processamento | Profundidade seletiva, reutilização de alvos e descarte conservador no FXAA |
| 29 | Iluminação por família de materiais | Isolar grupos sem alterar a geometria e distinguir o custo do pós |

As evidências de origem são as rodadas de desempenho, o registro de engenharia, a análise de build e o histórico de áudio e importação até a sexta rodada, incluindo as comparações controladas com f869731 e dd1647a. Os nomes de comandos abaixo pertencem ao laboratório de referência. Leia o manifesto e encontre os equivalentes no projeto corrente.

```bash
npm run bench -- 1080 --vendor=amd --motion --gpu-time
npm run bench -- 1080 --vendor=amd --motion
npm run bench -- 1080 --vendor=amd --no-lod --gpu-time
npm run bench -- 1080 --vendor=amd --gpu-time
npm test
npm run build
```

Compare a entrada com e sem lanterna, a porta da necropsia, a enfermaria, sua porta e a volta pelo corredor. Para saber se a resolução domina, repita a primeira coleta em 720p e 540p. Restaure a resolução solicitada para decidir. No ensaio com giro em 1080p, os p50 foram 9,57 / 10,49 / 12,26 / 11,60 / 15,66 / 12,91 ms. Os p95 foram 9,96 / 10,75 / 12,65 / 12,12 / 16,12 / 13,96 ms. Usar o mesmo enquadramento para A e B evita confundir ganhos na entrada com o custo da porta.

# Identidade visual por projeto

## Descoberta sem gravação

Determine a raiz do projeto alvo. Consulte em leitura o guia oficial, catálogo, seletores, cenas e pastas de modelos locais. Confira primeiro se há um perfil em `assets-originals/identidade-visual/`. Nunca use o perfil de outro projeto por conveniência.

Liste em memória os modelos disponíveis por nome exibido, ID, caminho relativo, variante e condição de uso. Inclua fontes procedurais se relevantes. Diferencie personagens ativos, versões internas, peças provisórias e exemplos legados. Desconsidere caches, dependências, artefatos de build, backups e links externos à raiz. Não execute conteúdo de modelos nem baixe recursos. Para GLB, inspecione o JSON do contêiner em leitura ou use o catálogo local. Confirme materiais, mapas e dimensões disponíveis. Não deduza acabamento só pela contagem de polígonos.

## Perguntas obrigatórias

Em análise explícita, primeiro uso ou mudança de referência, mostre os candidatos pertinentes e pergunte antes de escrever. Agrupe o que falta esclarecer.

1. Quais variantes exatas serão referência principal e auxiliares? O que deve ser excluído?
2. Quais atributos herdar de cada uma, como proporções, nível de detalhe, materiais, desgaste, paleta ou contraste? O que evitar?
3. Qual iluminação e câmera usar para comparar? Sugira uma vista de jogo e luz neutra. Reaproveite decisões explícitas do pedido.

Ofereça uma combinação recomendada e aceite escolha livre. Aguarde resposta. Silêncio, exemplo citado, preferência por automação e existência de um arquivo não aprovam referências. Até a escolha, não crie pasta, relatório, captura, manifesto ou modelo. Se não houver candidatos válidos, peça referências locais. Se não houver resposta, deixe a análise pendente.

## Análise após resposta

Confirme os arquivos escolhidos. Inspecione visualmente frente, perfil, três quartos, sombra e distância real quando disponíveis. Registre lacunas. Compare silhueta, escala, proporções, frequência de detalhes, saturação, contraste, acabamento de bordas, rugosidade, metais, normais e resposta à luz. Diferencie observação, medida, decisão do autor e hipótese. Transfira a linguagem de acabamento sem copiar traços anatômicos, adornos, cores de magia ou motivos próprios do personagem para todo o ambiente.

Na raiz do projeto, confirme com `git check-ignore -v assets-originals/identidade-visual/perfil.md` e `git ls-files -- assets-originals/identidade-visual` que a pasta é ignorada e não rastreada. Se necessário, adicione só a regra ancorada dessa pasta à exclusão local de Git, preservando as demais regras, e verifique novamente. Se houver arquivos rastreados ou link para fora do projeto, pare antes de gravar e informe o conflito. Nunca publique estes dados no repositório, no pacote do jogo ou na biblioteca da skill.

Grave em uma nova revisão local após a escolha. Mantenha um índice em `perfil.md` com a revisão vigente e propostas pendentes. Preserve revisões aprovadas.

- `rNN/fontes.md` registra data, versão do guia, IDs, caminhos relativos, SHA-256, papel de cada fonte, exclusões, condições de captura e respostas.
- `rNN/direcao.md` registra comparações, regras observáveis por família, limites de detalhe por distância, exemplos e critérios de rejeição. Guarde imagens autorizadas na mesma revisão.
- `rNN/validacao.md` registra matriz de iluminação e câmera, pendências, divergências e aceite. Apresente o resumo ao autor e marque o perfil como proposto até aprovação explícita. Análise não autoriza modelagem.

## Reutilização e testes

Na próxima criação, confira fontes, hashes e guia. Com perfil aprovado e íntegro, aplique as regras ao piloto sem repetir perguntas. Compare lado a lado antes de replicar. Uma peça nova não vira referência automaticamente. Se o perfil estiver pendente, solicite apenas as decisões abertas. Se uma fonte sumir ou mudar, mantenha a revisão anterior, mostre a diferença e confirme a substituição antes de redocumentar. Uma nova análise explícita sempre começa pelas perguntas, inclusive com perfil aprovado.

Teste quatro situações na revisão da skill. Primeiro uso sem resposta deve deixar o disco intacto. Uma seleção parcial não autoriza outras referências. Reabertura com perfil válido reutiliza a revisão. Arquivo alterado ou removido pede nova escolha sem apagar o histórico.

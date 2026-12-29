---
name: game-release
description: Executar e auditar o pipeline de distribuição existente de um jogo web, desktop ou nativo. Use para validar builds, assets, ZIPs, instaladores e funcionamento do artefato final.
metadata:
  version: "1.0.1"
---

# Validação de releases de jogos

## Descobrir o fluxo

Inspecione instruções, estado Git, manifestos, plataforma, scripts, tarefas de CI e alvo solicitado. Identifique a fonte da versão, toolchain, arquitetura e perfis. Em monorepos, trabalhe na unidade do jogo. Antes de executar um comando leia as tarefas encadeadas e separe validação, build, assinatura, bump, tags e publicação. Uma solicitação de teste local não autoriza envio a lojas, criação de tags ou assinatura com identidade de produção.

Quando faltar pipeline, não presuma Electron pelo uso de JavaScript nem ferramenta específica pelo nome de uma pasta. Se o pedido for criar scripts Electron, siga o fluxo de análise e confirmação de `electron-game-release` quando disponível. Em outras stacks, esclareça alvos, ferramentas e escopo antes de propor novos scripts.

## Gerar uma versão verificável

1. Registre revisão, estado de alterações locais, versão e alvo. Verifique lockfiles, SDKs, toolchains, dependências nativas, cook/importação de assets, caches e espaço livre. Compare a mesma configuração de produção. Use o perfil de distribuição do projeto. Preserve artefatos anteriores.
2. Confira assets a partir das referências realmente usadas em runtime, dependências indiretas e carregamento dinâmico. Inclua mapas, idiomas, áudio, animações, níveis de detalhe, shaders e decodificadores. Compare hashes declarados e origem dos derivados. Investigue divergência antes de regenerar um manifesto. Exclua fontes internas, logs, credenciais, backups e pacotes antigos.
3. Execute verificações e testes já definidos, compile e prepare uma pasta exclusiva de staging. Reutilize builds apenas com configurações compatíveis. Cronometre compilação, processamento dos assets e compressão. Compare tamanho e custo de extração. Em builds incrementais confira se a versão limpa produz o mesmo inventário.
4. Verifique versão única em metadados, executável, tela inicial e pacote. Verifique assinaturas exigidas por plataforma depois do empacotamento. Uma release assinada falha se o titular esperado ou a validação não corresponderem. Gere hashes dos artefatos finais. Não altere um executável depois de assinar.
5. Aplique a matriz abaixo e teste o artefato real instalado ou extraído fora da pasta do repositório. Em uma máquina sem ferramentas de desenvolvimento, verifique carregamento, primeiro controle, áudio, saves, migração de versão, idiomas, pausa e saída. Em atualização, preserve um save de teste e confirme compatibilidade e rollback.

| Alvo identificado | Verificações específicas |
| --- | --- |
| HTML5 e iframe | ZIP íntegro, entrada na raiz se a plataforma exigir, caminhos relativos com caixa correta, CORS, MIME de WASM, políticas de áudio e pointer lock, cache e versionamento de arquivos |
| Electron | Inspecionar ASAR, externos e binários nativos, procurar duplicação, validar processo principal e preload, testar sem acesso à árvore de origem |
| Unity ou Unreal | Revisar cenas e mapas cozidos, assets referenciados por nome, variantes removidas, plugins por arquitetura, símbolos separados e primeiro uso dos pipelines |
| Godot | Conferir preset de exportação, templates, PCK, recursos por caminho e diferenças de caixa entre sistemas |
| Mobile e lojas | Revisar identificador, versão interna e pública, permissões, orçamento de instalação, assets sob demanda, assinatura e retomada em aparelho real |

## Relatório de saída

Para cada alvo indique caminho, bytes, hash, versão, canal, arquitetura, duração, status de assinatura e testes executados. Classifique itens indisponíveis e falhas. Mantenha publicação externa como etapa separada e autorizada. Ao publicar quando solicitado, verifique a página e o download, garantindo que o binário publicado é o mesmo testado.

# Contrato dos scripts aprovados

## Estrutura

- Reaproveite a cadeia existente. Prefira tarefas separadas para validação, compilação, staging, diretório desempacotado, pacote final, assinatura, verificação e release. Ofereça uma entrada agregadora que propague códigos de erro e cronometre cada etapa. Por exemplo, um app npm pode expor `build`, `pack`, `release`, `release:signed` e `verify`. Esses nomes dependem do projeto.
- Use versões fixadas e instalação reprodutível. Calcule uma única versão por execução a partir da fonte confirmada. Sincronize manifestos e lockfiles relacionados, respeitando workspaces e versões independentes. Ofereça repetição com a mesma versão. Evite modificar fontes numa validação ou deixar incrementos parciais se a geração falhar.
- Compile uma vez por conjunto compatível de opções. Compartilhe o resultado entre pacotes compatíveis. Se houver Rust, identifique o binário auxiliar, abra o alvo e a arquitetura corretos e valide a presença do executável. Não dispare builds de todas as crates por hábito.
- Mantenha publicação remota separada. Use o modo local do empacotador, por exemplo `--publish never` no electron-builder compatível. Separe as saídas por plataforma, arquitetura, formato e versão. Em falha preserve os artefatos anteriores e logs sem segredos.

## Peso e inicialização

1. Use um staging dedicado e uma lista de inclusão. Verifique hashes quando existir mapa de assets. Rejeite caminhos externos, links que escapam da raiz e arquivos faltantes. Exclua backups, caches, segredos, arquivos de autoria e a própria saída. Restrinja limpeza a caminhos gerados verificados.
2. Inspecione main, preload e módulos carregados em execução. O [ASAR](https://www.electronjs.org/docs/latest/tutorial/asar-archives) contém o código que pode ser lido pelo sistema virtual do Electron. Escolha um único destino por asset. No electron-builder, diferencie `files`, `extraResources`, `extraFiles` e `asarUnpack`. Resolva caminhos com a API correspondente em desenvolvimento e produção. Inspecione o arquivo gerado e os diretórios externos para detectar duplicação.
3. Preserve bibliotecas nativas e binários que precisam de acesso real a disco. Reconstrua-os contra a ABI do Electron para cada alvo. Desligue o rebuild apenas se verificar que é dispensável. Mantenha dependências exclusivas do bundler fora do ambiente final. Não remova codecs, locais ou licenças sem revisar o uso.
4. Reutilize cache verificado por versão e arquitetura. Compare níveis de compressão de modelos, áudio e texturas já comprimidos medindo bytes, tempo de build, extração e primeiro quadro. Com um portable autoextraível, compare também a pasta desempacotada. Valide shaders, WASM, decodificadores, mapas, níveis de detalhe e caminhos offline.
5. No HTML5 autorizado, confirme suporte a origem relativa, entrada na raiz e independência do Electron. Não inclua Node, executáveis ou credenciais no ZIP web. Mantenha isolamento do renderer e uma ponte IPC mínima.

## Testes de aceitação

Execute os testes do projeto e a compilação com as ferramentas locais. Inspecione os arquivos nos pacotes e verifique integridade dos ZIPs. Teste abertura pelo artefato final e fora da pasta do código, com espaços e acentos no caminho. Verifique áudio após gesto, renderização, carregamento, reabertura e encerramento. Exercite arquivos obrigatórios ausentes, repetição sem incremento e falha de assinatura. Só calcule hashes finais após concluir todas as modificações. Registre limitações das plataformas indisponíveis.

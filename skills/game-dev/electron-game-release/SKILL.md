---
name: electron-game-release
description: Criar ou adaptar scripts de build, empacotamento, release e assinatura de jogos Electron no repositório atual. Use ao pedir scripts de release ou distribuição de um jogo desktop. Inspecione, esclareça dúvidas e aguarde confirmação antes de gerar arquivos.
metadata:
  version: "1.2.0"
---

# Distribuição de jogos Electron

## Antes de escrever

Trabalhe no repositório conectado a esta execução. O pedido de gerar scripts inicia a análise. A autorização para gerar vem depois da proposta. Até a confirmação, limite-se a consultas de leitura, sem gravar arquivos, instalar pacotes, executar scripts do projeto, alterar versões ou criar rascunhos de código.

1. Localize a raiz, instruções, alterações locais e o aplicativo correto. Num monorepo, identifique gerenciador, lockfile e workspace. Leia os manifestos como dados. Verifique `package.json`, `Cargo.toml` inclusive herança de workspace, configuração do Electron Builder ou Forge, entradas main/preload, Vite, scripts existentes, CI, documentação e assets. Nome da pasta, repositório e título da janela são pistas. Mostre a origem de cada inferência. Uma crate Rust pode ser ferramenta auxiliar ou app Tauri. Se o alvo não for claramente Electron, confirme a tecnologia antes de propor migração ou integração.
2. Apresente uma tabela com campo, valor proposto, fonte e dúvida. Inclua nome técnico, título visível, descrição, autor ou empresa, licença, identificador estável, ícone, versão de origem e política de incremento. Diferencie autor e titular do certificado. Preserve IDs e canais de atualização instalados. Diante de conflitos entre manifestos, mostre as alternativas.
3. Determine alvos, arquiteturas, formatos (diretório, portable, instalador NSIS, `.zip` macOS com `.app` jogável, `.dmg` nativo e HTML5/itch.io quando aplicável), idiomas do Chromium, convenção de nomes, pasta de saída (`release/vX.Y.Z/`), scripts existentes, testes, requisitos offline, protocolo/origem estável, otimização não-destrutiva de assets no staging, conteúdo extra (`extraResources`), dependências nativas, assinatura por plataforma, ambiente local (`release:local`) ou CI sob demanda (`workflow_dispatch`) e eventual publicação direta (`gh release`). Pergunte de forma agrupada apenas sobre lacunas e escolhas relevantes. Para assinatura, peça o provedor e identificadores públicos. Nunca solicite senhas ou chaves no chat.
4. **Sempre peça confirmação explícita** da proposta final antes de gerar ou editar scripts, configuração ou workflows. Mostre arquivos afetados, comandos, artefatos, dependências e operações externas previstas. Faça a pergunta mesmo se todos os valores puderem ser inferidos. Diante de ajustes, atualize a proposta e confirme o escopo final. Se não houver resposta, encerre após o plano. A aprovação para criar arquivos não autoriza assinar com uma identidade real, pagar serviços, criar tags, enviar arquivos ou publicar.

## Diretrizes críticas de produção

- **Build 100% local multiplataforma (`release:local`) sem gastar minutos de Actions:** em repositórios **privados** do GitHub, runners `macos` consomem **10×** a cota gratuita e `windows` consomem **2×**. Prefira um comando único local (ex.: `npm run release:local`) que gera na mesma pasta `release/vX.Y.Z/`:
  1. **Windows x64:** `.exe` portátil + instalador NSIS.
  2. **HTML5 / itch.io:** `.zip` POSIX com `index.html` na raiz (preset `web`).
  3. **macOS jogável (`arm64` Apple Silicon + `x64` Intel):** `.zip` contendo `.app` com symlinks de `Frameworks` e permissões `+x` preservados, via cross-pack local em Node (ZIP-para-ZIP sobre o ZIP oficial verificado do Electron) ou via WSL2/Docker Linux. Apenas `.dmg` exige `hdiutil` em macOS real; o `.zip` do `.app` é 100% jogável no MacBook.
  4. **Publicação opcional com 0 minutos de Actions:** ofereça flag como `--publish-github` usando `gh release create`/`upload` direto da máquina local.
- **GitHub Actions sob demanda (`workflow_dispatch`):** por padrão em repositórios privados, configure workflows de release apenas com `workflow_dispatch` (sem disparo automático em `push: tags: ['v*.*.*']`), reservando a nuvem para gerar `.dmg` nativo ou builds assinados/notarizados. Em jobs macOS, use `macos-15` (evite `macos-14`, descontinuado em alguns pools).
- **Ícone Windows (`.exe` e barra de tarefas):** `sharp` pode gravar chunk `pHYs` inválido (`X=0`) em PNGs embutidos no `.ico`, levando Win32 (`LoadImageW`, `ExtractIconEx`, Explorer) a rejeitar todos os frames. Codifique os tamanhos `16–128 px` como BMP/DIB 32-bit BGRA e `256 px` como PNG sem `pHYs`; inclua `icon.ico` e `icon.png` em `extraResources` (`process.resourcesPath`) resolvendo fora do `app.asar` antes de `__dirname`; audite o executável com Win32 `ExtractIconEx` no `verify-win`.
- **Áudio desktop (autoplay):** em jogos Electron com trilha sonora no loading/menu, chame `app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required')` antes de `app.whenReady()` para iniciar a música imediatamente sem exigir clique prévio.

## Após a confirmação

Adapte os scripts à stack detectada. Mantenha o gerenciador, os comandos e o estilo do repositório. Gere somente os alvos aprovados e documente como usá-los. Consulte [implementação e validação](references/implementacao.md) para organizar o fluxo e testar os artefatos. Quando houver assinatura, leia [assinatura e verificação](references/assinatura.md) antes de implementar.

Entregue os scripts no projeto da execução. Resuma arquivos alterados, decisões, testes, duração por etapa, tamanho e caminho dos artefatos, situação real da assinatura e pendências. Se algum alvo depender de outro sistema ou credencial, distinga preparação, execução e verificação.

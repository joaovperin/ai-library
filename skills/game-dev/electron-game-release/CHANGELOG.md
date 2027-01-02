# Changelog

## 1.2.0
- Adiciona fluxo 100% local multiplataforma (`release:local`) com Windows, HTML5/itch.io, macOS `.zip`/`.app` cross-pack e publicação direta via `gh release`; recomenda GitHub Actions sob demanda (`workflow_dispatch` e `macos-15`) em repositórios privados; documenta correções de ícone `.ico` no Windows (`sharp`/`pHYs`, `extraResources`, auditoria Win32 `ExtractIconEx`) e política `autoplay-policy` para áudio desktop.

## 1.1.0
- Adiciona diretrizes de protocolo app://, hardening desktop, otimização não-destrutiva de assets no staging, limpeza de ASAR/locales, smoke test automatizado e CI/CD GitHub Actions.

## 1.0.1
- Adiciona arquivo de histórico de versões (CHANGELOG.md).

## 1.0.0
- Versão inicial com inspeção, confirmação prévia e geração de scripts de build, empacotamento, assinatura e release para jogos Electron.

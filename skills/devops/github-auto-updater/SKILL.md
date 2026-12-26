---
name: github-auto-updater
metadata:
  version: "1.0.0"
description: Implementar ou revisar atualizações automáticas de aplicativos distribuídos pelo GitHub Releases, com versionamento, publicação no push da main e aviso sem confirmação. Use quando solicitado um auto-updater, não para um simples ajuste de versão.
---

# Atualizações via GitHub Releases

Identifique o repositório de distribuição, a branch, o sistema de build, a fonte da versão, os sistemas e arquiteturas suportados e o formato instalado. Respeite mecanismos de atualização já usados pelo projeto. Prefira um atualizador mantido pelo framework ou pela plataforma quando disponível. Uma instalação pela loja pode exigir o canal da própria loja.

## Publicação

- Registre no AGENTS.md do projeto que cada push na main exige versão superior, testes e release do mesmo commit. Use SemVer na interface, no pacote e na tag vX.Y.Z. Detecte tags em uso. Não recicle uma versão publicada.
- Automatize a publicação no push da main. Vincule a tag ao SHA do evento. Use permissões mínimas, serialize execuções concorrentes e torne reexecuções idempotentes. Evite commits em loop. Se a versão já foi lançada, incremente patch no build ou use a convenção do repositório.
- Teste antes de publicar. Monte a release em rascunho, envie um artefato previsível por plataforma, valide os arquivos e publique só depois. Preserve os mecanismos de assinatura do projeto. Nunca inclua tokens privados no cliente.
- Configurar o fluxo e executá-lo no remoto são operações distintas. Faça push ou publique apenas com autorização. Quando publicado, acompanhe o job, confira tag, commit, versão interna e digest do arquivo baixado. Em caso de falha, corrija a causa antes de repetir e não substitua assets de uma versão estável.

## Aplicativo

- Consulte em segundo plano a release estável mais recente do repositório configurado durante a inicialização e periodicamente com intervalo razoável. Ignore prévias, rascunhos, versões iguais ou menores. Compare versões numericamente. Limite tempo, tamanho e tentativas. Trate falta de rede, ausência de releases e rate limit sem interromper o uso.
- Confie apenas na origem prevista via HTTPS. Valide plataforma, nome, tamanho, versão e integridade antes da instalação. Prefira assinatura com chave confiável independente. O digest SHA-256 do GitHub verifica integridade e depende da confiança no repositório. Se faltar uma verificação exigida, mantenha a versão instalada.
- Para o fluxo automático solicitado, avise sem diálogo de confirmação. Preserve preferências, rascunhos, estado de bandeja e tarefas ativas. Adie reinício enquanto houver trabalho pendente. Evite executar o atualizador em testes e builds de desenvolvimento.
- Em executáveis portáteis com bloqueio de arquivo, prepare a troca no mesmo volume e espere o processo anterior encerrar. Mantenha backup, valide a inicialização e restaure se falhar. Impeça ciclos de reinstalação e trate diretórios sem permissão. Não peça elevação por padrão.

## Verificação

Teste versões iguais, anteriores, mais recentes, prerelease, ativos incorretos, hash divergente, falha de rede, atualização com alterações pendentes e recuperação. Use diretório descartável e perfis isolados para validar uma instalação real. Informe o que foi testado ao vivo e o que depende da próxima publicação. Documente onde consultar a versão, a frequência e o procedimento de recuperação.

## Detalhes para aplicativos portáteis no Windows

Antes de calcular o próximo patch, procure uma release para o mesmo SHA. Preserve a fila dos pushes e confira a ordem do histórico antes de marcar uma versão como mais recente. Não publique um commit antigo sobre a versão de um descendente.

Uma implementação possível usa o binário validado como auxiliar temporário. Confira o processo original e prepare a cópia na mesma unidade. Use sinalização de prontidão entre processos com identificador único. Só feche o app depois que o auxiliar confirmar a preparação. Troque o executável com backup, reinicie e aguarde a confirmação de que a configuração e a interface carregaram. Se o processo sair antes da confirmação, restaure o backup e bloqueie novas tentativas dessa versão. Em caso de timeout, não mate uma instância ativa. Se houver assinatura, valide a identidade esperada do editor e planeje a rotação de chaves por um canal autenticado.
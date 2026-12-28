---
name: github-auto-updater
metadata:
  version: "1.1.0"
description: Implementar ou revisar um auto-updater via GitHub Releases com publicação na main, consulta manual e periódica, aviso de nova versão e instalação por escolha do usuário.
---

# Atualizações via GitHub Releases

Identifique o repositório de distribuição, a branch, o sistema de build, a fonte da versão, os sistemas e arquiteturas suportados e o formato instalado. Respeite mecanismos de atualização já usados pelo projeto. Prefira um atualizador mantido pelo framework ou pela plataforma quando disponível. Uma instalação pela loja pode exigir o canal da própria loja.

## Publicação

- Registre no AGENTS.md do projeto que cada push na main exige versão superior, testes e release do mesmo commit. Use SemVer na interface, no pacote e na tag vX.Y.Z. Detecte tags em uso. Não recicle uma versão publicada.
- Automatize a publicação no push da main. Vincule a tag ao SHA do evento. Use permissões mínimas, serialize execuções concorrentes e torne reexecuções idempotentes. Evite commits em loop. Se a versão já foi lançada, incremente patch no build ou use a convenção do repositório.
- Teste antes de publicar. Monte a release em rascunho, envie um artefato previsível por plataforma, valide os arquivos e publique só depois. Preserve os mecanismos de assinatura do projeto. Nunca inclua tokens privados no cliente.
- Configurar o fluxo e executá-lo no remoto são operações distintas. Faça push ou publique apenas com autorização. Quando publicado, acompanhe o job, confira tag, commit, versão interna e digest do arquivo baixado. Em caso de falha, corrija a causa antes de repetir e não substitua assets de uma versão estável.

## Aplicativo

- Em cada uso para Windows, pergunte “Quer incluir a opção Iniciar com o Windows?”. Aproveite a resposta já dada no pedido. Se aprovada, deixe a opção desligada por padrão, reversível por usuário e compatível com a bandeja. Preserve a escolha existente em atualizações.
- Exiba a versão instalada nas configurações e no menu da bandeja, quando houver. Inclua um botão “Verificar atualizações” com progresso, prevenção de cliques duplicados e resultado claro para versão atual, atualização disponível ou falha.

- Consulte em segundo plano a release estável mais recente do repositório configurado durante a inicialização e periodicamente com intervalo razoável. Ignore prévias, rascunhos, versões iguais ou menores. Compare versões numericamente. Limite tempo, tamanho e tentativas. Trate falta de rede, ausência de releases e rate limit sem interromper o uso.
- Confie apenas na origem prevista via HTTPS. Valide plataforma, nome, tamanho, versão e integridade antes da instalação. Prefira assinatura com chave confiável independente. O digest SHA-256 do GitHub verifica integridade e depende da confiança no repositório. Se faltar uma verificação exigida, mantenha a versão instalada.
- A verificação automática ou manual consulta apenas metadados. Quando houver versão nova, avise uma vez por versão e mantenha a ação disponível nas configurações. Mostre a versão de destino e explique o reinício. Só baixe e instale após escolha explícita de atualizar. Ignorar o aviso, fechar a janela ou ficar ocioso mantém o app intacto. Se houver trabalho em andamento, peça nova tentativa quando terminar. Preserve preferências, rascunhos e estado da bandeja. Evite disparos reais em testes e builds de desenvolvimento.
- Em executáveis portáteis com bloqueio de arquivo, prepare a troca no mesmo volume e espere o processo anterior encerrar. Mantenha backup, valide a inicialização e restaure se falhar. Impeça ciclos de reinstalação e trate diretórios sem permissão. Não peça elevação por padrão.

## Verificação

Verifique que iniciar, consultar, adiar ou ignorar um aviso jamais baixa o instalador, troca arquivos ou reinicia o processo. Teste também a instalação escolhida, cliques repetidos, falha de download e nova tentativa. Ao migrar de atualização silenciosa, informe que o cliente anterior ainda aplica a política antiga uma última vez.

Teste versões iguais, anteriores, mais recentes, prerelease, ativos incorretos, hash divergente, falha de rede, atualização com alterações pendentes e recuperação. Use diretório descartável e perfis isolados para validar uma instalação real. Informe o que foi testado ao vivo e o que depende da próxima publicação. Documente onde consultar a versão, a frequência e o procedimento de recuperação.

## Detalhes para aplicativos portáteis no Windows

Antes de calcular o próximo patch, procure uma release para o mesmo SHA. Preserve a fila dos pushes e confira a ordem do histórico antes de marcar uma versão como mais recente. Não publique um commit antigo sobre a versão de um descendente.

Uma implementação possível usa o binário validado como auxiliar temporário. Confira o processo original e prepare a cópia na mesma unidade. Use sinalização de prontidão entre processos com identificador único. Só feche o app depois que o auxiliar confirmar a preparação. Troque o executável com backup, reinicie e aguarde a confirmação de que a configuração e a interface carregaram. Se o processo sair antes da confirmação, restaure o backup e bloqueie novas tentativas dessa versão. Em caso de timeout, não mate uma instância ativa. Se houver assinatura, valide a identidade esperada do editor e planeje a rotação de chaves por um canal autenticado.

## Manutenção da skill

Mantenha a origem desta skill em [joaovperin/ai-library](https://github.com/joaovperin/ai-library/tree/main/skills/devops/github-auto-updater). Ao melhorar a skill, aplique a mudança no repositório, incremente a versão e valide conforme o AGENTS.md da biblioteca. Com autorização, faça push ou abra um pull request. Atualize cópias instaladas a partir da versão revisada no Git. Esta rotina é independente da publicação do aplicativo.

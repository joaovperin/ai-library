---
name: github-auto-updater
metadata:
  version: "1.2.3"
description: Implementar ou revisar um auto-updater via GitHub Releases com workflow de release (push na main e disparo manual), consulta manual e periódica, aviso de nova versão e instalação por escolha do usuário.
---

# Atualizações via GitHub Releases

Identifique o repositório de distribuição, a branch, o sistema de build, a fonte da versão, os sistemas e arquiteturas suportados e o formato instalado. Respeite mecanismos de atualização já usados pelo projeto. Prefira um atualizador mantido pelo framework ou pela plataforma quando disponível. Uma instalação pela loja pode exigir o canal da própria loja.

## Publicação

- Registre no AGENTS.md do projeto que cada push na main exige versão superior, testes e release do mesmo commit. Use SemVer na interface, no pacote e na tag vX.Y.Z. Detecte tags em uso. Não recicle uma versão publicada.
- Automatize a publicação no push da main e inclua disparo manual (`workflow_dispatch`, com opções de `draft` e `prerelease`). Vincule a tag ao SHA do evento. Use permissões mínimas (`contents: write`), serialize execuções concorrentes (`cancel-in-progress: false`) e torne reexecuções idempotentes. Evite commits em loop. Se a versão já foi lançada, incremente patch no build ou use a convenção do repositório.
- Ao criar ou revisar `.github/workflows/release.yml`, use como base o template em [`references/release-workflow.yml`](references/release-workflow.yml) e adapte runner, leitura da versão, comandos de teste/build, assinatura via secrets (exigindo falha imediata quando o atualizador valida assinatura) e nome previsível do artefato.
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

Inclua um teste de integração que execute o aplicativo empacotado em processo próprio, com o mesmo runtime e os mesmos arquivos entregues ao usuário. Use o caminho de consulta de produção para acessar a API HTTPS real, comparar a tag estável esperada e validar os metadados do artefato. O teste deve terminar com resultado verificável, sem modificar o perfil, abrir a interface, baixar instaladores ou reiniciar o aplicativo. Não herde credenciais de publicação. Simulações, consultas por outro cliente HTTP e chamadas por reflexão dentro de um shell podem ocultar falhas do executável.

Antes de publicar, repita o teste com o arquivo do rascunho após verificar sua integridade. Se falhar, identifique a etapa e corrija a causa antes de publicar. Em um canal novo sem versão estável, teste a resposta de ausência de release e confira a primeira versão assim que estiver publicada. Depois da publicação, confira o arquivo distribuído e a descoberta da nova tag. Se o cliente anterior estiver impossibilitado de consultar atualizações, documente a substituição manual com backup e preservação do perfil.

Distinga falhas de TLS, tempo limite, rede, limite de consultas e metadados inválidos. Mostre orientações úteis e mantenha dados privados fora dos diagnósticos. Teste também a rejeição de uma tag ou artefato inesperado.

Verifique que iniciar, consultar, adiar ou ignorar um aviso jamais baixa o instalador, troca arquivos ou reinicia o processo. Teste também a instalação escolhida, cliques repetidos, falha de download e nova tentativa. Ao migrar de atualização silenciosa, informe que o cliente anterior ainda aplica a política antiga uma última vez.

Teste versões iguais, anteriores, mais recentes, prerelease, ativos incorretos, hash divergente, falha de rede, atualização com alterações pendentes e recuperação. Use diretório descartável e perfis isolados para validar uma instalação real. Informe o que foi testado ao vivo e o que depende da próxima publicação. Documente onde consultar a versão, a frequência e o procedimento de recuperação.

## Detalhes para aplicativos portáteis no Windows

Para .NET Framework, confira o framework de destino efetivo no processo do aplicativo. Com compilação direta pelo `csc.exe` e alvo 4.8, declare `[assembly: System.Runtime.Versioning.TargetFramework(".NETFramework,Version=v4.8")]` no assembly de entrada e verifique `AppDomain.CurrentDomain.SetupInformation.TargetFrameworkName` em teste. Em projetos que já geram o atributo, configure o alvo no projeto e evite duplicá-lo. Deixe o Windows escolher o protocolo TLS conforme a [orientação da Microsoft](https://learn.microsoft.com/dotnet/framework/network-programming/tls). Atribuir `SecurityProtocolType.SystemDefault` sem definir o alvo pode falhar em modo legado. Teste a distribuição portátil sem configurações auxiliares que não façam parte do pacote. Preserve a validação dos certificados.

Antes de calcular o próximo patch, procure uma release para o mesmo SHA. Preserve a fila dos pushes e confira a ordem do histórico antes de marcar uma versão como mais recente. Não publique um commit antigo sobre a versão de um descendente.

Uma implementação possível usa o binário validado como auxiliar temporário. Confira o processo original e prepare a cópia na mesma unidade. Use sinalização de prontidão entre processos com identificador único. Só feche o app depois que o auxiliar confirmar a preparação. Troque o executável com backup, reinicie e aguarde a confirmação de que a configuração e a interface carregaram. Se o processo sair antes da confirmação, restaure o backup e bloqueie novas tentativas dessa versão. Em caso de timeout, não mate uma instância ativa. Se houver assinatura, valide a identidade esperada do editor e planeje a rotação de chaves por um canal autenticado.

## Manutenção da skill

Mantenha a origem desta skill em [joaovperin/ai-library](https://github.com/joaovperin/ai-library/tree/main/skills/devops/github-auto-updater). Ao melhorar a skill, crie uma branch de trabalho, incremente a versão e valide conforme o AGENTS.md da biblioteca. Nunca faça commit ou push diretamente na `main` da biblioteca. Com autorização, envie a branch e abra uma PR para `main` com o motivo, as mudanças e os testes. Atualize cópias instaladas após o merge da PR. Esta rotina é independente da publicação do aplicativo.

# 2026-12-29 · missão restaurada incompleta · save-01

Ficha anonimizada do laboratório de referência. Rótulos de execução e caminhos do jogo foram omitidos para publicação.

## Contexto e sintoma

Ao recarregar o jogo após salvar dois moradores, a missão voltava a aparecer como aceita. A aprovação exigia restaurar a missão concluída, perder a primeira defesa de propósito, reiniciar, vencer as ondas e receber a recompensa uma única vez. A investigação tinha autorização local. Mantivemos as regras de combate e a dificuldade de cada variante.

## Reprodução

Windows nativo com Chrome e Linux x64 no Docker com Chromium, WebGL por software, 2 CPUs e 8 GiB por lote. Um worker por contêiner. Os lotes usaram cópias separadas do jogo. Na primeira reprodução, o teste esperava 800 ms e recarregava a página depois de a interface reconhecer os dois moradores. Uma captura de diagnóstico após a recarga indicou apenas um resgate. O cenário usou um perfil DEV descartável.

## Hipótese e isolamento

- A. A condição final precisa apenas de mais tempo depois de recarregar. A hipótese perde força se o jogo já tiver restaurado um registro anterior.
- B. O jogo ainda grava a campanha quando o teste recarrega. Se a transação já confirmar a campanha e o diário corretos antes da navegação, investigue restauração e seleção do slot.
- C. A espera assíncrona encerra ao receber a promessa. Um predicado que sempre resolve falso deve chegar ao timeout se a espera estiver correta.

## Mudança

| ID | Abordagem | Prós | Contras e reversão |
| --- | --- | --- | --- |
| A | Esperar até 60 s pela missão concluída após recarregar | Diagnóstico simples e sem integração ao banco | Não altera o registro persistido. Remover a espera adicional |
| B | Consultar o banco do perfil DEV em transação somente leitura antes do reload | Confere o checkpoint exato | Depende do esquema. Isolar a consulta em um helper testável |
| C | Usar polling sobre o resultado resolvido e conferir a segunda tentativa de defesa | Evita aceitar uma promessa pendente ou uma defesa anterior | Leituras adicionais. Conservar o teste negativo ao trocar de runner |

## Evidência

A primeira rodada com as ações de navegação agrupadas falhou nas seis variantes Linux durante a verificação pós-recarga. Em uma sonda isolada, o predicado assíncrono que resolvia falso terminou imediatamente com falso. Depois de corrigir a espera, a gravação dos moradores levou de 2,22 a 4,71 s. A segunda defesa levou de 2,23 a 4,24 s para aparecer no registro. Seis variantes passaram em cada ambiente. Em Linux os casos completos variaram de 157,77 a 212,25 s. São variantes diferentes com concorrência variável, insuficientes para recomendar um p95 por caso.

## Decisão

Rejeitamos a abordagem A e adotamos B junto com C. A espera inicial pela promessa ficou superada. A confiança é alta no diagnóstico do predicado, reproduzido em isolamento. A frequência de falha em outras versões continua incerta.

Quando o HUD avançar antes da recarga, conferir o checkpoint gravado da campanha ativa, aguardar o resultado resolvido, preservar a prova de restauração e investigar outra causa se o estado correto já tiver sido confirmado. Revalidar ao alterar o armazenamento ou atualizar o runner.

Próxima prova independente — simular término abrupto antes da confirmação e documentar qual progresso o produto promete recuperar.

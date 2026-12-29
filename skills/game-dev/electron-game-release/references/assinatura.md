# Assinatura de distribuição

Determine plataforma, empacotador e versão. Consulte a documentação da versão instalada e o provedor escolhido. Um build local sem assinatura deve ser identificável. Em uma release que exige assinatura, falhe se faltarem credenciais, timestamp, assinatura válida ou titular esperado. Preserve o último pacote verificado.

## Windows

- Confirme Authenticode e a identidade esperada. Verifique se o provedor usa certificado no repositório do Windows, token, serviço gerenciado ou arquivo PFX autorizado pelo emissor. Evite seleção arbitrária quando houver vários certificados. Um certificado local de testes não confere confiança pública. A assinatura válida não garante ausência de alertas de reputação.
- No [electron-builder](https://www.electron.build/v26/docs/features/code-signing/code-signing-win/), configure apenas a modalidade compatível com o provedor. Valide as opções no esquema instalado. Para certificados em arquivo, documente apenas os nomes de variáveis aplicáveis como `WIN_CSC_LINK` e `WIN_CSC_KEY_PASSWORD`, fornecidas pelo cofre ou ambiente privado do build. Para o serviço gerenciado, confirme endpoint, conta, perfil e identidade de execução. Prefira identidade federada quando suportada. Mantenha credenciais fora de argumentos visíveis, pacote, logs, cache e controle de versão.
- Integre a assinatura na fase correta. Finalize ícones e recursos primeiro. Assine os executáveis próprios internos antes de empacotar e o instalador ou portable externo ao final. Preserve assinaturas de terceiros. Use SHA-256 e carimbo de tempo RFC 3161 do provedor. Um ZIP deve conter os binários já assinados.
- Execute [SignTool](https://learn.microsoft.com/en-us/windows-hardware/drivers/devtest/signtool) com `verify /pa /all /v /tw` em cada executável exigido, inclusive nos extraídos. Trate avisos como falhas na verificação obrigatória. Confira cadeia, titular esperado e timestamp. Gere checksums após a assinatura. Teste a recusa de uma release sem a configuração necessária sem consumir operações pagas.

## Outros alvos

Para macOS, confirme identidade Developer ID, entitlements, hardened runtime, notarização e stapling nos formatos aplicáveis. Verifique com codesign, spctl e stapler conforme o artefato. Para Linux, use o esquema do formato e do canal de distribuição escolhidos. Distingua assinatura de pacote, assinatura de repositório e manifesto de checksums. Não declare um alvo verificado apenas por gerar configuração em outro sistema.

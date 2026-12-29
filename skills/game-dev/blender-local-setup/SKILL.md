---
name: blender-local-setup
description: Configurar ou diagnosticar Blender local no Windows, complemento MCP for Blender, clientes Codex e Antigravity, atalho e teste de conexão. Usar também quando o pré-voo 3D indicar componente ausente.
metadata:
  version: "1.0.1"
---

# Blender local com MCP

## Pré-voo para outras skills

Antes de planejar modelos 3D, separe quatro estados. Confira o executável, o complemento habilitado, a definição no cliente atual e a conexão com a cena. Teste uma leitura com `get_scene_info`. Uma porta aberta ou a lista de ferramentas sozinha não confirma o acesso. Se tudo funcionar, informe a versão e reutilize. Se só a janela estiver fechada, sugira abrir **Blender MCP local**. Se faltar algum componente, ofereça instalar ou configurar apenas o necessário com esta skill. Prossiga com etapas independentes.

Nunca crie modelos do zero no Blender. Use modelos existentes para inspeção, ajustes finos e validação. Preserve o original e cenas abertas. Uma só pessoa ou agente edita cada cópia. Não use geração ou renderização em nuvem para testar a ponte.

Após confirmar a conexão, use $blender-fine-tuning para inspecionar e ajustar cópias de modelos existentes. Para lotes, feche o painel de atualização automática se ele solicitar capturas repetidas. Não autorize ferramentas adicionais durante a configuração.

## Instalação no Windows

Aplique somente alterações autorizadas. Se o pedido for apenas diagnóstico, permaneça em leitura. Testado com Blender 5.3.1 e MCP for Blender 2.7.1. Em outro sistema, indique a incompatibilidade dos passos Windows antes de adaptar. Consulte [Blender](https://www.blender.org/download/), [complemento comunitário](https://github.com/ahujasid/mcp-for-blender) e [Codex MCP](https://developers.openai.com/codex/mcp/).

1. Localize o binário com `Get-Command blender.exe`, atalhos, Steam ou diretório de instalação. Confirme com `--version`. Se faltar, confira `winget show --id BlenderFoundation.Blender -e --source winget` e instale com `winget install --id BlenderFoundation.Blender -e --source winget` ou use o instalador oficial. Preserve instalações funcionais. Use Python 3.12 isolado. Com uv disponível, siga os comandos abaixo. Sem uv, use o módulo venv de uma instalação Python compatível.
2. Defina $skill como a pasta absoluta desta skill, $exe como o caminho confirmado e $version como major.minor do Blender. Verifique a disponibilidade de 9876 com Get-NetTCPConnection. Não encerre processos de terceiros. Para reaproveitar uma porta ocupada, confirme que pertence à sessão pretendida.
3. Faça cópia de segurança das preferências, do complemento, do atalho e das configurações que serão modificadas. Não sobrescreva configuração divergente nem grave preferências enquanto houver edição do usuário sem combinar a janela de manutenção. Confira cada código de saída e pare a etapa em caso de erro.

```powershell
$base = Join-Path $HOME '.local/share/blender-mcp'
$python = Join-Path $base 'venv/Scripts/python.exe'
$addons = Join-Path $env:APPDATA "Blender Foundation/Blender/$version/scripts/addons"
$env:PYTHONUTF8 = '1'
$env:BLENDERMCP_NO_UPDATE_CHECK = '1'
# Apenas quando o ambiente, pacote e complemento correspondentes faltarem
uv venv --python 3.12 "$base/venv"
uv pip install --python $python 'mcp-for-blender==2.7.1'
& $python -m blender_mcp install-addon --addons-dir $addons
& $exe --background --disable-autoexec --python-exit-code 1 --python "$skill/scripts/preferences.py" -- configure
```

Para auditar, omita `-- configure`. O script consulta preferências sem abrir o arquivo de trabalho. Mantenha acesso remoto e telemetria desligados e a conexão sob demanda. O socket aceita comandos de processos locais sem autenticação. O modo seguro protege somente chamadas pelo cliente MCP.

## Clientes e atalho

Confira apenas nome e estado com `codex mcp get blender --json | ConvertFrom-Json | Select-Object name,enabled`. Se a entrada faltar, use o comando a seguir. Para Antigravity, use a interface de gerenciamento MCP do perfil ativo. Cadastre somente a entrada blender. Se o cliente exigir JSON, forneça o objeto de configuração ao usuário para importar pela interface. Não imprima credenciais. Use os mesmos valores de command, args e env do Codex. O comando é o caminho absoluto de $python, os argumentos são uma lista com -m e blender_mcp e cada variável é uma string.

```powershell
codex mcp add blender --env BLENDER_HOST=127.0.0.1 --env BLENDER_PORT=9876 --env BLENDER_MCP_SAFE_MODE=1 --env BLENDER_MCP_DISABLE_TELEMETRY=1 --env BLENDERMCP_NO_UPDATE_CHECK=1 --env PYTHONUTF8=1 -- $python -m blender_mcp
```

Copie o arquivo revisado `scripts/connect.py` para a pasta local $base quando faltar. Se já houver uma cópia diferente, revise-a antes de substituir. Resolva a área de trabalho pelo Windows para respeitar OneDrive. Confira destino e argumentos de atalhos existentes antes de qualquer gravação.

```powershell
$link = Join-Path ([Environment]::GetFolderPath('DesktopDirectory')) 'Blender MCP local.lnk'
if (-not (Test-Path -LiteralPath $link)) {
    $shortcut = (New-Object -ComObject WScript.Shell).CreateShortcut($link)
    $shortcut.TargetPath = $exe
    $shortcut.WorkingDirectory = $base
    $shortcut.Arguments = '--disable-autoexec --python "' + (Join-Path $base 'connect.py') + '"'
    $shortcut.Save()
}
```

## Aceite e recuperação

Abra pela configuração do atalho em uma instância de teste isolada, oculta para diagnóstico automático. Verifique PID e escuta apenas em 127.0.0.1. Recarregue o cliente ou abra nova sessão quando necessário. Use `get_scene_info`, depois `look` em uma malha existente. Para teste reversível autorizado, mova a cópia 1 cm e restaure a posição, confirmando por leitura. Não salve a cena. Confirme que a porta é liberada ao encerrar a instância de teste. A versão interna do complemento pode diferir da versão do pacote. Compare o arquivo instalado com o fornecido pelo pacote. Registre versões, cliente, resultado e falhas. Se a configuração falhar, restaure somente os itens modificados usando os backups e valide os demais servidores. Não remova instalações preexistentes.

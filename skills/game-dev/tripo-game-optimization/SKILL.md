---
name: tripo-game-optimization
description: Otimizar modelos do Tripo3D para jogos pelo MCP do Tripo Studio. Use para retopologia, redução de polígonos e preparo de GLBs, LOD, instâncias e texturas.
metadata:
  version: "1.1.1"
---

# Otimização de modelos Tripo3D

## Antes de planejar um modelo 3D

Se usar o MCP do Tripo, confira a sessão logo no início com uma leitura gratuita de um modelo próprio ou da lista de presets. Se o serviço faltar ou exigir autenticação, peça imediatamente a conexão e o login oficial no cliente atual. Nunca peça tokens. Repita a leitura após a confirmação. Agentes e clientes podem ter sessões distintas. Recupere tarefas pelo ID sem repetir submissões pagas. Login não autoriza gastos. Dispense login para trabalho exclusivamente local.

Confira o Blender local e o MCP dele separadamente. Teste uma leitura da cena sem modificá-la. Se faltar o aplicativo, complemento ou conexão, sugira usar $blender-local-setup para instalar ou configurar apenas o que falta. Se já estiver configurado, sugira abrir o atalho Blender MCP local e repita a leitura. Para ajustes, inspecione a malha por nome e valide a mesma pose na exportação final. Não instale nem altere configurações sem autorização. Continue as etapas independentes e use a linha de comando local para lotes reproduzíveis quando adequada.

Nunca use Blender para criar um modelo do zero. Prefira o MCP local para ajustes finos em modelos existentes quando a inspeção justificar. Agentes autorizados podem ajudar na revisão, com um único editor por cena. Preserve a cena aberta, trabalhe em uma cópia isolada e compare antes e depois no motor. Registre o defeito, o ajuste e o resultado.

Para ajustes de um modelo existente, use $blender-fine-tuning. Confira a malha reimportada, inclusive a capa em poses extremas. Ao integrar clipes, implemente no código a suavização do giro visual pelo arco curto apenas na locomoção livre, com tempo de quadro e sem reiniciar a passada por tecla. Em ataque, habilidade, esquiva, dano e mira travada, alinhe imediatamente ao alvo real. Teste inversões e interrupções sem alterar física, câmera ou hitboxes.

## Escolher o caso

Use o servidor de Tripo Studio conectado ao cliente atual. Qualquer projeto pode usar este procedimento sem scripts do repositório. Antes da geração, escolha um exemplar pelo risco visual e de execução.

| Classe | Exigir no protótipo | Teste no jogo |
| --- | --- | --- |
| Herói ou item inspecionável | Silhueta, perfil, UVs, densidade focal e material em close | Câmera mínima, mãos, recortes e reflexos rasantes |
| Kit modular ou prop repetido | Dimensões, pivô de encaixe, material reutilizável, ausência de base | Cópias por setor, luz nas emendas, colisão e memória |
| Vegetação e materiais finos | Máscaras, espessura e orientação coerentes | Contraluz, vento, bordas dos mipmaps e overdraw |
| Personagem | Anatomia coerente, pose compatível, separação de membros e deformação | Rig, olhos, dedos, poses extremas, roupas e sombras |
| Fundo ou cenário distante | Perfil reconhecível e cor média estável | Movimento, troca de LOD e leitura contra o céu |

## Verificar Tripo antes de operar

Descubra as ferramentas do servidor MCP do Tripo Studio já configurado no cliente. Confira o esquema atual e faça uma consulta de leitura sem custo, por exemplo a consulta do modelo informado. Se não houver consulta aplicável, valide a disponibilidade pelo catálogo e pelo estado da conexão. A presença de arquivos da skill não comprova acesso ao serviço. Se o servidor, a sessão ou a ferramenta necessária estiver indisponível, peça ao usuário para configurar, autenticar ou reconectar o MCP do Tripo e verifique novamente antes de prosseguir. Não peça credenciais no chat, não improvise chamadas diretas de API e não substitua o provedor.

Use os nomes e campos efetivamente disponíveis. Siga as instruções do servidor e, quando instalada, a skill `tripo-studio-mcp` para operações, transferências e créditos. Identifique plano, custo por operação e extras. Esclareça custos ou envio de arquivos privados ainda não autorizados antes de submeter. Registre os IDs recebidos. Em caso de timeout, consulte a tarefa original antes de considerar nova cobrança. Não registre links temporários nem tokens no repositório.

## Inspecionar antes de gastar créditos

1. Localize o modelo por ID e versão no MCP. Se só houver arquivo local, confirme a necessidade e autorização de envio ao Tripo. Para uma inspeção puramente local use o pipeline GLB disponível sem transferir o arquivo. Registre modelo de origem, custo atual de geometria, mapas, materiais, animações e cópias por passagem de câmera e sombra.
2. Use retopologia, segmentação e redução do MCP apenas quando necessárias ao objetivo. Se houver `tripo_smart_low_poly_model`, confirme parâmetros compatíveis e modelo de origem. Para uma edição parcial, consulte o catálogo do modelo segmentado e confira os nomes de partes antes de enviar. Preserve o ID original e use o novo ID de cada etapa bem-sucedida na seguinte. Em seleção ambígua, esclareça a parte com o usuário.
3. Compare uma cópia simplificada e o original com a mesma câmera. Ajuste a densidade pelo tamanho projetado. Preserve curvas, silhueta, negativos, juntas e peças interativas. Confira os triângulos exportados e as divisões de vértices por UV ou normal. Antes do bake, fixe a triangulação e a base tangente da malha de destino. Compare normais e oclusão com a referência densa sob iluminação móvel. Em rigs valide pesos, poses extremas e morph targets.
4. Exporte a versão aprovada pelo MCP. Prepare derivados locais em separado. Avalie KTX2/Basis conforme suporte do motor e decodificação offline. Preserve albedo em sRGB e dados lineares. Compare mipmaps, brilho, costuras, memória após upload e tempo para primeira aparição. Reutilize materiais e texturas.
5. Gere LOD antes da partida a partir da versão final de cada GLB. Verifique hash, índices e vértices. Se a redução for incompatível com o rig ou deformações, preserve a malha. Teste transições pela cobertura em pixels, inclusive sombras e giros rápidos. Compare instâncias por região com cópias independentes, mantendo descarte de objetos ocultos e colisores simples. Verifique interiores e superfícies finas antes de habilitar descarte de faces traseiras.
6. Meça CPU e GPU com e sem o derivado, na mesma resolução e quantidade de cópias. Registre p50, p95 e p99 de tempo de quadro quando disponíveis, chamadas, triângulos, memória, tamanho, IDs, custo e artefatos visuais. Se o gargalo for por pixel, investigue materiais e pós antes de investir em nova geração. Promova somente resultados validados e autorizados.

## Manter o lote recuperável

- Separe tarefas de referência, malha, retopologia, texturização, rig e exportação. Faça apenas as solicitadas. O ID da tarefa de geração, o do modelo e o da exportação têm funções distintas. Use o campo correspondente devolvido pelo MCP em cada passo.
- Para vistas múltiplas, relacione o rótulo real de cada imagem com frente, lateral ou traseira. Não confie na ordem de chegada. Confirme escala, perspectiva, orientação e o mesmo sujeito. Se duas vistas se contradisserem, resolva antes de gastar créditos.
- Use o mecanismo autorizado de transferência do MCP, confira tamanho, tipo e validade. Em expiração, recupere o mesmo resultado. Não trate um arquivo de preview como o modelo final. Valide a estrutura, imagens embutidas e referências externas antes de importar.
- Limite tentativas ao orçamento aprovado. Se o serviço estiver indisponível ou a conta não tiver acesso à operação, informe a etapa, o último estado seguro e o ID. Retome pelo histórico, sem repetir cobranças. Nunca assuma que uma opção ausente é gratuita.
- Entregue uma ficha por variante com IDs, função visual, formato, unidade, eixos, versão, hash, custo conhecido, triângulos após importação, materiais, memória de textura e resultado da comparação. Indique o que só pode ser conferido no motor ou equipamento indisponível.

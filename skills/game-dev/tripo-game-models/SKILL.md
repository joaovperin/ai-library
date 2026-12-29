---
name: tripo-game-models
description: Gerar modelos 3D de jogo com Tripo3D por texto, imagem ou múltiplas vistas via MCP do Tripo Studio, com orçamento de geometria, materiais PBR e exportação GLB.
metadata:
  version: "1.1.1"
---

# Modelos de jogo com Tripo3D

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

## Preparar e gerar

1. Identifique uso, escala, pivô, interação, rig, distância mínima, tamanho projetado, número de cópias, sombras, GPU e tempo disponível por quadro. O orçamento de 120 FPS é 8,33 ms para a cena inteira. Defina um exemplar de teste e critérios de aprovação antes de gerar um lote.
2. Escolha a operação de texto, imagem ou múltiplas vistas do MCP conforme a referência. Descreva um único objeto completo e a silhueta, materiais, simetria e partes móveis. Evite chão, sombras da foto e iluminação fixa no albedo. Em múltiplas vistas, confira a orientação de cada imagem pelo resultado identificado e pelo conteúdo. Use somente vistas consistentes do mesmo objeto.
3. Compare as opções de topologia realmente disponíveis no modelo selecionado. Prefira quads para editar loops, juntas ou UVs quando útil. Estime dois triângulos por quad comum e meça após exportar. Preserve recortes, rodas e tubos. Use normal map para detalhe raso quando a economia de geometria compensar a amostragem. Revise densidade de texels e quantidade de materiais antes de autorizar texturização adicional.
4. Submeta um protótipo pelo MCP. Registre versão do modelo gerador, parâmetros, ID e custo efetivo quando retornado. Consulte o estado conforme o intervalo recomendado. Na falha ou expiração, reporte a causa segura e o ID. Se a tarefa terminar com sucesso, selecione o modelo retornado. Para exportação GLB, acompanhe a tarefa de exportação até obter o arquivo correto. Se um link expirar, renove o acesso ao mesmo resultado.
5. Preserve o original em uma área de revisão. Confira escala, orientação, pivô, materiais, normais, UVs, partes, animações solicitadas e contagem real de triângulos. Teste câmera próxima, movimento e várias instâncias sob luz rasante. Registre arquivos, hashes, tempos e pendências. Para derivar versões de distribuição use `tripo-game-optimization`. Evite substituir um modelo aprovado ou repetir cobranças em lote sem autorização.

## Manter o lote recuperável

- Separe tarefas de referência, malha, retopologia, texturização, rig e exportação. Faça apenas as solicitadas. O ID da tarefa de geração, o do modelo e o da exportação têm funções distintas. Use o campo correspondente devolvido pelo MCP em cada passo.
- Para vistas múltiplas, relacione o rótulo real de cada imagem com frente, lateral ou traseira. Não confie na ordem de chegada. Confirme escala, perspectiva, orientação e o mesmo sujeito. Se duas vistas se contradisserem, resolva antes de gastar créditos.
- Use o mecanismo autorizado de transferência do MCP, confira tamanho, tipo e validade. Em expiração, recupere o mesmo resultado. Não trate um arquivo de preview como o modelo final. Valide a estrutura, imagens embutidas e referências externas antes de importar.
- Limite tentativas ao orçamento aprovado. Se o serviço estiver indisponível ou a conta não tiver acesso à operação, informe a etapa, o último estado seguro e o ID. Retome pelo histórico, sem repetir cobranças. Nunca assuma que uma opção ausente é gratuita.
- Entregue uma ficha por variante com IDs, função visual, formato, unidade, eixos, versão, hash, custo conhecido, triângulos após importação, materiais, memória de textura e resultado da comparação. Indique o que só pode ser conferido no motor ou equipamento indisponível.

---
name: comfyui-local
description: Usar ComfyUI local para criar e validar assets de jogos com workflows existentes. Abrange referências, texturas, objetos 3D, áudio e lotes retomáveis sem depender de caminhos ou nós fixos.
metadata:
  version: "1.0.0"
---

# ComfyUI para produção de jogos

## Identificar a instalação

1. Descubra ferramentas MCP do ComfyUI, cliente local do projeto, instruções, workflows e configuração. Prefira a integração já usada. Se precisar da API local, confirme endereço e raiz de entrada e saída. Não presuma host, porta, nome de pasta, GPU ou acesso remoto. Não exponha credenciais nem envie arquivos privados a outro servidor.
2. Consulte disponibilidade, fila, modelos e classes de nós em modo de leitura. Verifique dependências e licença de uso dos assets. Antes de instalar modelos ou nodes ausentes, informe função, origem, custo de disco e VRAM, compatibilidade e alternativa. Aguarde autorização para instalar. Não reinicie um servidor ocupado.
3. Consulte [execução e recuperação](references/execucao.md) para editar cópias, acompanhar tarefas e recuperar lotes. Antes de gerar, estabeleça objetivo visual, quantidade, orçamento e direitos sobre as referências. Valide um exemplar no jogo antes de multiplicar a produção.

## Escolher o fluxo

- **Referência ou imagem.** Fixe enquadramento, paleta, iluminação, escala e elementos obrigatórios. Guarde a seed do exemplar aprovado e altere uma variável por comparação. Para objetos, use fundo limpo e contorno completo. Valide proporção, perfil de cor, margens, canal alpha e leitura no tamanho final.
- **Texturas.** Prepare albedo sem sombras de iluminação fixa, normal com convenção conferida no importador, rugosidade, metalicidade e oclusão coerentes. Compare em mosaico com costuras no centro e em superfície curva. Teste luz rasante, mipmaps distantes, escala de texels e cintilação em movimento. Evite padrões espelhados óbvios. Confira linearidade dos mapas de dados, filtragem e orçamento de memória.
- **Modelos.** Leia [produção 3D](references/modelos3d.md) antes de gerar malha, alterar decimação ou bake. Se o pedido for apenas reduzir um GLB existente, prefira inspeção local e derivados preservando a origem.
- **Áudio.** Identifique evento, duração, canais, taxa de amostragem, loop, headroom e nível relativo. Use somente a modalidade solicitada e materiais autorizados. Teste clique de loop, inteligibilidade, codec e latência no motor. Compare memória decodificada e streaming para arquivos longos.

## Entrega

Separe originais, protótipos e derivados de produção. Entregue lista por asset com versão do workflow, modelo, seed quando aplicável, ID, caminhos relativos, hashes, medidas e restrições de licença conhecidas. Registre falhas sem substituir saídas aprovadas. Atualize o catálogo do projeto somente quando fizer parte da tarefa.

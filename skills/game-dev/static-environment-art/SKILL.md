---
name: static-environment-art
description: Planeje, modele e valide objetos estáticos de jogos 3D, vegetação, conjuntos rurais e cenários modulares. Use para peças de cenário, substituição de protótipos e lotes instanciados. Use também para analisar modelos existentes, escolher referências com o autor e manter a identidade visual local. Personagens podem ser referência. Não produza personagens, rig ou áudio.
metadata:
  version: "1.1.0"
---

# Objetos estáticos de cenário

Comece pelo pedido, guia de arte do projeto, convenções de escala, ficha técnica, catálogo, área de teste e orçamento real de renderização. Para Unbound Legends consulte também [identidade do Vale](references/vale.md). Preserve instruções explícitas e decisões já tomadas. Anote como proposta cada escolha sem aprovação prévia.

## Primeiro passo em toda execução

Siga o [protocolo de identidade local](references/identidade.md) antes de registrar o inventário, alterar ANDAMENTO ou produzir peças. No modo análise e na primeira execução, faça apenas descoberta em leitura e pergunte ao autor quais modelos e características devem orientar a arte. Aguarde as respostas antes de criar qualquer documento de identidade. No modo análise encerre após apresentar o resultado. Em produção posterior use o perfil aprovado e sinalize mudanças nas fontes.

## Sequência de trabalho

1. **Inventário e autorização.** Identifique peças originais, referências autorizadas, usos, efeitos existentes, áreas proibidas, versão de origem e destino. Separe a família em peças únicas, conjuntos e elementos repetidos. Registre em ANDAMENTO o estado, responsável, evidência e próximo passo de cada lote. Use a [ficha e os ciclos](references/revisao.md) antes da produção em série.
2. **Pré-voo.** Confirme ferramentas locais disponíveis, espaço, unidades, licença, formato de entrega e possibilidade de desfazer a troca. Preserve uma cópia reutilizável dos protótipos em diretório ignorado, com dependências, instruções e revisão. Abra uma amostra dessa cópia antes de retirar as referências antigas. Não inclua o backup no pacote do jogo.
3. **Protótipo.** Em N1 delimite volume, apoio e área de passagem. Em N2 separe os materiais, prove a silhueta, assimetria, frente, costas e escala ao lado do protagonista. Em N3 refine encaixes, degradês, desgaste e leitura de longe. Compare com a câmera de jogo e registre as decisões em uma prancha ou captura por família. Respeite a etapa autorizada pelo autor. Em trabalho autônomo já autorizado faça a comparação técnica antes de replicar e sinalize o aceite artístico pendente.
4. **Produção local.** Escolha modelagem em Blender, geometria paramétrica reproduzível ou fluxo local autorizado pelo projeto. Guarde a fonte editável, medidas, semente e versão do gerador. Use malhas indexadas e normais coerentes. Escolha UV, texturas, PBR ou cor por vértice conforme o perfil visual, o detalhe legível e o orçamento. Para peças modulares, valide encaixes com duas cópias e rotações diferentes. Exporte sem esqueleto, clipes, som, câmeras ou luzes.
5. **Distribuição e integração.** Consulte [lotes e desempenho](references/lotes.md). Use uma cena piloto com poucos exemplares e inspecione frente, perfil, vista de cima e distância de jogo. Corrija o gerador e regenere o lote se o problema for estrutural. Troque a fonte antiga só após validar o piloto. Preserve IDs de gameplay, pivôs de partículas, consultas de terreno, marcadores, colisões, oclusão e qualidade gráfica.
6. **Verificação e entrega.** Execute os ciclos de geometria, cena, uso e carga da ficha. Informe o que foi medido, o que é estimativa, falhas remanescentes, localização do backup e roteiro de teste. Deixe reutilizáveis as peças sem lógica de missão ou dependências de interface. Atualize o andamento e distinga integração técnica de aceite visual.

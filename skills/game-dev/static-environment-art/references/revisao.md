# Ficha reproduzível e ciclos de validação

Preencha por ID ou grupo de variações com o mesmo contrato.

| Campo | Registro esperado |
|---|---|
| Origem | ID estável, família, revisão, autoria, licença e referência |
| Forma | Dimensões XYZ em metros, frente, pivô, altura do solo, encaixes e margem |
| Aparência | Silhueta, materiais, paleta, variações e escala de referência |
| Distribuição | Região, quantidade, semente, espaçamento, inclinação, exclusões |
| Orçamento | Triângulos por peça, instâncias, lotes, memória, materiais, LOD |
| Entrega | Fonte editável, runtime, backup, capturas, testes, limites e decisão |

1. Geometria. Confirme valores finitos, dimensões positivas, índices válidos, ausência de faces degeneradas, normais, orientação e suporte. Confira escala e cores após reimportação. Registre exceções como folhas de dupla face e interseção prevista com solo.
2. Piloto visual. Capture vistas frontal, lateral e 3/4, escala humana e distância de jogo. Compare uma silhueta em sombra e sob luz. Verifique costuras, repetição, brilho, contraste e leitura. Corrija e repita até resolver defeitos observados.
3. Jogo. Entre e saia da área, gire a câmera, percorra trilhas, teste bloqueio de visão, interações, pausa, perfis baixo e alto e reinício. Confira o contorno transformado da peça, além do pivô, contra a largura das rotas e a margem do maior corpo jogável. Registre quantidades planejadas, descartadas e efetivas por setor. Verifique colisores e a remoção de modelos antigos sem alterar progressão.
4. Carga. Execute o roteiro de lotes, verifique estabilidade das contagens e descarte de recursos. Compare com a base antes de recomendar otimizações. Diferencie regressão real de ruído e registre limitações.
5. Fechamento. Liste problemas por gravidade, caminho de reprodução, correção, reteste e prova. Bloqueie a troca se a cena perde colisões essenciais, impede progressão, quebra o carregamento ou depende de arquivo ausente. Marque pendências visuais para revisão do autor.

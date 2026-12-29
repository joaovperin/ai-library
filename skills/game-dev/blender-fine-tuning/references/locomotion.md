# Movimento e orientação no jogo

Ao integrar clipes, teste a troca de direção em movimento. Se a direção visual saltar entre teclas, implemente a suavização no controlador visual. Não duplique filtros já existentes. Identifique qual nó determina a frente do personagem.

Para movimento livre em radianos use o arco curto. A constante de 0,10 s é um ponto de partida do cavaleiro. Ajuste conforme o ritmo. Use tempo de quadro em segundos e alvo definido pela simulação.

```ts
const delta = target - shown;
const arc = Math.atan2(Math.sin(delta), Math.cos(delta));
const alpha = -Math.expm1(-Math.min(0.1, Math.max(0, dt)) / 0.1);
shown = freeLocomotion ? shown + arc * alpha : target;
```

- Inicialize pelo alvo atual ao carregar, trocar, reaparecer ou reiniciar o ator. Pause o relógio com a simulação. Não filtre posição física, câmera, colisão, mira ou tempo das ações. Compense a raiz visual no mesmo referencial da malha.
- Consulte o estado real, inclusive em variantes sem clipe de dano. Em ataque, habilidade, esquiva, dano, morte, interação ou mira travada, aplique o alvo imediatamente e descarte a defasagem. Preserve o giro interno do clipe de esquiva. Repouso também recebe o alvo direto.
- Uma inversão brusca pode reduzir a velocidade por poucos quadros. Quando a intenção de movimento persistir, conserve a passada durante a virada sem reiniciar o clipe por tecla. Respeite parada deliberada e alternância de andar. Use a velocidade de apresentação apenas na seleção de animação.
- Teste 90°, 180°, diagonais, 179° para −179°, parada, retomada e alternância rápida a 30, 60 e 120 fps. Compare o erro angular após o mesmo tempo. Interrompa a curva com cada ação e verifique erro zero no primeiro quadro. Observe pé de apoio, clipe ativo e deslocamento real.

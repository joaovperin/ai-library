# Catálogo de Temas de Referência

Escolha um tema da tabela abaixo durante a entrevista, adapte-o às cores da interface do projeto ou adicione novos temas seguindo o mesmo modelo.

| Tema | Estilo | Melhor para |
| --- | --- | --- |
| `dark-navy-mint` | Escuro profundo (navy `#0B111A`) com acento turquesa/menta (`#4CE0B3`) e detalhes em azul suave (`#60A5FA`) | Utilitários desktop modernos, ferramentas dev e apps com UI escura |
| `midnight-indigo` | Escuro slate (`#020617` / `#0F172A`) com acento índigo (`#818CF8`) e brilho sutil no topo | Web apps, SaaS indie, assistentes e produtos de produtividade |
| `clean-editorial-light` | Claro minimalista (`#F8FAFC` / `#FFFFFF`) com tipografia de alto contraste (`#0F172A`) e acento azul-petróleo (`#0F766E`) | Bibliotecas open source, CLIs e projetos voltados à documentação |
| `warm-creator` | Escuro carvão (`#121215`) com acento âmbar/dourado (`#FBBF24`) e superfícies quentes (`#1B1B20`) | Projetos criativos, ferramentas independentes e páginas com forte apelo de apoio |
| `game-showcase-atmospheric` | Escuro cinematográfico (`#090B0E`) com névoa sutil, acento âmbar/emergência (`#D97706` / `#DC2626`) e detalhes clínicos (`#94A3B8`) | Showcases de jogos indie, terror, sci-fi, demos 3D/WebGPU e experimentos técnicos jogáveis |

---

## Especificação dos temas

### `dark-navy-mint`
- **Clima visual**: técnico, limpo e de alto contraste, inspirado em apps nativos modernos de desktop.
- **Paleta base**:
  - Fundo principal: `#0B111A` com gradientes radiais sutis em turquesa (`rgba(76, 224, 179, 0.14)`) e azul (`rgba(96, 165, 250, 0.12)`).
  - Superfícies/cards: `#111A26` e `rgba(20, 32, 48, 0.72)` com borda `rgba(148, 163, 184, 0.16)`.
  - Texto principal: `#EEF4FB`; texto secundário: `#98A9BE`; texto discreto: `#6F829A`.
  - Acento primário (CTA): `#4CE0B3` (hover `#69EBD0`, texto escuro `#051616`).
- **Componentes**: cards com `border-radius: 16px`, molduras de screenshot com `border-radius: 22px` e legenda inferior discreta, header fixo translúcido (`backdrop-filter: blur(14px)`).

### `midnight-indigo`
- **Clima visual**: contemporâneo, elegante e acolhedor, ótimo para produtos web e apps de uso diário.
- **Paleta base**:
  - Fundo principal: `#020617` com gradiente superior em índigo (`rgba(99, 102, 241, 0.16)`).
  - Superfícies/cards: `rgba(15, 23, 42, 0.82)` com borda `rgba(148, 163, 184, 0.16)`.
  - Texto principal: `#F8FAFC`; texto secundário: `#94A3B8`.
  - Acento primário (CTA): `#6366F1` (hover `#818CF8`, texto `#FFFFFF`).
- **Componentes**: cards arredondados (`border-radius: 20px–24px`), badges em formato pílula com fundo semitransparente e foco forte no hero centralizado ou em duas colunas.

### `clean-editorial-light`
- **Clima visual**: claro, leve e focado em leitura rápida e credibilidade técnica.
- **Paleta base**:
  - Fundo principal: `#F8FAFC`; superfícies/cards: `#FFFFFF` com borda `#E2E8F0` e sombra suave.
  - Texto principal: `#0F172A`; texto secundário: `#475569`.
  - Acento primário (CTA): `#0F766E` (hover `#115E59`, texto `#FFFFFF`).
- **Componentes**: grade limpa com bastante respiro vertical, blocos de código em fundo escuro (`#0F172A`) para contraste e tipografia sans-serif geométrica ou do sistema.

### `warm-creator`
- **Clima visual**: autoral e acolhedor, com contraste marcante entre fundo grafite e detalhes dourados.
- **Paleta base**:
  - Fundo principal: `#121215`; superfícies/cards: `#1B1B20` com borda `rgba(255, 255, 255, 0.1)`.
  - Texto principal: `#F4F4F5`; texto secundário: `#A1A1AA`.
  - Acento primário (CTA): `#FBBF24` (hover `#FCD34D`, texto `#161105`).
- **Componentes**: botões sólidos arredondados, cards amplos com destaque para história do projeto e seção de apoio integrada ao fluxo visual.

### `game-showcase-atmospheric`
- **Clima visual**: imersivo, cinematográfico e contido, pensado para divulgar jogos reais, demos jogáveis e laboratórios 3D sem parecer página comercial de SaaS.
- **Paleta base**:
  - Fundo principal: `#090B0E` com gradientes radiais discretos em vermelho-emergência (`rgba(185, 28, 28, 0.14)`) e névoa fria (`rgba(148, 163, 184, 0.08)`).
  - Superfícies/cards: `rgba(17, 22, 28, 0.88)` com borda `rgba(148, 163, 184, 0.16)` e divisórias sutis.
  - Texto principal: `#ECEFF4`; texto secundário: `#9AA5B4`; rótulos técnicos/monoespaçados: `#CBD5E1`.
  - Acento primário (CTA de jogar/itch.io): `#DC2626` ou `#D97706` (hover luminoso, alto contraste) com acento secundário neutro/metálico.
- **Componentes**: hero com arte/key-art em destaque (ratio 16:9 com vinheta), tags de stack/engine em fonte monoespaçada, cards de bastidores técnicos (assets, agentes, otimização), bloco de controles e galeria com lightbox.

---

## Como adicionar novos temas

Para expandir este catálogo no futuro:
1. Adicione uma linha na tabela inicial com um identificador em `kebab-case`, estilo e melhor caso de uso.
2. Crie uma subseção `### \`<nome-do-tema>\`` com clima visual, paleta base (fundo, superfícies, texto, acento) e estilo de componentes.
3. Incremente a versão da skill (`python scripts/skills.py bump github-pages-marketing minor --note "Adiciona tema <nome>."`).

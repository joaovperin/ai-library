# Estilos de Botões e Blocos de Apoio (Autocontido)

Use estas especificações para recriar cada formato de apoio de forma consistente, sem depender de acesso a outros repositórios. **Inclua apenas os canais e formatos explicitamente aprovados pelo usuário.**

## 1. Card dedicado "Sobre & Apoie o Projeto" (seção na página)

Ideal para ficar próximo ao final da página, antes do rodapé, sem competir com o CTA principal de download.

- **Container**:
  - Largura máxima ~760px, `border-radius: 24px`, `padding: 1.75rem`.
  - Fundo escuro translúcido (`rgba(17, 26, 38, 0.92)` em temas escuros ou superfície destacada em temas claros) com brilho radial âmbar suave no canto superior esquerdo (`rgba(251, 191, 36, 0.10)`).
  - Borda sutil âmbar (`rgba(251, 191, 36, 0.32)`).
- **Cabeçalho do card**:
  - Ícone de café em caixa quadrada arredondada (`44px × 44px`, `border-radius: 13px`, fundo `rgba(251, 191, 36, 0.12)`, ícone `#FBBF24`).
  - Título curto ("Sobre & Apoie o `<Projeto>`") e parágrafo explicando que o projeto é mantido de forma independente, com link discreto para o perfil do autor no GitHub (quando aprovado).
- **Linha de botões (`flex-wrap`, `gap: 0.75rem`)**:
  - **Botão Buy Me a Coffee (sólido âmbar)**: fundo `#FBBF24` (hover `#FCD34D`), texto escuro `#161105`, peso semibold/bold, ícone de café à esquerda, `border-radius: 12px`, sombra âmbar suave.
  - **Botão Copiar Pix (secundário com estado de cópia)**: fundo neutro escuro (`#1A2637`, borda sutil) com ícone de cópia e texto `Copiar Pix`. Ao clicar:
    1. Copia a chave exata via `navigator.clipboard.writeText(chave)`.
    2. Exibe feedback visual temporário (~2,6 s) alterando o texto para `Chave Pix copiada!` com destaque verde/turquesa.
    3. Revela logo abaixo uma caixa discreta (`border-radius: 12px`, fonte monoespaçada, `user-select: all`) mostrando `Pix (<rótulo>): <chave>` — servindo também como fallback caso a API de clipboard não esteja disponível.
  - **Outros canais aprovados** (ex.: GitHub Sponsors, Ko-fi, Releases): botões secundários consistentes com o tema escolhido.

## 2. Pílula discreta no rodapé da página

Mantém o apoio acessível em toda a página sem pesar visualmente.

- **Layout do rodapé**: barra horizontal responsiva (`flex-wrap`, `justify-content: space-between`), separada por borda superior sutil, fonte pequena (`0.84rem`).
- **Esquerda**: copyright + ano atual + `Feito por <Autor>` (link para o GitHub do autor, quando aprovado).
- **Direita**:
  - **Pílula Buy Me a Coffee**: `border-radius: 999px`, `padding: 0.34rem 0.82rem`, fundo `rgba(251, 191, 36, 0.12)`, borda `rgba(251, 191, 36, 0.32)`, texto `#FDE68A`, ícone de café pequeno (`14px`). No hover, inverte para fundo `#FBBF24` e texto `#161105`.
  - Links simples de texto para GitHub, Releases e Issues (conforme aprovado).

## 3. Botão ou badge no topo (cabeçalho da página / topo do README)

Somente quando o usuário pedir destaque no topo.

- **No cabeçalho da página**: usar versão compacta da pílula âmbar ao lado do CTA principal, evitando competir visualmente com o botão de download/uso.
- **No topo do `README.md`**: badges `shields.io` opcionais (ex.: Release, GitHub Pages, Buy Me a Coffee) centralizados ou em linha única sob o subtítulo.

## 4. Seção "Autor & Apoio" no `README.md`

Bloco limpo no final do `README.md`, separado por linha horizontal (`---`), listando apenas os canais aprovados:

```markdown
---

## ☕ Autor & Apoio

Criado e mantido de forma independente por **[Nome do Autor](https://github.com/usuario)**.

Se o <Projeto> ajuda no seu dia a dia e você quiser apoiar o desenvolvimento:
- **Buy Me a Coffee:** https://buymeacoffee.com/seu_usuario
- **Pix (chave aleatória):** `sua-chave-pix-aqui`
```

> Nunca copie dados reais de exemplos ou de outros projetos sem confirmação explícita do usuário.

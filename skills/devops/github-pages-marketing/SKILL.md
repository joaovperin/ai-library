---
name: github-pages-marketing
metadata:
  version: "1.2.0"
description: Criar e configurar GitHub Pages de divulgação e showcase para repositórios abertos (ferramentas, bibliotecas/coleções de recursos, jogos, demos jogáveis e experimentos técnicos) com catálogo de temas, workflow de GitHub Actions e blocos opcionais de apoio (Buy Me a Coffee, Pix, GitHub, itch.io e afins), perguntando tudo ao usuário antes de adicionar qualquer item.
---

# GitHub Pages de Divulgação, Showcase e Apoio

Use esta skill para criar ou atualizar uma landing page de divulgação ou showcase no GitHub Pages — seja para ferramentas open source, **bibliotecas e coleções de recursos** (como repositórios de skills, agentes, workflows, templates ou documentação mantidos para uso pessoal e abertos à comunidade), **jogos independentes**, **demos jogáveis** ou **cenários de testes/experimentos técnicos** (não necessariamente um produto comercial) —, configurar o deploy automático via GitHub Actions, revisar a documentação relacionada e incluir links ou botões de apoio somente quando o usuário solicitar.

## 1. Inspeção inicial (somente leitura)

Antes de perguntar qualquer coisa, inspecione o repositório atual para evitar perguntas redundantes:

1. **Visibilidade e metadados**: verifique `git remote -v`, branch principal e, se `gh` estiver disponível, se o repositório é público (`visibility: PUBLIC`) e se o GitHub Pages já está ativo.
   - Se o repositório for **privado**, avise imediatamente que o GitHub Pages em repositórios privados exige plano GitHub Pro, Team ou Enterprise, e confirme se o usuário quer continuar preparando a página mesmo assim.
2. **Conteúdo existente**: leia `README.md`, `docs/`, pasta de screenshots/imagens, manifestos de versão e `.github/workflows/` para conhecer o projeto, a versão atual, releases/downloads existentes e eventuais workflows ativos.
3. **Referências indicadas**: se o usuário citou outro projeto como referência de estilo ou links, inspecione-o apenas se estiver acessível localmente para resumir os dados encontrados e pedir confirmação; caso contrário, use os catálogos autocontidos em [`references/themes.md`](references/themes.md) e [`references/support-components.md`](references/support-components.md).

Critério de conclusão da etapa 1: você conhece a visibilidade do repositório, os recursos reais do projeto, os assets disponíveis e os workflows existentes, sem ter criado ou editado nenhum arquivo.

## 2. Entrevista obrigatória antes de editar

**Nunca crie arquivos nem adicione botões, links de apoio ou seções antes de confirmar tudo com o usuário.** Leia [`references/themes.md`](references/themes.md) e [`references/support-components.md`](references/support-components.md), apresente o que foi detectado no repositório e faça uma entrevista completa cobrindo os 4 blocos abaixo (aproveitando o que o usuário já respondeu no pedido).

- **Formato interativo e espera explícita**: quando o ambiente disponibilizar ferramenta interativa de perguntas (ex.: `ask_question`), use-a tanto na entrevista inicial quanto em eventuais rodadas complementares (por exemplo, para confirmar formatos/posições dos botões de apoio e coletar nome do autor, URL do Buy Me a Coffee, chave Pix ou domínio customizado via resposta inline/"Outro"). Sempre deixe explícito que a execução está pausada aguardando essa resposta antes de editar qualquer arquivo.

1. **Conteúdo e estrutura da página**:
   - Idioma(s) da página (ex.: português brasileiro, inglês, bilíngue).
   - Perfil do projeto e seções desejadas:
     - **Ferramentas/apps**: hero com CTA de download/uso, grade de recursos, galeria de screenshots com lightbox, passo a passo "Como começar", integrações, requisitos/limites, FAQ, rodapé.
     - **Bibliotecas e coleções de recursos (open source / uso pessoal aberto)**: hero editorial explicando o propósito da coleção (mantida continuamente e aberta a qualquer interessado), mapa visual da organização de pastas/categorias, catálogo resumido por temas, fluxo recomendado de instalação e atualização (incluindo CLI ou skill/ferramenta dedicada), guia rápido de uso/contribuição, sobre & apoio (opt-in) e rodapé.
     - **Instalação agêntica (sugerir apenas em projetos relacionados a IA)**: em repositórios de skills, agentes, MCPs ou ferramentas de IA, ofereça incluir uma abordagem "Peça direto ao agente" com card expansível contendo um prompt pronto e botão **Copiar prompt** em 1 clique (além de botão **Copiar** nos blocos de comandos CLI).
     - **Jogos, demos e experimentos técnicos (showcase)**: hero atmosférico com CTA para jogar/baixar (ex.: itch.io, demo web ou release), sinopse/ambientação, bastidores técnicos (engine, pipeline de assets 3D/IA, agentes, otimizações de renderização), controles suportados (teclado/mouse, gamepad, toque), galeria de artes/screenshots com lightbox, sobre o experimento e rodapé.
   - Escopo de revisão de documentação: se deseja revisar também `README.md` (destacar link para jogar/baixar, link da página publicada), `docs/` e `backlog.md`.
2. **Tema visual e tecnologia**:
   - Apresente os temas disponíveis em [`references/themes.md`](references/themes.md) (com nome e breve descrição), além da opção de derivar a paleta diretamente das screenshots/UI do projeto, usar um tema personalizado ou **combinar múltiplos temas**:
     - Se o usuário escolher **2 temas (um claro e um escuro)**, inclua um **switch modo claro/escuro** no cabeçalho com persistência em `localStorage`.
     - Se o usuário escolher **mais de 2 temas** (ou 2 temas da mesma luminosidade), inclua um **seletor de temas** discreto no cabeçalho.
   - Estrutura dos arquivos: site estático puro em HTML/CSS/JS em pasta dedicada (`site/`, padrão recomendado) ou gerador já presente no projeto.
3. **Canais de divulgação e apoio (opt-in estrito)**:
   - Pergunte explicitamente quais canais incluir — **adicione apenas os solicitados**:
     - Repositório **GitHub** e/ou **Releases**;
     - Plataforma de distribuição do jogo/demo (ex.: **itch.io**, Steam, demo web);
     - Créditos do **autor** (nome e link do perfil GitHub);
     - **Buy Me a Coffee**;
     - **Contribuição via Pix**;
     - Outros canais (GitHub Sponsors, Ko-fi, e-mail de contato, redes sociais, comunidade).
   - **Links e dados exatos**: para cada item escolhido, peça (ou confirme) a URL completa, nome do autor, chave Pix e rótulo da chave (ex.: chave aleatória, e-mail). Nunca invente URLs ou chaves.
   - **Formato e posicionamento dos botões**: ofereça os padrões descritos em [`references/support-components.md`](references/support-components.md) (card dedicado "Sobre & Apoie", pílula discreta no rodapé, botão "Copiar Pix" em 1 clique com fallback visual, seção "Autor & Apoio" no `README.md`, ou botões/badges no topo) e confirme exatamente quais formatos e posições o usuário quer.
4. **Automação (GitHub Actions e Pages)**:
   - Confirmar criação de `.github/workflows/pages.yml` com deploy automático na branch principal (filtrado pelos caminhos da página e assets) e disparo manual (`workflow_dispatch`).
   - Perguntar se haverá domínio customizado (`CNAME`) ou uso da URL padrão `https://<usuario>.github.io/<repositorio>/`.

Critério de conclusão da etapa 2: todas as escolhas (seções, tema, canais de apoio, links exatos, formatos dos botões, escopo de documentação e workflow) estão explicitamente confirmadas pelo usuário.

## 3. Implementação da página e da documentação

Após a confirmação, implemente somente o que foi aprovado:

- **Pasta dedicada sem duplicar binários**: coloque a landing page em pasta dedicada (ex.: `site/`) para separá-la de `docs/`. Quando screenshots já existirem em `docs/`, copie-os para `_site/assets/` no passo de build do workflow e use fallback local (`onerror`) no HTML para que o preview local também exiba as imagens sem duplicar arquivos PNG no Git.
- **Qualidade e acessibilidade**:
  - Layout responsivo (desktop e mobile), contraste adequado, `skip-link`, semântica HTML5 e navegação por teclado.
  - Metatags essenciais e de compartilhamento social (obrigatório para boa divulgação): `title`, `description`, `theme-color`, favicon SVG do projeto, **Open Graph completo** (`og:type`, `og:url`, `og:title`, `og:description`, `og:image` usando URL absoluta da página publicada para que WhatsApp/Discord/LinkedIn/X carreguem a miniatura corretamente) e **Twitter Card** (`twitter:card="summary_large_image"`, `twitter:title`, `twitter:description`, `twitter:image`).
  - Links externos com `target="_blank" rel="noopener noreferrer"`.
  - Se houver galeria de screenshots, inclua lightbox leve com fechamento por `Esc` e clique fora.
  - Se houver download direto de release (`releases/latest/download/...`), pode consultar opcionalmente a tag mais recente via API pública do GitHub com fallback silencioso para a versão estática (sem quebrar offline ou sob rate limit).
  - Implemente os blocos de apoio exatamente conforme [`references/support-components.md`](references/support-components.md) e as escolhas confirmadas — zero trackers, zero scripts de terceiros desnecessários e zero canais não solicitados.
- **Alinhamento da documentação** (quando solicitado):
  - Atualize `README.md` com o link da página publicada, destaque o download pronto (quando houver releases) e inclua a seção/badges de apoio somente no formato escolhido.
  - Documente o workflow independente do Pages em `docs/releases.md` (se existir) e ajuste itens já concluídos em `backlog.md` (se aprovado).

## 4. Workflow do GitHub Actions

Crie `.github/workflows/pages.yml` usando como base [`references/pages-workflow.yml`](references/pages-workflow.yml) e adapte:

- Branch principal do repositório (`main` ou outra configurada).
- Filtro `paths` incluindo `site/**`, as capturas compartilhadas de `docs/` usadas na página e `.github/workflows/pages.yml`.
- Permissões mínimas (`contents: read`, `pages: write`, `id-token: write`) e `concurrency` no grupo `pages` com `cancel-in-progress: false`.
- Passo de montagem de `_site/` copiando `site/.`, eventuais screenshots de `docs/` para `_site/assets/` e criando `_site/.nojekyll`, antes de `actions/upload-pages-artifact`.
- Garanta que o grupo de concorrência (`pages`) não conflite com workflows de release existentes.

## 5. Verificação e ativação no GitHub

1. **Validação local**:
   - Simule localmente o empacotamento do artefato `_site/` e confirme que todos os caminhos relativos (CSS, JS, favicon, imagens) existem.
   - Valide a sintaxe do YAML do workflow e execute os testes/validações do projeto para garantir que nada foi quebrado.
2. **Ativação do GitHub Pages**:
   - Configurar arquivos localmente e alterar configurações remotas são etapas distintas. Só faça push ou altere configurações via `gh` com autorização explícita do usuário.
   - Informe o passo final no GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions** (e, opcionalmente, preencher o campo **Website** do repositório com a URL publicada).

## Manutenção da skill

Mantenha a origem desta skill em [joaovperin/ai-library](https://github.com/joaovperin/ai-library/tree/main/skills/devops/github-pages-marketing). Novos temas de referência podem ser adicionados em [`references/themes.md`](references/themes.md). Ao melhorar a skill, crie uma branch de trabalho a partir de `origin/main`, incremente `metadata.version`, atualize `CHANGELOG.md` e valide conforme o `AGENTS.md` da biblioteca. Nunca faça commit ou push diretamente na `main` da biblioteca.

# FINANCE CUBE · Design System

## Direção visual
Interface financeira em lavanda e branco, inspirada na composição do dashboard de referência do Dribbble. O produto usa uma superfície clara com profundidade por transparência, blur, luz ambiente e sombras suaves. O conteúdo financeiro continua sendo o foco.

## Princípios
- **Glassmorphism com controle:** painéis translúcidos, `backdrop-filter`, bordas claras e sombras leves. Manter contraste de texto e não aplicar blur sobre os dados.
- **Navegação discreta:** barra lateral flutuante, estreita e centralizada verticalmente. Ícones circulares; expande no hover/foco para revelar os rótulos. Em telas pequenas vira uma dock inferior.
- **Motion funcional:** transições de página, entrada escalonada dos painéis, hover com elevação curta, feedback de seleção e animação de gráficos/barras. Respeitar `prefers-reduced-motion`.
- **Hierarquia:** valores e tendências primeiro, rótulos e contexto em seguida. Não transformar toda informação em um card independente.
- **Consistência:** a mesma paleta, escala de raios, sombras, tipografia e comportamento de interação em todas as páginas.

## Tokens principais
- Fundo: lavanda muito clara com gradientes ambientes.
- Superfície: branco translúcido (`rgba(255,255,255,.62)`), blur de 22px.
- Primária: violeta `#8976ed`; primária forte `#725fe0`.
- Texto: `#26243d`; texto secundário `#85819f`.
- Bordas: branco translúcido e linhas violetas com baixa opacidade.
- Raio padrão: 22px; sidebar: 28px; controles circulares para ícones.

## Motion
- Sidebar: 420ms, curva `cubic-bezier(.2,.8,.2,1)`.
- Entrada de páginas e painéis: 620ms com deslocamento vertical discreto.
- Hover de painéis: elevação máxima de 3px.
- Hover de cartões: elevação máxima de 6px e brilho sutil.
- Heatmap: escala e elevação curtas, sem deslocamento excessivo.
- Gráficos: desenho de linha e crescimento de barras; sem animações infinitas que distraiam.
- Acessibilidade: desativar movimentos não essenciais quando `prefers-reduced-motion: reduce` estiver ativo.

## Componentes
- KPI: superfície de vidro, ícone redondo, valor dominante e contexto compacto.
- Painel: vidro branco, borda suave, sombra ampla e hover discreto.
- Cartão de crédito: gradiente violeta, brilho especular no hover e conteúdo legível.
- Heatmap: escala sequencial violeta, estados zero/selecionado/hover distinguíveis.
- Sidebar: ícones em círculos de 34–37px, estado ativo preenchido em violeta, rótulos revelados no hover/foco.

## Responsividade
Desktop: sidebar flutuante à esquerda, recolhida por padrão e expandida sobre o canvas. Tablet: mesma interação em largura reduzida. Mobile: dock fixa inferior, sem expansão, com ícones circulares.

## Regras de produto
O redesign é uma camada de apresentação. Não alterar consultas Cube.js, métricas, regras de reconciliação, dados, nem lógica de moeda para implementar efeitos visuais.

## Peças adaptadas na v4

As referências deixadas em “Peças prontas para Sistema” foram adaptadas à
identidade lavanda/vidro e aos dados reais da demonstração, sem importar os
assets externos nem colar componentes React numa página vanilla:

- **Busca rápida:** command palette com Ctrl+K para páginas, meses, categorias
  e estabelecimentos; Enter abre o dia da última compra no heatmap.
- **Budget Card:** orçamento semanal com breakdown das categorias dos últimos
  sete dias do mês selecionado.
- **Card Swipe + Carteiras Empilhadas:** deck de cartões com arrastar, snap,
  escala por distância e barra de progresso.
- **Carteira Digital:** olho para ocultar valores principais.
- **Credit Usage Card:** uso consolidado do crédito, explicitando que a base
  não associa compras a um cartão individual.
- **Continuous Pagination + Carousel Navigator:** histórico de faturas
  paginado com setas, pontos e posição.
- **Continuous Tabs:** transições contínuas nos controles segmentados.

## v5 · referência Saldo Lens

Victor definiu https://saldo-lens-dashboard.lovable.app como a referência exata
da dashboard de portfólio. A v5 substitui a navegação de cinco páginas por uma
página única, sem sidebar/topbar, nesta ordem: Saldo total + ações, quatro
KPIs, Fluxo de caixa, Meus cartões, Últimas movimentações, Gastos, Envio
rápido, Transações recentes e rodapé demonstrativo. Os valores vêm do Cube
sobre a base sintética; moeda e mês atualizam os números de verdade. A v4
lavanda permanece preservada em `dashboard/v4-lavanda.html`.

## v6 · shell e páginas

Sobre a identidade da v5, Victor pediu sidebar simples, topbar com busca e
modo claro/escuro. A sidebar tem Dashboard, Análise, Parcelamento e Projeção,
Investimentos e Reconciliação e Fontes; no mobile vira dock inferior. A busca
da topbar (Ctrl+K) encontra páginas, categorias e estabelecimentos e abre o
dia da última compra na Análise. As páginas novas seguem os cards do FINANCE
CUBE OS: heatmap calendário completo + categorias + dia da semana + detalhe do
dia; projeção de parcelas + planos + simulador; alocação + evolução + ativos;
reconciliação das faturas + fontes. Tema persiste no navegador.

## v7 · Cockpit e paridade com o FINANCE CUBE OS

Nova aba Cockpit logo abaixo do Dashboard, sem alterar estrutura/tamanho dos
cards do Dashboard. Cockpit concentra: seletor de mês da compra (ano inteiro),
hero da fatura correspondente com decomposição, parcelado × à vista, termômetro
do teto, evolução Faturas/Compras em janela de 6 meses com setas e scroll,
cartões com limite/utilização/disponível, compromisso em parcelas e tabela de
lançamentos com busca, categoria editável salva no navegador e exportação das
correções. Topbar ganhou olho global de privacidade. Análise ganhou donut
clicável, maiores estabelecimentos, fixo × variável, leitura vs. mês anterior
e gastos internacionais. Parcelamentos ganhou tabela mês a mês com folga,
progresso dos planos e simulador com presets e impacto em todos os meses.
Investimentos ganhou tabela anual, proventos por ano, nota de saque e
produto/instituição/preço por ativo. Reconciliação ganhou composição das
faturas e fontes honestas de “sem dado cadastrado”.

## v8 · refinamentos pedidos por Victor

Dashboard: "Envio rápido" virou "Resumo Fatura Atual" no mesmo slot, com
total, status, parcelado × à vista, termômetro do teto e atalho para o
Cockpit. Meus cartões alterna cor, bandeira e dados juntos (Mastercard
grafite/indigo, Visa teal, Elo rosa/roxo para cartões simulados). Ranges de
Evolução, Projeção e Simulador usam trilho soft com preenchimento e thumb
branco com sombra; a Projeção ganhou scrubber de mês em foco. Botões e cards
ganharam sombra suave no hover. Fluxo de caixa mostra pop-up ao passar o mouse
nos meses (receitas, despesas e sobra) e clique seleciona o mês. Checkboxes
de Transações recentes foram refinadas.

## v9 · barras do Fluxo de caixa

Correção de acabamento pedida por Victor: nas barras empilhadas do Fluxo de
caixa, só o topo da barra é arredondado; a junção entre despesas (azul claro)
e receitas (azul escuro) é reta, como na referência enviada. O segmento
superior virou path SVG com cantos superiores arredondados e base reta.

## v10 · tipografia

Inter variável (400–800) embutida em base64 no próprio HTML, sem depender de
CDN nem de fonte instalada no PC. Texto e numerais na mesma família, como na
referência: letter-spacing levemente negativo, títulos e números-herói mais
fechados, numerais tabulares em valores, tabelas e eixos.

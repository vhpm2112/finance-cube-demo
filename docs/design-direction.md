# FINANCE CUBE — direção visual e arquitetura de informação

Status: proposta para aprovação. Nenhuma implementação foi feita nesta etapa.

## Diagnóstico da interface atual

A demonstração atual funciona, mas comunica “template administrativo”:

- cinco KPI cards iguais competem pela mesma atenção;
- fundo azul-marinho, roxo e verde-água reproduzem a paleta padrão de SaaS gerado;
- todos os blocos têm o mesmo raio, borda, sombra e peso;
- não há navegação de produto nem contexto persistente;
- os gráficos não trazem anotação, comparação ou conclusão;
- o heatmap, que deveria revelar comportamento, aparece como bloco secundário;
- a página é uma sequência de cards, não uma composição editorial.

O problema não é falta de polish. É falta de ponto de vista.

## Princípios extraídos das referências

### Stripe
Hierarquia por tipografia e espaço, densidade controlada, números tabulares e
microcopy que explica estado e próxima ação. A lição não é copiar o roxo; é
fazer dado financeiro parecer calmo e confiável.

### Linear
Consistência obsessiva: escala tipográfica curta, pesos contidos, espaçamento
em múltiplos previsíveis, navegação quieta e estados de interação precisos.
Densidade sem ruído.

### Ramp
Priorizar o que exige decisão: vencimento, exceção, compromisso e oportunidade
de economia aparecem antes da lista histórica. Complexidade fica em divulgação
progressiva, não espalhada pela tela.

### Monarch Money
Fluxo de caixa como narrativa: entradas, saídas, categorias e transações
conectadas por drill-down. Relatórios permitem trocar a representação sem
perder filtros nem contexto.

### Copilot Money
Resposta rápida na primeira tela, tendências legíveis e categorias tratadas
como comportamento, não só como contabilidade. A interface convida ao retorno
diário sem transformar finanças em jogo.

### Datadog
Agrupamento temático, eixos alinhados, legendas úteis, limiares semânticos e
tipo de gráfico escolhido pela natureza da métrica. Densidade alta só funciona
com sistema.

### Tableau e Power BI
Uma página, uma pergunta principal. Número mais importante no topo, detalhe
depois. Barra para comparar, linha/área para tempo, tabela para consulta
precisa. Cor e escala consistentes entre visuais.

### Tremor
Componentes analíticos úteis — bar list, category bar, sparkline, tracker e
filtros — mas biblioteca não é direção de arte. Usar padrões, não a estética
pronta.

## Identidade proposta: “livro-caixa contemporâneo”

Uma mistura de private banking editorial com analytics moderno.

### Paleta

- **Grafite quente** `#0D0F12` — fundo principal, sem azul SaaS.
- **Tinta elevada** `#15181D` e `#1B1F26` — superfícies por proximidade tonal.
- **Marfim** `#F2EFE7` — texto principal.
- **Pedra** `#A8A29A` — texto secundário.
- **Verde garrafa** `#2F6B57` — entradas e saúde financeira.
- **Sálvia** `#8FB8A4` — séries positivas e destaques discretos.
- **Latão** `#C6A15B` — fatura, vencimento e acento editorial.
- **Argila** `#C96F4A` — atenção, estouro e variação negativa.
- **Azul petróleo** `#315C6B` — série neutra de comparação.

Cor é semântica, não decoração. Roxo deixa de ser a cor padrão de tudo.

### Tipografia

- Display editorial: **Instrument Serif** ou **Newsreader**, só para título,
  insight e número-herói quando fizer sentido.
- Interface e dados: **Inter** ou **Geist Sans**, pesos 400/500/600.
- Números sempre tabulares.
- Escala curta: 12, 13, 14, 16, 20, 28, 40 e 56.
- Labels em caixa alta apenas para metadados curtos; nada de gritar em toda tela.

### Superfícies e bordas

- Menos cards isolados; mais faixas, colunas e divisórias hairline.
- Raio menor: 10–14px nos blocos, 6–8px em controles.
- Sombra quase ausente; profundidade por tom e espaço.
- Um único bloco pode ter presença física maior: a fatura atual.
- Gradiente só como luz ambiente muito sutil, nunca como identidade.

### Grid

- Desktop: navegação lateral de 216px + grade de 12 colunas, gutter de 20px,
  conteúdo até 1440px.
- Tablet: navegação compacta, grade de 8 colunas.
- Mobile: barra superior + navegação inferior ou trilho de abas; uma coluna,
  mas mantendo hierarquia e tamanhos relativos, sem empilhar cinco KPIs iguais.

## Página 1 — Visão geral

Pergunta principal: **“Estou confortável neste mês e o que vence a seguir?”**

### Composição desktop

1. **Faixa editorial de abertura — 12 colunas**
   - Esquerda, 7 colunas: mês, frase de leitura (“A fatura consome 43% das
     entradas; a sobra segue acima da meta”) e número-herói da sobra após fatura.
   - Direita, 5 colunas: fatura atual como objeto financeiro: valor, vencimento,
     status, composição parcelado/à vista e barra de comprometimento.
   - Salário, outras entradas e compras novas aparecem como linhas de livro-caixa,
     não como cards iguais.

2. **Fluxo de caixa — 8 colunas**
   - Área/linha de entradas e fatura por mês, com linha de salário recorrente.
   - Anotações para bônus, 13º e meses de estouro.
   - Tooltip: entradas, salário, fatura, sobra e comprometimento.
   - Clique num mês atualiza toda a página.

3. **Próximos compromissos — 4 colunas**
   - Linha do tempo de vencimentos e parcelas contratadas.
   - Cada item mostra data, descrição, valor e impacto acumulado.
   - Exceções e estouro aparecem em argila; o restante fica neutro.

4. **Para onde foi o dinheiro — 5 colunas**
   - Category bar proporcional no topo e ranking horizontal com valor,
     participação e variação contra o mês anterior.
   - Clique filtra a análise e as transações.

5. **Ritmo de compras novas — 7 colunas**
   - Colunas mensais com linha de meta e média móvel.
   - Compras novas separadas da fatura para não misturar os dois relógios.

6. **Rodapé de confiança — 12 colunas**
   - Reconciliação, última atualização, fonte dos dados e últimas transações.
   - Informação de auditoria presente, mas sem competir com a decisão.

### Mobile

Insight e sobra primeiro; fatura logo depois; fluxo em largura total;
compromissos como lista; categorias resumidas; transações por último.
Nada de cinco cards idênticos empilhados.

## Página 2 — Análise de consumo

Pergunta principal: **“Quais hábitos explicam meu gasto?”**

### Composição desktop

1. **Cabeçalho analítico**
   - Período, comparação, categoria, moeda e busca no mesmo lugar em todas as páginas.
   - Resumo em linguagem natural: maior dia, categoria dominante e variação.

2. **Calendar heatmap dominante — 8 colunas**
   - Visão mensal grande ou anual compacta, alternável.
   - Intensidade proporcional a compras novas; dias sem gasto visíveis.
   - Tooltip: data, total, quantidade de transações, maior compra e categoria dominante.
   - Clique abre o detalhe do dia sem sair da página.

3. **Detalhe do dia — 4 colunas**
   - Total, transações, categorias e comparação com a média do mesmo dia da semana.
   - Estado vazio editorial para dia sem gasto, sem fingir dado.

4. **Ranking de categorias — 5 colunas**
   - Barras horizontais ordenadas, valor, participação e delta.
   - Categoria mantém a mesma cor em toda a aplicação.

5. **Ritmo semanal — 3 colunas**
   - Barras por dia da semana com média e total; fim de semana destacado só se
     o dado justificar.

6. **Maiores transações — 4 colunas**
   - Lista ranqueada com estabelecimento, data, categoria e valor.
   - Clique leva à tabela filtrada.

7. **Evolução das categorias — 12 colunas**
   - Small multiples das quatro maiores categorias, mesma escala quando a
     comparação importar; linhas apenas para tendência.
   - Evita espaguete de dez séries.

8. **Tabela de transações — 12 colunas**
   - Busca, filtros, ordenação, categoria editável quando aplicável e total do recorte.
   - Tabela é ferramenta de consulta, não substitui os gráficos.

### Mobile

Heatmap mensal em largura total, detalhe do dia como folha inferior,
categorias em ranking, ritmo semanal compacto e tabela com colunas essenciais
+ expansão por linha.

## Decisões de gráfico

| Pergunta | Representação | Tamanho | Interação |
|---|---|---:|---|
| Entradas cobrem a fatura? | Área/linha + linha de salário | Grande | Clique no mês |
| O que vence a seguir? | Timeline de compromissos | Médio | Hover/clique no item |
| Quais categorias dominam? | Barras horizontais + category bar | Médio | Filtrar página |
| Compras novas estão no ritmo? | Colunas + meta/média móvel | Grande | Tooltip e clique |
| Em quais dias gasto mais? | Calendar heatmap | Dominante | Clique detalha o dia |
| Qual dia da semana pesa? | Barras verticais | Pequeno/médio | Comparar média/total |
| Categorias estão mudando? | Small multiples | Largo | Isolar categoria |
| Qual foi a transação? | Tabela filtrável | Largo | Buscar, ordenar, editar |

## Regras para não voltar ao template

- Nenhuma fileira de KPI cards iguais como abertura.
- Nenhum gráfico sem pergunta, comparação ou anotação.
- Nenhuma cor nova sem significado.
- Nenhum card só porque “faltou um bloco”.
- Nenhum donut para comparar muitas categorias.
- Nenhuma tabela longa na visão geral.
- Nenhum número sem período, unidade ou contexto.
- Nenhum estado vazio preenchido com dado inventado.

## Dados

Na demonstração pública, os dados são fictícios por desenho e rotulados assim.
Na versão privada, a mesma arquitetura consome somente dados reais reconciliados.
A direção visual não autoriza misturar as duas bases.

# Catálogo de métricas

## Entradas

| Métrica | Definição |
|---|---|
| `entradas.entradas_liquidas` | Soma do valor líquido recebido |
| `entradas.salario_liquido` | Somente entradas do tipo Salário |
| `entradas.entradas_variaveis` | Entradas não recorrentes: freelance, bônus, férias e 13º |

## Gastos

| Métrica | Definição |
|---|---|
| `lancamentos.gasto_total` | Lançamentos de gasto, líquidos de estorno; pagamento de fatura excluído |
| `lancamentos.compras_novas` | À vista + primeira parcela de cada compra parcelada |
| `lancamentos.gasto_parcelado` | Todas as parcelas cobradas no recorte |
| `lancamentos.gasto_a_vista` | Compras à vista líquidas de estorno |
| `lancamentos.ticket_medio` | Gasto total dividido pela quantidade de lançamentos de gasto |

## Fluxo mensal

| Métrica | Definição |
|---|---|
| `fluxo_mensal.entradas_liquidas` | Entradas recebidas na competência |
| `fluxo_mensal.fatura_vencimento` | Total da fatura que vence na competência |
| `fluxo_mensal.saldo_apos_fatura` | Entradas menos fatura do vencimento |
| `fluxo_mensal.comprometimento_fatura` | Fatura dividida pelas entradas |
| `fluxo_mensal.taxa_sobra` | Sobra após fatura dividida pelas entradas |

A sobra após fatura **não** é saldo bancário: ela não inclui despesas fora do
cartão, transferências, aportes ou saldo anterior. O nome evita prometer mais
do que o dado sustenta.

## Reconciliação

`faturas.diferenca_reconciliacao` precisa ser zero. Se não for, a fatura não
deve alimentar decisões até a divergência ser explicada.

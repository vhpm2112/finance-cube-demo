# Dicionário de dados

Todas as tabelas abaixo são fictícias e geradas por
`scripts/gerar_dados_ficticios.py`.

| Tabela | Grão | Conteúdo |
|---|---|---|
| `entradas.csv` | Um recebimento | Salário, freelance, bônus, férias e 13º |
| `lancamentos.csv` | Um lançamento de fatura | Compra, parcela, estorno ou pagamento |
| `faturas.csv` | Uma fatura | Total declarado, reconciliação e composição |
| `fluxo_mensal.csv` | Uma competência | Entradas, compras novas, fatura e sobra |
| `parcelamentos.csv` | Um plano | Parcelas restantes e valor comprometido |
| `projecao_mensal.csv` | Um mês futuro | Parcelas já contratadas e folga para a meta |
| `gastos_internacionais.csv` | Uma compra internacional | USD, câmbio sintético, BRL e IOF fictício |
| `cambio_diario.csv` | Um dia útil | Série cambial sintética |
| `investimentos_posicao.csv` | Um ativo fictício | Posição em 31/12/2025 |
| `investimentos_anual.csv` | Um ano | Patrimônio e proventos fictícios |
| `proventos.csv` | Um provento | Rendimentos e dividendos fictícios |
| `movimentacoes.csv` | Um aporte | Aportes mensais fictícios |
| `cartoes.csv` | Um cartão fictício | Limites demonstrativos |
| `metas.csv` | Uma meta | Teto de fatura, reserva e taxa de sobra |
| `fontes.csv` | Uma fonte | Origem e status dos dados da demo |

## Campos críticos de `lancamentos.csv`

- `data_compra`: quando o consumo aconteceu.
- `fatura_ref`: quando a cobrança vence.
- `eh_gasto`: separa gasto de pagamento de fatura.
- `eh_estorno`: marca crédito que reduz gasto.
- `eh_parcelado`, `parcela_atual`, `parcela_total`: distinguem consumo novo de compromisso antigo.

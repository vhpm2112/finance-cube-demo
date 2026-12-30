# Decisões de modelagem

1. **Pagamento de fatura não é gasto.** Ele quita uma cobrança anterior.
2. **Estorno reduz gasto.** Ignorar estorno infla o consumo.
3. **Parcela antiga não é compra nova.** Só a primeira parcela representa a decisão de consumo.
4. **Mês da compra e mês da fatura são relógios diferentes.** A interface precisa mostrar os dois sem misturar.
5. **Salário é separado de entradas variáveis.** Recorrência muda a leitura do fluxo.
6. **Sobra após fatura não é saldo bancário.** O nome da métrica limita a interpretação.
7. **Investimento não se mistura com cartão.** Patrimônio e dívida de consumo respondem perguntas diferentes.
8. **Conversão histórica usa o câmbio do dia.** Converter o passado pela cotação atual reescreve a história.
9. **Projeção só inclui compromisso contratado.** Compra futura imaginada não entra como fato.
10. **Reconciliação é requisito, não enfeite.** Diferença diferente de zero bloqueia confiança.

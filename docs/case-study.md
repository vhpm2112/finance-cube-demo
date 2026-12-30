# Case study — FINANCE CUBE

## Contexto

A pergunta inicial era se Cube.js competia com Power BI e como várias
planilhas alimentariam uma plataforma open-source fora do ecossistema Microsoft.

## Problema

Finanças pessoais em planilhas separadas criam um problema clássico de BI:
a mesma métrica calculada de jeitos diferentes em telas diferentes. Sem
definição governada, o dashboard vira decoração.

As ambiguidades centrais eram:

- pagamento de fatura tratado como gasto;
- parcela antiga tratada como consumo novo;
- mês da compra confundido com mês da fatura;
- salário misturado com entradas variáveis;
- passado convertido para dólar pela cotação atual;
- investimento misturado com cartão de crédito.

## Solução

Uma camada semântica com Cube.js sobre DuckDB, com catálogo de métricas,
reconciliação de faturas, fluxo mensal de entradas e dashboard consumidor da
API. A versão pública usa uma persona fictícia completa, incluindo salário,
freelance, bônus, férias e 13º.

## Resultado demonstrável

- Métricas definidas uma única vez.
- Faturas reconciliadas com diferença zero.
- Compras novas separadas de compromisso parcelado.
- Entradas e salário separados de entradas variáveis.
- Comprometimento da fatura e sobra após fatura por competência.
- Conversão BRL/USD pela cotação sintética do dia de cada lançamento.
- Base reproduzível por qualquer pessoa, sem dados reais.

## Aprendizado

A parte difícil não foi desenhar gráfico. Foi decidir o que cada número
significa, provar que ele reconcilia e nomear a métrica sem prometer mais do
que o dado sustenta.

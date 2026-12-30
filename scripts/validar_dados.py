#!/usr/bin/env python3
"""Valida integridade e regras de negócio da base fictícia."""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic"
TOL = 0.011
errors: list[str] = []


def rows(name: str) -> list[dict]:
    with (DATA / name).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def check(condition: bool, message: str) -> None:
    print(("OK  " if condition else "ERRO") + " " + message)
    if not condition:
        errors.append(message)


def close(a: float, b: float) -> bool:
    return abs(a - b) <= TOL


entradas = rows("entradas.csv")
lancamentos = rows("lancamentos.csv")
faturas = rows("faturas.csv")
fluxo = rows("fluxo_mensal.csv")
parcelamentos = rows("parcelamentos.csv")
projecao = rows("projecao_mensal.csv")
investimentos = rows("investimentos_posicao.csv")
anual = rows("investimentos_anual.csv")
proventos = rows("proventos.csv")

check(len(entradas) == 23, "23 entradas fictícias em 2025")
check(sum(r["tipo"] == "Salário" for r in entradas) == 12, "12 salários mensais")
check(all(close(float(r["valor_bruto"]) - float(r["descontos"]), float(r["valor_liquido"]))
          for r in entradas), "entradas: bruto - descontos = líquido")

by_invoice: dict[str, list[dict]] = defaultdict(list)
for row in lancamentos:
    by_invoice[row["fatura_ref"]].append(row)

for fatura in faturas:
    ref = fatura["fatura_ref"]
    expenses = [r for r in by_invoice[ref] if int(r["eh_gasto"])]
    total = sum(float(r["valor"]) for r in expenses)
    check(close(total, float(fatura["total_declarado"])),
          f"fatura {ref} reconcilia com diferença zero")
    check(close(float(fatura["diferenca_reconciliacao"]), 0),
          f"fatura {ref} declara diferença zero")

payments = [r for r in lancamentos if int(r["eh_pagamento_fatura"])]
check(all(int(r["eh_gasto"]) == 0 for r in payments),
      "pagamento de fatura nunca conta como gasto")

new_by_month: dict[str, float] = defaultdict(float)
for row in lancamentos:
    if int(row["eh_gasto"]) and (not int(row["eh_parcelado"]) or int(row["parcela_atual"]) == 1):
        new_by_month[row["data_compra"][:7]] += float(row["valor"])

income_by_month: dict[str, float] = defaultdict(float)
salary_by_month: dict[str, float] = defaultdict(float)
for row in entradas:
    income_by_month[row["competencia"]] += float(row["valor_liquido"])
    if row["tipo"] == "Salário":
        salary_by_month[row["competencia"]] += float(row["valor_liquido"])

invoice_by_month = {r["fatura_ref"]: float(r["total_declarado"]) for r in faturas}
for row in fluxo:
    ref = row["competencia"]
    check(close(float(row["entradas_liquidas"]), income_by_month[ref]),
          f"fluxo {ref}: entradas conferem")
    check(close(float(row["salario_liquido"]), salary_by_month[ref]),
          f"fluxo {ref}: salário confere")
    check(close(float(row["compras_novas"]), new_by_month[ref]),
          f"fluxo {ref}: compras novas conferem")
    check(close(float(row["fatura_vencimento"]), invoice_by_month[ref]),
          f"fluxo {ref}: fatura do vencimento confere")
    check(close(float(row["saldo_apos_fatura"]),
                float(row["entradas_liquidas"]) - float(row["fatura_vencimento"])),
          f"fluxo {ref}: sobra após fatura confere")

check(close(sum(float(r["valor_atualizado"]) for r in investimentos),
            float(anual[-1]["patrimonio_fim_ano"])),
      "posição de investimentos fecha com o patrimônio de 2025")
check(close(sum(float(r["valor_liquido"]) for r in proventos),
            float(anual[-1]["proventos_ano"])),
      "proventos detalhados fecham com o total anual")
check(all(float(r["valor_restante"]) >= 0 for r in parcelamentos),
      "parcelamentos sem valor restante negativo")
check(all(close(float(r["parcelas_contratadas"]) + float(r["folga_para_meta"]), 4500)
          for r in projecao),
      "projeção + folga = meta mensal fictícia")

if errors:
    print(f"\n{len(errors)} erro(s) de validação.")
    sys.exit(1)
print("\nBase fictícia validada: integridade, reconciliação e fluxo conferem.")

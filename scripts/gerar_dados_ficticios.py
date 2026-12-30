#!/usr/bin/env python3
"""Gera a base pública e 100% fictícia do FINANCE CUBE Demo.

Persona, estabelecimentos, valores, datas e câmbio são sintéticos.
A semente fixa torna a geração reproduzível: rodar de novo produz os
mesmos arquivos, byte a byte, desde que o código não mude.
"""

from __future__ import annotations

import csv
import math
import random
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

SEED = 20251229
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic"
rng = random.Random(SEED)

PERSONA = "Marina Alves (persona fictícia)"
META_MENSAL = 4500.00
FECHAMENTO_DIA = 25


def money(value: float) -> float:
    return round(value + 1e-9, 2)


def add_months(year: int, month: int, offset: int) -> tuple[int, int]:
    total = year * 12 + (month - 1) + offset
    return total // 12, total % 12 + 1


def month_ref(year: int, month: int) -> str:
    return f"{year:04d}-{month:02d}"


def month_date(year: int, month: int) -> str:
    return f"{year:04d}-{month:02d}-01"


def invoice_for_purchase(purchase: date, installment_index: int = 0) -> tuple[int, int]:
    """Compra até o dia 25 cai na fatura do mês seguinte; depois, na outra."""
    offset = 1 + installment_index + (1 if purchase.day > FECHAMENTO_DIA else 0)
    return add_months(purchase.year, purchase.month, offset)


def write_csv(name: str, rows: list[dict], fields: list[str]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / name).open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{name}: {len(rows)} linhas")


# ---------------------------------------------------------------- câmbio
# Série sintética inspirada no conceito de PTAX diária. Não é a série real
# do Banco Central; numa versão real, ela seria substituída pela fonte oficial.
cambio: list[dict] = []
rate = 5.18
current = date(2025, 1, 1)
end = date(2026, 2, 28)
while current <= end:
    if current.weekday() < 5:
        rate = min(5.92, max(4.96, rate + rng.gauss(0.0007, 0.018)))
        cambio.append(
            {
                "data": current.isoformat(),
                "moeda": "USD",
                "cotacao_brl": f"{rate:.4f}",
                "fonte": "Série sintética inspirada na PTAX",
            }
        )
    current += timedelta(days=1)

rate_by_date = {row["data"]: float(row["cotacao_brl"]) for row in cambio}


def rate_on(day: date) -> float:
    cursor = day
    while cursor.isoformat() not in rate_by_date:
        cursor -= timedelta(days=1)
    return rate_by_date[cursor.isoformat()]


# ---------------------------------------------------------------- entradas
entradas: list[dict] = []
entrada_id = 1


def add_entrada(
    day: date,
    tipo: str,
    fonte: str,
    descricao: str,
    bruto: float,
    descontos: float = 0.0,
    recorrente: int = 0,
) -> None:
    global entrada_id
    entradas.append(
        {
            "id": entrada_id,
            "data": day.isoformat(),
            "competencia": month_ref(day.year, day.month),
            "competencia_data": month_date(day.year, day.month),
            "tipo": tipo,
            "fonte": fonte,
            "descricao": descricao,
            "valor_bruto": f"{money(bruto):.2f}",
            "descontos": f"{money(descontos):.2f}",
            "valor_liquido": f"{money(bruto - descontos):.2f}",
            "recorrente": recorrente,
            "conta_destino": "Conta principal fictícia",
            "fonte_dado": "Gerador sintético",
        }
    )
    entrada_id += 1


for month in range(1, 13):
    salary_gross = 8600.00 if month <= 6 else 9030.00  # reajuste fictício em julho
    discounts = money(salary_gross * 0.163)
    add_entrada(
        date(2025, month, 5),
        "Salário",
        "Empresa Horizonte (fictícia)",
        "Salário mensal líquido",
        salary_gross,
        discounts,
        recorrente=1,
    )
    if month in (2, 4, 6, 8, 10, 12):
        add_entrada(
            date(2025, month, 18),
            "Freelance",
            "Cliente Prisma (fictício)",
            "Projeto pontual de análise",
            rng.uniform(650, 1450),
            rng.uniform(0, 90),
        )
    if month == 3:
        add_entrada(date(2025, 3, 21), "Bônus", "Empresa Horizonte (fictícia)",
                    "Bônus semestral", 2400.00, 312.00)
    if month == 9:
        add_entrada(date(2025, 9, 19), "Bônus", "Empresa Horizonte (fictícia)",
                    "Bônus semestral", 2650.00, 344.50)
    if month == 11:
        add_entrada(date(2025, 11, 28), "13º salário", "Empresa Horizonte (fictícia)",
                    "Primeira parcela do 13º", 4515.00, 0.00)
    if month == 12:
        add_entrada(date(2025, 12, 19), "13º salário", "Empresa Horizonte (fictícia)",
                    "Segunda parcela do 13º", 4515.00, 735.00)
    if month == 1:
        add_entrada(date(2025, 1, 15), "Férias", "Empresa Horizonte (fictícia)",
                    "Adicional de férias", 2870.00, 373.10)


# ---------------------------------------------------------------- compras
merchants = {
    "Alimentação": ["Mercado Aurora", "Padaria Trigo & Sol", "Café Neblina", "Restaurante Sabor da Serra"],
    "Transporte": ["Posto Horizonte", "Mobilidade Urbana Demo", "Oficina Rota Livre"],
    "Saúde": ["Farmácia Vida Clara", "Academia Pulso", "Clínica Bem Viver Demo"],
    "Lazer": ["Cinema Lume", "Livraria Prisma", "Teatro Avenida Demo"],
    "Compras": ["Loja Vetor", "Casa Ninho", "Papelaria Origami"],
    "Assinaturas": ["Streaming Orbe", "Música em Nuvem Demo", "Armazenamento Seguro Demo"],
    "Educação": ["Escola Dados Abertos", "Cursos Horizonte Demo"],
    "Pet": ["Pet AuMigo", "Veterinária Campo Verde Demo"],
    "Viagem": ["Hotel Serra Azul Demo", "Passagens Vetor Demo"],
    "Casa": ["Utilidades Lar Demo", "Ferragens Ponte Alta"],
}
category_weights = {
    "Alimentação": 30,
    "Transporte": 14,
    "Saúde": 11,
    "Lazer": 12,
    "Compras": 13,
    "Assinaturas": 6,
    "Educação": 5,
    "Pet": 4,
    "Viagem": 2,
    "Casa": 3,
}
category_scale = {
    "Alimentação": (18, 420),
    "Transporte": (14, 310),
    "Saúde": (25, 380),
    "Lazer": (20, 260),
    "Compras": (35, 650),
    "Assinaturas": (19, 89),
    "Educação": (49, 420),
    "Pet": (35, 320),
    "Viagem": (180, 950),
    "Casa": (28, 480),
}

lancamentos: list[dict] = []
lancamento_id = 1


def invoice_status(year: int, month: int) -> str:
    ref = month_ref(year, month)
    if ref <= "2025-12":
        return "fechada"
    if ref == "2026-01":
        return "aberta"
    return "futura"


def add_lancamento(
    purchase: date,
    merchant: str,
    category: str,
    value: float,
    *,
    installment_current: int = 0,
    installment_total: int = 0,
    refund: bool = False,
    payment: bool = False,
    invoice_override: tuple[int, int] | None = None,
    description: str | None = None,
) -> dict:
    global lancamento_id
    if invoice_override:
        inv_year, inv_month = invoice_override
    else:
        inv_year, inv_month = invoice_for_purchase(
            purchase, max(0, installment_current - 1)
        )
    is_installment = installment_total > 1
    row = {
        "id": lancamento_id,
        "fatura_ref": month_ref(inv_year, inv_month),
        "fatura_status": invoice_status(inv_year, inv_month),
        "fatura_data": month_date(inv_year, inv_month),
        "data_compra": purchase.isoformat(),
        "estabelecimento": merchant,
        "descricao_original": description or merchant.upper(),
        "categoria": category,
        "categoria_detalhada": category,
        "valor": f"{money(value):.2f}",
        "eh_gasto": 0 if payment else 1,
        "eh_pagamento_fatura": 1 if payment else 0,
        "eh_estorno": 1 if refund else 0,
        "eh_parcelado": 1 if is_installment else 0,
        "tipo_compra": "parcelado" if is_installment else ("pagamento" if payment else "à vista"),
        "parcela_atual": installment_current if is_installment else 0,
        "parcela_total": installment_total if is_installment else 0,
        "fonte": "Gerador sintético",
    }
    lancamentos.append(row)
    lancamento_id += 1
    return row


categories = list(category_weights)
weights = [category_weights[c] for c in categories]
for year, month in [(2024, 12)] + [(2025, m) for m in range(1, 13)]:
    purchases = rng.randint(22, 30)
    for _ in range(purchases):
        category = rng.choices(categories, weights=weights, k=1)[0]
        merchant = rng.choice(merchants[category])
        low, high = category_scale[category]
        # Distribuição concentrada em valores cotidianos, com cauda ocasional.
        value = (low + (high - low) * (rng.random() ** 2.15)) * 0.85
        if category == "Assinaturas":
            value = rng.choice([19.90, 24.90, 34.90, 49.90, 59.90, 89.90])
            day = rng.choice([6, 10, 15, 20])
        else:
            # Fins de semana um pouco mais prováveis, sem virar regra rígida.
            day = rng.randint(1, 28)
            if rng.random() < 0.28:
                day = rng.randint(24, 28)
        add_lancamento(date(year, month, day), merchant, category, value)

# Planos parcelados fictícios. A primeira parcela é consumo novo; as demais
# são compromisso já contratado.
plans = [
    (date(2025, 1, 12), "Loja Vetor", "Compras", 2199.00, 10),
    (date(2025, 2, 8), "Casa Ninho", "Casa", 1320.00, 6),
    (date(2025, 3, 16), "Escola Dados Abertos", "Educação", 2760.00, 12),
    (date(2025, 4, 9), "Hotel Serra Azul Demo", "Viagem", 3180.00, 8),
    (date(2025, 5, 14), "Oficina Rota Livre", "Transporte", 1500.00, 6),
    (date(2025, 6, 11), "Clínica Bem Viver Demo", "Saúde", 2070.00, 9),
    (date(2025, 8, 17), "Loja Vetor", "Compras", 2499.00, 10),
    (date(2025, 9, 13), "Passagens Vetor Demo", "Viagem", 2940.00, 10),
    (date(2025, 10, 18), "Casa Ninho", "Casa", 1680.00, 8),
    (date(2025, 11, 7), "Escola Dados Abertos", "Educação", 1800.00, 6),
]
parcelamentos: list[dict] = []
projecao_parcelas: list[dict] = []
last_known_invoice = (2026, 2)

for plan_id, (purchase, merchant, category, total, installments) in enumerate(plans, 1):
    installment_value = money(total / installments)
    # Ajusta a última parcela para a soma fechar exatamente no total.
    values = [installment_value] * installments
    values[-1] = money(total - installment_value * (installments - 1))
    last_seen = 0
    remaining = 0.0
    remaining_count = 0
    ends = purchase
    for index, value in enumerate(values, 1):
        row = add_lancamento(
            purchase,
            merchant,
            category,
            value,
            installment_current=index,
            installment_total=installments,
            description=f"{merchant.upper()} {index:02d}/{installments:02d}",
        )
        inv = tuple(map(int, row["fatura_ref"].split("-")))
        ends = date(inv[0], inv[1], 1)
        if inv <= last_known_invoice:
            last_seen = index
        else:
            remaining = money(remaining + value)
            remaining_count += 1
            projecao_parcelas.append(
                {
                    "mes_ref": row["fatura_ref"],
                    "mes_data": row["fatura_data"],
                    "estabelecimento": merchant,
                    "categoria": category,
                    "parcela_numero": index,
                    "valor": f"{value:.2f}",
                    "tipo": "parcela contratada",
                }
            )
    parcelamentos.append(
        {
            "id": plan_id,
            "estabelecimento": merchant,
            "categoria": category,
            "valor_parcela": f"{installment_value:.2f}",
            "total_parcelas": installments,
            "ultima_parcela_vista": last_seen,
            "ultima_fatura": month_ref(*last_known_invoice),
            "parcelas_restantes": remaining_count,
            "valor_restante": f"{remaining:.2f}",
            "compra_total_estimada": f"{total:.2f}",
            "ativo": 1 if remaining_count else 0,
            "termina_em": month_ref(ends.year, ends.month),
        }
    )

# Estornos fictícios: reduzem o gasto da fatura em que aparecem.
for purchase, merchant, category, value in [
    (date(2025, 3, 22), "Loja Vetor", "Compras", -129.90),
    (date(2025, 6, 19), "Hotel Serra Azul Demo", "Viagem", -240.00),
    (date(2025, 9, 25), "Farmácia Vida Clara", "Saúde", -58.40),
    (date(2025, 11, 16), "Cinema Lume", "Lazer", -42.00),
]:
    add_lancamento(purchase, merchant, category, value, refund=True,
                   description=f"ESTORNO {merchant.upper()}")

# Gastos internacionais fictícios, já incluídos como lançamentos.
international_specs = [
    (date(2025, 4, 18), "Café Meridiano Demo", "Lisboa, Portugal", 18.50),
    (date(2025, 7, 9), "Livraria Atlântico Demo", "Madri, Espanha", 42.00),
    (date(2025, 10, 14), "Bistrô Jardim Demo", "Montreal, Canadá", 36.75),
    (date(2025, 12, 6), "Loja Farol Demo", "Cidade do Cabo, África do Sul", 64.20),
]
gastos_internacionais: list[dict] = []
for idx, (purchase, merchant, place, usd) in enumerate(international_specs, 1):
    fx = rate_on(purchase)
    brl = money(usd * fx)
    iof = money(brl * 0.035)
    total = money(brl + iof)
    add_lancamento(purchase, merchant, "Viagem", total,
                   description=f"{merchant.upper()} INTERNACIONAL")
    gastos_internacionais.append(
        {
            "id": idx,
            "data_compra": purchase.isoformat(),
            "estabelecimento": merchant,
            "cidade_pais": place,
            "moeda_original": "USD",
            "valor_original_estimado": f"{usd:.2f}",
            "cotacao_brl": f"{fx:.4f}",
            "cotacao_fonte": "Série sintética inspirada na PTAX",
            "valor_usd_estimado": f"{usd:.2f}",
            "valor_brl": f"{brl:.2f}",
            "iof_brl": f"{iof:.2f}",
            "total_brl": f"{total:.2f}",
        }
    )

# Ordena por fatura/data antes de criar pagamentos e faturas.
lancamentos.sort(key=lambda r: (r["fatura_ref"], r["data_compra"], r["id"]))

# Totais preliminares por fatura, sem pagamentos.
preliminary: dict[str, float] = defaultdict(float)
for row in lancamentos:
    if int(row["eh_gasto"]):
        preliminary[row["fatura_ref"]] = money(
            preliminary[row["fatura_ref"]] + float(row["valor"])
        )

# Pagamento da fatura anterior aparece na fatura seguinte, mas não é gasto.
for ref in sorted(preliminary):
    year, month = map(int, ref.split("-"))
    if invoice_status(year, month) != "fechada":
        continue
    next_year, next_month = add_months(year, month, 1)
    add_lancamento(
        date(next_year, next_month, 10),
        "Pagamento de fatura",
        "Pagamento",
        -preliminary[ref],
        payment=True,
        invoice_override=(next_year, next_month),
        description=f"PAGAMENTO FATURA {ref}",
    )

lancamentos.sort(key=lambda r: (r["fatura_ref"], r["data_compra"], r["id"]))
for new_id, row in enumerate(lancamentos, 1):
    row["id"] = new_id

# ---------------------------------------------------------------- faturas
by_invoice: dict[str, list[dict]] = defaultdict(list)
for row in lancamentos:
    by_invoice[row["fatura_ref"]].append(row)

faturas: list[dict] = []
for ref in sorted(by_invoice):
    year, month = map(int, ref.split("-"))
    rows = by_invoice[ref]
    expenses = [r for r in rows if int(r["eh_gasto"])]
    total = money(sum(float(r["valor"]) for r in expenses))
    positive = money(sum(float(r["valor"]) for r in expenses if float(r["valor"]) > 0))
    refunds = money(sum(float(r["valor"]) for r in expenses if int(r["eh_estorno"])))
    payments = money(sum(float(r["valor"]) for r in rows if int(r["eh_pagamento_fatura"])))
    installment = money(sum(float(r["valor"]) for r in expenses if int(r["eh_parcelado"])))
    cash = money(total - installment)
    faturas.append(
        {
            "fatura_ref": ref,
            "fatura_data": month_date(year, month),
            "status": invoice_status(year, month),
            "total_declarado": f"{total:.2f}",
            "gasto_liquido": f"{total:.2f}",
            "soma_positiva": f"{positive:.2f}",
            "estornos": f"{refunds:.2f}",
            "pagamentos_fatura_anterior": f"{payments:.2f}",
            "parcelado": f"{installment:.2f}",
            "a_vista_liquido": f"{cash:.2f}",
            "n_lancamentos_gasto": len(expenses),
            "n_parcelas": sum(1 for r in expenses if int(r["eh_parcelado"])),
            "diferenca_reconciliacao": "0.00",
            "meta_mensal": f"{META_MENSAL:.2f}",
        }
    )

# Projeção mensal somente com parcelas já contratadas após a última fatura.
projection_by_month: dict[str, float] = defaultdict(float)
for row in projecao_parcelas:
    projection_by_month[row["mes_ref"]] = money(
        projection_by_month[row["mes_ref"]] + float(row["valor"])
    )
projecao_mensal = []
for ref in sorted(projection_by_month):
    year, month = map(int, ref.split("-"))
    value = projection_by_month[ref]
    projecao_mensal.append(
        {
            "mes_ref": ref,
            "mes_data": month_date(year, month),
            "parcelas_contratadas": f"{value:.2f}",
            "meta_mensal": f"{META_MENSAL:.2f}",
            "folga_para_meta": f"{money(META_MENSAL - value):.2f}",
        }
    )

# Fluxo mensal: entradas da competência versus fatura que vence no mês.
income_by_month: dict[str, float] = defaultdict(float)
salary_by_month: dict[str, float] = defaultdict(float)
for row in entradas:
    income_by_month[row["competencia"]] = money(
        income_by_month[row["competencia"]] + float(row["valor_liquido"])
    )
    if row["tipo"] == "Salário":
        salary_by_month[row["competencia"]] = money(
            salary_by_month[row["competencia"]] + float(row["valor_liquido"])
        )

new_purchases_by_month: dict[str, float] = defaultdict(float)
for row in lancamentos:
    is_new = int(row["eh_gasto"]) and (
        not int(row["eh_parcelado"]) or int(row["parcela_atual"]) == 1
    )
    if is_new:
        ref = row["data_compra"][:7]
        new_purchases_by_month[ref] = money(
            new_purchases_by_month[ref] + float(row["valor"])
        )

invoice_by_month = {r["fatura_ref"]: float(r["total_declarado"]) for r in faturas}
fluxo_mensal: list[dict] = []
for month in range(1, 13):
    ref = month_ref(2025, month)
    income = income_by_month[ref]
    invoice = invoice_by_month.get(ref, 0.0)
    balance = money(income - invoice)
    fluxo_mensal.append(
        {
            "competencia": ref,
            "competencia_data": month_date(2025, month),
            "entradas_liquidas": f"{income:.2f}",
            "salario_liquido": f"{salary_by_month[ref]:.2f}",
            "compras_novas": f"{new_purchases_by_month[ref]:.2f}",
            "fatura_vencimento": f"{invoice:.2f}",
            "saldo_apos_fatura": f"{balance:.2f}",
            "comprometimento_fatura": f"{(invoice / income if income else 0):.4f}",
            "taxa_sobra": f"{(balance / income if income else 0):.4f}",
        }
    )

# ---------------------------------------------------------------- investimentos
investimentos_posicao = [
    {"id": 1, "ativo": "Tesouro Horizonte 2030 (fictício)", "produto": "Renda fixa fictícia",
     "classe": "Renda fixa", "instituicao": "Corretora Prisma Demo", "quantidade": "18.2500",
     "preco_fechamento": "812.40", "valor_atualizado": "14826.30", "data_posicao": "2025-12-31"},
    {"id": 2, "ativo": "Fundo Índice Aurora (fictício)", "produto": "Fundo de índice fictício",
     "classe": "Fundos", "instituicao": "Corretora Prisma Demo", "quantidade": "420.0000",
     "preco_fechamento": "31.85", "valor_atualizado": "13377.00", "data_posicao": "2025-12-31"},
    {"id": 3, "ativo": "ALFA11 (fictício)", "produto": "Fundo imobiliário fictício",
     "classe": "FIIs", "instituicao": "Corretora Prisma Demo", "quantidade": "260.0000",
     "preco_fechamento": "92.30", "valor_atualizado": "23998.00", "data_posicao": "2025-12-31"},
    {"id": 4, "ativo": "BETA3 (fictício)", "produto": "Ação fictícia",
     "classe": "Ações", "instituicao": "Corretora Prisma Demo", "quantidade": "380.0000",
     "preco_fechamento": "27.45", "valor_atualizado": "10431.00", "data_posicao": "2025-12-31"},
    {"id": 5, "ativo": "CDB Serra Azul (fictício)", "produto": "CDB fictício",
     "classe": "Renda fixa", "instituicao": "Banco Horizonte Demo", "quantidade": "1.0000",
     "preco_fechamento": "9875.60", "valor_atualizado": "9875.60", "data_posicao": "2025-12-31"},
]

investimentos_anual = [
    {"ano": 2021, "ano_data": "2021-01-01", "patrimonio_fim_ano": "8420.00", "proventos_ano": "96.40", "fonte": "Gerador sintético"},
    {"ano": 2022, "ano_data": "2022-01-01", "patrimonio_fim_ano": "17680.00", "proventos_ano": "284.75", "fonte": "Gerador sintético"},
    {"ano": 2023, "ano_data": "2023-01-01", "patrimonio_fim_ano": "31940.00", "proventos_ano": "612.30", "fonte": "Gerador sintético"},
    {"ano": 2024, "ano_data": "2024-01-01", "patrimonio_fim_ano": "51260.00", "proventos_ano": "1048.90", "fonte": "Gerador sintético"},
    {"ano": 2025, "ano_data": "2025-01-01", "patrimonio_fim_ano": "72507.90", "proventos_ano": "1632.45", "fonte": "Gerador sintético"},
]

proventos: list[dict] = []
provento_id = 1
for month in range(1, 13):
    value = money(92 + month * 3.7 + rng.uniform(-8, 14))
    proventos.append(
        {"id": provento_id, "ano": 2025, "ano_data": "2025-01-01",
         "ativo": "ALFA11 (fictício)", "tipo_evento": "Rendimento fictício",
         "valor_liquido": f"{value:.2f}"}
    )
    provento_id += 1
for month in (3, 6, 9, 12):
    value = money(rng.uniform(68, 142))
    proventos.append(
        {"id": provento_id, "ano": 2025, "ano_data": "2025-01-01",
         "ativo": "BETA3 (fictício)", "tipo_evento": "Dividendo fictício",
         "valor_liquido": f"{value:.2f}"}
    )
    provento_id += 1
# Ajusta o último provento para fechar o total anual declarado.
current_total = money(sum(float(r["valor_liquido"]) for r in proventos))
adjustment = money(1632.45 - current_total)
proventos[-1]["valor_liquido"] = f"{money(float(proventos[-1]['valor_liquido']) + adjustment):.2f}"

movimentacoes: list[dict] = []
mov_id = 1
for month in range(1, 13):
    aporte = 900.00 if month <= 6 else 1100.00
    movimentacoes.append(
        {"id": mov_id, "entrada_saida": "Entrada", "data": f"2025-{month:02d}-08",
         "movimentacao": "Aporte mensal fictício", "produto": "Fundo Índice Aurora (fictício)",
         "instituicao": "Corretora Prisma Demo", "quantidade": f"{aporte / 30:.4f}",
         "valor_operacao": f"{aporte:.2f}"}
    )
    mov_id += 1

negociacoes = [
    {"id": 1, "data": "2025-02-12", "tipo": "Compra", "mercado": "Mercado fictício",
     "ativo": "ALFA11 (fictício)", "quantidade": "40.0000", "preco": "88.50", "valor": "3540.00"},
    {"id": 2, "data": "2025-08-20", "tipo": "Compra", "mercado": "Mercado fictício",
     "ativo": "BETA3 (fictício)", "quantidade": "120.0000", "preco": "24.90", "valor": "2988.00"},
]

cartoes = [
    {"id": 1, "cartao": "Cartão Aurora Demo", "limite": "18000.00",
     "fatura_atual_ref": "2026-01", "obs": "Cartão principal da persona fictícia"},
    {"id": 2, "cartao": "Cartão Prisma Demo", "limite": "9000.00",
     "fatura_atual_ref": "", "obs": "Sem fatura na demonstração"},
]

metas = [
    {"id": 1, "meta": "Teto mensal da fatura", "valor_alvo": f"{META_MENSAL:.2f}",
     "unidade": "BRL/mês", "status": "ativa"},
    {"id": 2, "meta": "Reserva de emergência", "valor_alvo": "45000.00",
     "unidade": "BRL", "status": "em andamento"},
    {"id": 3, "meta": "Taxa de sobra após fatura", "valor_alvo": "0.25",
     "unidade": "proporção das entradas", "status": "ativa"},
]

fontes = [
    {"id": 1, "fonte": "Entradas sintéticas", "conteudo": "Salário, freelance, bônus, férias e 13º fictícios", "status": "ok", "atualizado_em": "2025-12-31"},
    {"id": 2, "fonte": "Faturas sintéticas", "conteudo": "Compras, parcelas, estornos e pagamentos fictícios", "status": "ok", "atualizado_em": "2025-12-31"},
    {"id": 3, "fonte": "Investimentos sintéticos", "conteudo": "Posição, proventos e aportes fictícios", "status": "ok", "atualizado_em": "2025-12-31"},
    {"id": 4, "fonte": "Câmbio sintético", "conteudo": "Série diária fictícia inspirada na PTAX", "status": "ok", "atualizado_em": "2025-12-31"},
]

# ---------------------------------------------------------------- escrita
write_csv("entradas.csv", entradas, list(entradas[0]))
write_csv("lancamentos.csv", lancamentos, list(lancamentos[0]))
write_csv("faturas.csv", faturas, list(faturas[0]))
write_csv("fluxo_mensal.csv", fluxo_mensal, list(fluxo_mensal[0]))
write_csv("parcelamentos.csv", parcelamentos, list(parcelamentos[0]))
write_csv("projecao_parcelas.csv", projecao_parcelas, list(projecao_parcelas[0]))
write_csv("projecao_mensal.csv", projecao_mensal, list(projecao_mensal[0]))
write_csv("gastos_internacionais.csv", gastos_internacionais, list(gastos_internacionais[0]))
write_csv("cambio_diario.csv", cambio, list(cambio[0]))
write_csv("investimentos_posicao.csv", investimentos_posicao, list(investimentos_posicao[0]))
write_csv("investimentos_anual.csv", investimentos_anual, list(investimentos_anual[0]))
write_csv("proventos.csv", proventos, list(proventos[0]))
write_csv("movimentacoes.csv", movimentacoes, list(movimentacoes[0]))
write_csv("negociacoes.csv", negociacoes, list(negociacoes[0]))
write_csv("cartoes.csv", cartoes, list(cartoes[0]))
write_csv("metas.csv", metas, list(metas[0]))
write_csv("fontes.csv", fontes, list(fontes[0]))

print(f"Persona: {PERSONA}")
print(f"Entradas 2025: R$ {sum(float(r['valor_liquido']) for r in entradas):,.2f}")
print(f"Compras novas 2025: R$ {sum(value for ref, value in new_purchases_by_month.items() if ref.startswith('2025')):,.2f}")

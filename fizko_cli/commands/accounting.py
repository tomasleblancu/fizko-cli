"""Accounting commands."""

import json
from typing import Optional

import typer

from fizko_cli import client

app = typer.Typer(help="Contabilidad: plan de cuentas, asientos, reportes, obligaciones, movimientos bancarios.")


# ---------------------------------------------------------------------------
# Chart of accounts
# ---------------------------------------------------------------------------

@app.command()
def accounts(
    company: str = typer.Option(..., help="UUID de la empresa"),
    tree: bool = typer.Option(False, help="Devolver en estructura de árbol"),
):
    """Listar plan de cuentas."""
    params = {"company": company}
    if tree:
        params["tree"] = "1"
    data = client.get("/api/accounting/accounts", params)
    client.output(data)


# ---------------------------------------------------------------------------
# Journal entries
# ---------------------------------------------------------------------------

@app.command(name="journal-entries")
def journal_entries(
    company: str = typer.Option(..., help="UUID de la empresa"),
    period: Optional[str] = typer.Option(None, help="Período YYYY-MM"),
    limit: Optional[int] = typer.Option(None, help="Límite de resultados"),
    offset: Optional[int] = typer.Option(None, help="Offset de paginación"),
):
    """Listar asientos contables."""
    data = client.get("/api/accounting/journal-entries", {
        "company": company,
        "period": period,
        "limit": limit,
        "offset": offset,
    })
    client.output(data)


@app.command(name="journal-entry")
def journal_entry(
    entry_id: str = typer.Argument(help="UUID del asiento contable"),
):
    """Obtener detalle de un asiento contable."""
    data = client.get(f"/api/accounting/journal-entries/{entry_id}")
    client.output(data)


# ---------------------------------------------------------------------------
# Financial reports
# ---------------------------------------------------------------------------

@app.command(name="balance-report")
def balance_report(
    company_id: str = typer.Option(..., help="UUID de la empresa"),
    period_from: str = typer.Option(..., help="Período inicio YYYY-MM"),
    period_to: str = typer.Option(..., help="Período fin YYYY-MM"),
    cost_center_id: Optional[str] = typer.Option(None, help="UUID centro de costo"),
):
    """Balance de 8 columnas."""
    data = client.get("/api/accounting/balance-report", {
        "company_id": company_id,
        "period_from": period_from,
        "period_to": period_to,
        "cost_center_id": cost_center_id,
    })
    client.output(data)


@app.command(name="income-statement")
def income_statement(
    company_id: str = typer.Option(..., help="UUID de la empresa"),
    period_from: str = typer.Option(..., help="Período inicio YYYY-MM"),
    period_to: str = typer.Option(..., help="Período fin YYYY-MM"),
    cost_center_id: Optional[str] = typer.Option(None, help="UUID centro de costo"),
):
    """Estado de resultados (EERR)."""
    data = client.get("/api/accounting/reports/income-statement", {
        "company_id": company_id,
        "period_from": period_from,
        "period_to": period_to,
        "cost_center_id": cost_center_id,
    })
    client.output(data)


@app.command(name="general-journal")
def general_journal(
    company_id: str = typer.Option(..., help="UUID de la empresa"),
    period: str = typer.Option(..., help="Período YYYY-MM"),
    page: Optional[int] = typer.Option(None, help="Número de página"),
    page_size: Optional[int] = typer.Option(None, help="Tamaño de página"),
):
    """Libro diario."""
    data = client.get("/api/accounting/reports/general-journal", {
        "company_id": company_id,
        "period": period,
        "page": page,
        "page_size": page_size,
    })
    client.output(data)


@app.command(name="general-ledger")
def general_ledger(
    company_id: str = typer.Option(..., help="UUID de la empresa"),
    period_from: str = typer.Option(..., help="Período inicio YYYY-MM"),
    period_to: str = typer.Option(..., help="Período fin YYYY-MM"),
    account_id: Optional[str] = typer.Option(None, help="UUID de cuenta específica"),
):
    """Libro mayor."""
    data = client.get("/api/accounting/reports/general-ledger", {
        "company_id": company_id,
        "period_from": period_from,
        "period_to": period_to,
        "account_id": account_id,
    })
    client.output(data)


@app.command(name="classified-balance")
def classified_balance(
    company_id: str = typer.Option(..., help="UUID de la empresa"),
    period: Optional[str] = typer.Option(None, help="Período YYYY-MM (o usar period_from/period_to)"),
    period_from: Optional[str] = typer.Option(None, help="Período inicio YYYY-MM"),
    period_to: Optional[str] = typer.Option(None, help="Período fin YYYY-MM"),
    cost_center_id: Optional[str] = typer.Option(None, help="UUID centro de costo"),
):
    """Balance clasificado."""
    data = client.get("/api/accounting/reports/classified-balance", {
        "company_id": company_id,
        "period": period,
        "period_from": period_from,
        "period_to": period_to,
        "cost_center_id": cost_center_id,
    })
    client.output(data)


@app.command(name="rli-balance")
def rli_balance(
    company_id: str = typer.Option(..., help="UUID de la empresa"),
    period_from: str = typer.Option(..., help="Período inicio YYYY-MM"),
    period_to: str = typer.Option(..., help="Período fin YYYY-MM"),
):
    """Balance RLI (Renta Líquida Imponible)."""
    data = client.get("/api/accounting/reports/rli-balance", {
        "company_id": company_id,
        "period_from": period_from,
        "period_to": period_to,
    })
    client.output(data)


# ---------------------------------------------------------------------------
# Progress
# ---------------------------------------------------------------------------

@app.command()
def progress(
    company_id: str = typer.Option(..., help="UUID de la empresa"),
    period: Optional[str] = typer.Option(None, help="Período YYYY-MM"),
):
    """Avance contable de la empresa."""
    data = client.get("/api/accounting/progress", {
        "company_id": company_id,
        "period": period,
    })
    client.output(data)


# ---------------------------------------------------------------------------
# Obligations (obligaciones contables)
# ---------------------------------------------------------------------------

@app.command()
def obligations(
    company: str = typer.Option(..., help="UUID de la empresa"),
    obligation_type: Optional[str] = typer.Option(None, help="Tipo: payable o receivable"),
    status: Optional[str] = typer.Option(None, help="Estado: pending, partial, paid, overdue"),
    period: Optional[str] = typer.Option(None, help="Período YYYY-MM"),
    limit: int = typer.Option(30, help="Límite de resultados"),
    offset: int = typer.Option(0, help="Offset de paginación"),
):
    """Listar obligaciones contables (cuentas por pagar/cobrar)."""
    data = client.get("/api/accounting/obligations/", {
        "company": company,
        "obligation_type": obligation_type,
        "status": status,
        "period": period,
        "limit": limit,
        "offset": offset,
    })
    client.output(data)


@app.command()
def obligation(
    obligation_id: str = typer.Argument(help="UUID de la obligación"),
):
    """Obtener detalle de una obligación."""
    data = client.get(f"/api/accounting/obligations/{obligation_id}/")
    client.output(data)


@app.command()
def contabilizar(
    obligation_id: str = typer.Argument(help="UUID de la obligación"),
    lines: Optional[str] = typer.Option(None, help='Líneas del asiento JSON: [{"account_code":"5101","debit":1000,"credit":0}]'),
    account_code: Optional[str] = typer.Option(None, help="Código de cuenta (modo legacy)"),
    description: Optional[str] = typer.Option(None, help="Descripción del asiento"),
):
    """Contabilizar una obligación. Sin parámetros adicionales, auto-genera el asiento."""
    body: dict = {}
    if lines:
        body["lines"] = json.loads(lines)
    if account_code:
        body["account_code"] = account_code
    if description:
        body["description"] = description
    data = client.post(f"/api/accounting/obligations/{obligation_id}/contabilizar/", body)
    client.output(data)


@app.command()
def descontabilizar(
    obligation_id: str = typer.Argument(help="UUID de la obligación"),
):
    """Eliminar el asiento contable de una obligación."""
    data = client.post(f"/api/accounting/obligations/{obligation_id}/descontabilizar/")
    client.output(data)


@app.command()
def abonar(
    obligation_id: str = typer.Argument(help="UUID de la obligación"),
    amount: float = typer.Option(..., help="Monto del abono"),
    payment_type: str = typer.Option(..., help="Tipo: cash, check, third_party, international, factoring, bad_debt"),
    notes: str = typer.Option("", help="Notas opcionales"),
    contabilizar: bool = typer.Option(True, help="Auto-contabilizar el pago (default: sí)"),
):
    """Registrar un pago (abono) en una obligación. Por defecto también genera el asiento."""
    body = {
        "amount": amount,
        "payment_type": payment_type,
        "notes": notes,
        "contabilizar": contabilizar,
    }
    data = client.post(f"/api/accounting/obligations/{obligation_id}/abonar/", body)
    client.output(data)


# ---------------------------------------------------------------------------
# Bank movements (movimientos bancarios)
# ---------------------------------------------------------------------------

@app.command(name="bank-movements")
def bank_movements(
    company: str = typer.Option(..., help="UUID de la empresa"),
    status: Optional[str] = typer.Option(None, help="Estado: pending, reconciled, matched, split"),
    classification: Optional[str] = typer.Option(None, help="Filtrar por clasificación"),
    period: Optional[str] = typer.Option(None, help="Filtrar por fecha (prefijo YYYY-MM)"),
    limit: int = typer.Option(30, help="Límite de resultados"),
    offset: int = typer.Option(0, help="Offset de paginación"),
):
    """Listar movimientos bancarios."""
    params: dict = {
        "company": company,
        "status": status,
        "limit": limit,
        "offset": offset,
    }
    if classification:
        params["classification__icontains"] = classification
    if period:
        params["date__gte"] = f"{period}-01"
    data = client.get("/api/accounting/bank-movements/", params)
    client.output(data)


@app.command(name="bank-movement")
def bank_movement(
    movement_id: str = typer.Argument(help="UUID del movimiento"),
):
    """Obtener detalle de un movimiento bancario."""
    data = client.get(f"/api/accounting/bank-movements/{movement_id}/")
    client.output(data)


@app.command(name="classify-movement")
def classify_movement(
    movement_id: str = typer.Argument(help="UUID del movimiento"),
    classification: str = typer.Option(..., help="Clasificación (ej: 'Gasto Operacional')"),
    document_type: Optional[str] = typer.Option(None, help="Tipo documento (ej: 'Factura')"),
    comment: Optional[str] = typer.Option(None, help="Comentario"),
):
    """Clasificar un movimiento bancario."""
    body: dict = {"classification": classification}
    if document_type:
        body["document_type"] = document_type
    if comment:
        body["comment"] = comment
    data = client.patch(f"/api/accounting/bank-movements/{movement_id}/classify/", body)
    client.output(data)


@app.command(name="contabilizar-movement")
def contabilizar_movement(
    movement_id: str = typer.Argument(help="UUID del movimiento"),
    account_code: str = typer.Option(..., help="Código de cuenta contrapartida (ej: '5101')"),
    description: Optional[str] = typer.Option(None, help="Descripción del asiento"),
):
    """Contabilizar un movimiento bancario."""
    body: dict = {"account_code": account_code}
    if description:
        body["description"] = description
    data = client.post(f"/api/accounting/bank-movements/{movement_id}/contabilizar/", body)
    client.output(data)


@app.command(name="descontabilizar-movement")
def descontabilizar_movement(
    movement_id: str = typer.Argument(help="UUID del movimiento"),
):
    """Eliminar el asiento contable de un movimiento bancario."""
    data = client.post(f"/api/accounting/bank-movements/{movement_id}/descontabilizar/", {})
    client.output(data)


# ---------------------------------------------------------------------------
# Reconciliation (conciliación)
# ---------------------------------------------------------------------------

@app.command()
def reconcile(
    movement_id: str = typer.Option(..., help="UUID del movimiento bancario"),
    obligation_id: str = typer.Option(..., help="UUID de la obligación"),
    amount: Optional[float] = typer.Option(None, help="Monto (auto-detecta si no se proporciona)"),
    notes: str = typer.Option("", help="Notas"),
):
    """Conciliar un movimiento bancario con una obligación."""
    body: dict = {
        "bank_movement_id": movement_id,
        "obligation_id": obligation_id,
        "notes": notes,
    }
    if amount is not None:
        body["amount"] = amount
    data = client.post("/api/accounting/reconciliation/match", body)
    client.output(data)


@app.command(name="reconciliation-suggestions")
def reconciliation_suggestions(
    company: str = typer.Option(..., help="UUID de la empresa"),
    movement_id: Optional[str] = typer.Option(None, help="UUID del movimiento (o todos los pendientes)"),
):
    """Obtener sugerencias de conciliación."""
    params: dict = {"company": company}
    if movement_id:
        params["bank_movement_id"] = movement_id
    data = client.get("/api/accounting/reconciliation/suggestions", params)
    client.output(data)


@app.command(name="reconciliation-status")
def reconciliation_status(
    company: str = typer.Option(..., help="UUID de la empresa"),
    period: Optional[str] = typer.Option(None, help="Período YYYY-MM"),
):
    """Estado de conciliación de la empresa."""
    data = client.get("/api/accounting/reconciliation/status", {
        "company": company,
        "period": period,
    })
    client.output(data)


@app.command(name="auto-reconcile")
def auto_reconcile(
    company: str = typer.Option(..., help="UUID de la empresa"),
):
    """Ejecutar auto-conciliación (matches de alta confianza)."""
    data = client.post("/api/accounting/reconciliation/auto", {
        "company": company,
    })
    client.output(data)


# ---------------------------------------------------------------------------
# Create obligation from movement
# ---------------------------------------------------------------------------

@app.command(name="obligation-from-movement")
def obligation_from_movement(
    movement_id: str = typer.Argument(help="UUID del movimiento bancario"),
    classification: Optional[str] = typer.Option(None, help="Clasificación del movimiento (si no tiene)"),
    obligation_type: Optional[str] = typer.Option(None, help="Tipo: payable o receivable (auto-detecta)"),
    notes: str = typer.Option("", help="Notas"),
):
    """Crear obligación desde un movimiento bancario y auto-conciliar."""
    body: dict = {
        "bank_movement_id": movement_id,
        "notes": notes,
    }
    if classification:
        body["classification"] = classification
    if obligation_type:
        body["obligation_type_override"] = obligation_type
    data = client.post("/api/accounting/obligations/from-movement", body)
    client.output(data)


# ---------------------------------------------------------------------------
# Sync obligations
# ---------------------------------------------------------------------------

@app.command(name="sync-obligations")
def sync_obligations(
    company_id: str = typer.Option(..., help="UUID de la empresa"),
    period_from: str = typer.Option(..., help="Período inicio YYYY-MM"),
    period_to: str = typer.Option(..., help="Período fin YYYY-MM"),
):
    """Sincronizar obligaciones desde documentos tributarios."""
    data = client.post("/api/accounting/obligations/sync", {
        "company_id": company_id,
        "period_from": period_from,
        "period_to": period_to,
    })
    client.output(data)

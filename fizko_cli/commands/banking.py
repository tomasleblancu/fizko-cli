"""Bank movements and reconciliation commands."""

from typing import Optional

import typer

from fizko_cli import client

app = typer.Typer(help="Movimientos bancarios, clasificación y conciliación.")


# ---------------------------------------------------------------------------
# Bank movements (movimientos bancarios)
# ---------------------------------------------------------------------------

@app.command(name="movements")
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


@app.command(name="movement")
def bank_movement(
    movement_id: str = typer.Argument(help="UUID del movimiento"),
):
    """Obtener detalle de un movimiento bancario."""
    data = client.get(f"/api/accounting/bank-movements/{movement_id}/")
    client.output(data)


@app.command(name="classify")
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


@app.command(name="contabilizar")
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


@app.command(name="descontabilizar")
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


@app.command(name="suggestions")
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


@app.command(name="status")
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

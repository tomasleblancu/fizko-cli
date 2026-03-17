"""Machine-readable schema of all CLI commands for AI agent discovery."""

SCHEMA = {
    "name": "fizko",
    "description": "CLI for the Fizko API. Query tax documents, accounting reports, and company data for Chilean businesses. All commands output JSON to stdout. Errors go to stderr as JSON with exit code 1.",
    "auth": "Run 'fizko login' to authenticate, or set FIZKO_API_KEY env var. Credentials are stored in ~/.config/fizko/credentials.json.",
    "global_flags": {
        "--compact": "Output JSON without indentation (smaller output for programmatic use)"
    },
    "tip": "Start with 'fizko companies list' to get company UUIDs, then use those UUIDs in other commands.",
    "commands": {
        "companies list": {
            "description": "List all companies the authenticated user has access to. Returns array of companies with id, rut, business_name, tax_info.",
            "options": {
                "--page": {"type": "int", "required": False, "description": "Page number for pagination"}
            },
            "example": "fizko companies list"
        },
        "companies get": {
            "description": "Get full detail of a single company including tax_info, settings, and representatives.",
            "args": {
                "company_id": {"type": "UUID", "required": True, "description": "Company UUID"}
            },
            "example": "fizko companies get 550e8400-e29b-41d4-a716-446655440000"
        },
        "tax purchases": {
            "description": "List purchase documents (facturas de compra). Returns paginated list with supplier info, amounts, IVA, document type, and period.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period-year": {"type": "int", "required": False, "description": "Filter by year (e.g. 2026)"},
                "--period-month": {"type": "int", "required": False, "description": "Filter by month (1-12)"},
                "--document-type": {"type": "str", "required": False, "description": "DTE type code (33=factura, 34=exenta, 61=nota credito)"},
                "--page": {"type": "int", "required": False, "description": "Page number"}
            },
            "example": "fizko tax purchases --company UUID --period-year 2026 --period-month 1"
        },
        "tax purchase": {
            "description": "Get full detail of a single purchase document.",
            "args": {
                "purchase_id": {"type": "UUID", "required": True, "description": "Purchase document UUID"}
            },
            "example": "fizko tax purchase 550e8400-e29b-41d4-a716-446655440000"
        },
        "tax sales": {
            "description": "List sales documents (facturas de venta). Returns paginated list with customer info, amounts, IVA, document type, and period.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period-year": {"type": "int", "required": False, "description": "Filter by year"},
                "--period-month": {"type": "int", "required": False, "description": "Filter by month (1-12)"},
                "--document-type": {"type": "str", "required": False, "description": "DTE type code"},
                "--page": {"type": "int", "required": False, "description": "Page number"}
            },
            "example": "fizko tax sales --company UUID --period-year 2026 --period-month 3"
        },
        "tax sale": {
            "description": "Get full detail of a single sales document.",
            "args": {
                "sale_id": {"type": "UUID", "required": True, "description": "Sales document UUID"}
            },
            "example": "fizko tax sale UUID"
        },
        "tax contacts": {
            "description": "List tax contacts (suppliers and customers). Returns business_name, rut, is_supplier, is_customer.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--page": {"type": "int", "required": False, "description": "Page number"}
            },
            "example": "fizko tax contacts --company UUID"
        },
        "tax documents": {
            "description": "List ALL tax documents unified (purchases + sales + honorarios) sorted by date. Best for getting a complete view of transactions.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": False, "description": "Period YYYY-MM"},
                "--start-date": {"type": "str", "required": False, "description": "Start date YYYY-MM-DD"},
                "--end-date": {"type": "str", "required": False, "description": "End date YYYY-MM-DD"},
                "--limit": {"type": "int", "required": False, "description": "Results per page (default 100)"},
                "--offset": {"type": "int", "required": False, "description": "Pagination offset"}
            },
            "example": "fizko tax documents --company-id UUID --period 2026-01"
        },
        "tax document": {
            "description": "Get full detail of any tax document by its UUID (purchase, sale, or honorario).",
            "args": {
                "document_id": {"type": "UUID", "required": True, "description": "Document UUID"}
            },
            "example": "fizko tax document UUID"
        },
        "tax documents-summary": {
            "description": "Get transaction count summary by document type for the last 3 months. Useful for understanding transaction volume.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"}
            },
            "example": "fizko tax documents-summary --company-id UUID"
        },
        "tax f29": {
            "description": "List Form 29 tax declarations (monthly VAT/income tax) grouped by period. Includes both local and SII-downloaded versions.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--year": {"type": "int", "required": False, "description": "Filter by year"},
                "--page": {"type": "int", "required": False, "description": "Page number"}
            },
            "example": "fizko tax f29 --company-id UUID --year 2026"
        },
        "tax f29-export": {
            "description": "Export documents contributing to a specific F29 code as CSV data.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--code": {"type": "str", "required": True, "description": "F29 code to export"},
                "--period": {"type": "str", "required": True, "description": "Period YYYY-MM"}
            },
            "example": "fizko tax f29-export --company-id UUID --code 538 --period 2026-01"
        },
        "tax f29-codes": {
            "description": "List all F29 codes that have exportable documents for a period.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": True, "description": "Period YYYY-MM"}
            },
            "example": "fizko tax f29-codes --company-id UUID --period 2026-01"
        },
        "tax summary": {
            "description": "Get tax summary for a period from Form 29 data. Includes IVA debito/credito, PPM, retention amounts.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": True, "description": "Period YYYY-MM"}
            },
            "example": "fizko tax summary --company-id UUID --period 2026-01"
        },
        "tax iva": {
            "description": "Get IVA (VAT) summary for a period. Shows IVA debito, credito, and balance.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": True, "description": "Period YYYY-MM"}
            },
            "example": "fizko tax iva --company-id UUID --period 2026-01"
        },
        "tax timeline": {
            "description": "Get tax timeline for the last 12 months. Shows monthly totals for purchases, sales, IVA.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"}
            },
            "example": "fizko tax timeline --company-id UUID"
        },
        "tax honorarios": {
            "description": "List boletas de honorarios (freelance receipts). Shows issuer, amount, retention, dates.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period-year": {"type": "int", "required": False, "description": "Filter by year"},
                "--period-month": {"type": "int", "required": False, "description": "Filter by month (1-12)"}
            },
            "example": "fizko tax honorarios --company UUID --period-year 2026"
        },
        "tax ddjj": {
            "description": "List declaraciones juradas (annual sworn statements). Shows DJ number, status, year.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--year": {"type": "int", "required": False, "description": "Tax year"}
            },
            "example": "fizko tax ddjj --company-id UUID --year 2025"
        },
        "tax checker-tributario": {
            "description": "Compare SII purchase/sales books vs Fizko accounting records. Shows discrepancies between declared and booked documents.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": True, "description": "Period YYYY-MM"}
            },
            "example": "fizko tax checker-tributario --company-id UUID --period 2026-01"
        },
        "tax checker-impuestos": {
            "description": "Compare taxes declared in F29 vs taxes booked in Fizko accounting. Shows discrepancies per tax line.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": True, "description": "Period YYYY-MM"}
            },
            "example": "fizko tax checker-impuestos --company-id UUID --period 2026-01"
        },
        "accounting accounts": {
            "description": "List chart of accounts (plan de cuentas). Returns account code, name, type, balance. Use --tree for hierarchical structure.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--tree": {"type": "bool", "required": False, "description": "Return as tree structure instead of flat list"}
            },
            "example": "fizko accounting accounts --company UUID --tree"
        },
        "accounting journal-entries": {
            "description": "List journal entries (asientos contables). Returns entry date, description, lines with debit/credit amounts.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": False, "description": "Period YYYY-MM"},
                "--limit": {"type": "int", "required": False, "description": "Results limit"},
                "--offset": {"type": "int", "required": False, "description": "Pagination offset"}
            },
            "example": "fizko accounting journal-entries --company UUID --period 2026-01"
        },
        "accounting journal-entry": {
            "description": "Get full detail of a journal entry including all debit/credit lines.",
            "args": {
                "entry_id": {"type": "UUID", "required": True, "description": "Journal entry UUID"}
            },
            "example": "fizko accounting journal-entry UUID"
        },
        "accounting balance-report": {
            "description": "Balance de 8 columnas (Eight-Column Balance Sheet). Shows opening balances, movements, sums, and closing balances per account.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period-from": {"type": "str", "required": True, "description": "Start period YYYY-MM"},
                "--period-to": {"type": "str", "required": True, "description": "End period YYYY-MM"},
                "--cost-center-id": {"type": "UUID", "required": False, "description": "Filter by cost center"}
            },
            "example": "fizko accounting balance-report --company-id UUID --period-from 2026-01 --period-to 2026-12"
        },
        "accounting income-statement": {
            "description": "Estado de Resultados (Income Statement / EERR). Shows revenue, costs, expenses, and net income by category.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period-from": {"type": "str", "required": True, "description": "Start period YYYY-MM"},
                "--period-to": {"type": "str", "required": True, "description": "End period YYYY-MM"},
                "--cost-center-id": {"type": "UUID", "required": False, "description": "Filter by cost center"}
            },
            "example": "fizko accounting income-statement --company-id UUID --period-from 2026-01 --period-to 2026-12"
        },
        "accounting general-journal": {
            "description": "Libro Diario (General Journal). Lists all posted journal entries for a period with line detail.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": True, "description": "Period YYYY-MM"},
                "--page": {"type": "int", "required": False, "description": "Page number"},
                "--page-size": {"type": "int", "required": False, "description": "Results per page"}
            },
            "example": "fizko accounting general-journal --company-id UUID --period 2026-01"
        },
        "accounting general-ledger": {
            "description": "Libro Mayor (General Ledger). Shows all movements per account for a period range.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period-from": {"type": "str", "required": True, "description": "Start period YYYY-MM"},
                "--period-to": {"type": "str", "required": True, "description": "End period YYYY-MM"},
                "--account-id": {"type": "UUID", "required": False, "description": "Filter by specific account"}
            },
            "example": "fizko accounting general-ledger --company-id UUID --period-from 2026-01 --period-to 2026-12"
        },
        "accounting classified-balance": {
            "description": "Balance Clasificado (Classified Balance Sheet). Groups accounts by clasificacion_balance categories.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": False, "description": "Single period YYYY-MM (or use period-from/period-to)"},
                "--period-from": {"type": "str", "required": False, "description": "Start period YYYY-MM"},
                "--period-to": {"type": "str", "required": False, "description": "End period YYYY-MM"},
                "--cost-center-id": {"type": "UUID", "required": False, "description": "Filter by cost center"}
            },
            "example": "fizko accounting classified-balance --company-id UUID --period 2026-12"
        },
        "accounting rli-balance": {
            "description": "Balance RLI (Renta Liquida Imponible). Shows taxable income calculation for Operacion Renta.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period-from": {"type": "str", "required": True, "description": "Start period YYYY-MM"},
                "--period-to": {"type": "str", "required": True, "description": "End period YYYY-MM"}
            },
            "example": "fizko accounting rli-balance --company-id UUID --period-from 2026-01 --period-to 2026-12"
        },
        "accounting progress": {
            "description": "Accounting progress metrics. Shows how many documents are booked vs pending for a period.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": False, "description": "Period YYYY-MM"}
            },
            "example": "fizko accounting progress --company-id UUID --period 2026-01"
        },
        "accounting obligations": {
            "description": "List accounting obligations (cuentas por pagar/cobrar). Filterable by type, status, period.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--obligation-type": {"type": "str", "required": False, "description": "payable or receivable"},
                "--status": {"type": "str", "required": False, "description": "pending, partial, paid, overdue"},
                "--period": {"type": "str", "required": False, "description": "Period YYYY-MM"},
                "--limit": {"type": "int", "required": False, "description": "Results limit (default 30)"},
                "--offset": {"type": "int", "required": False, "description": "Pagination offset"}
            },
            "example": "fizko accounting obligations --company UUID --status pending --period 2026-01"
        },
        "accounting obligation": {
            "description": "Get full detail of an obligation including journal entry, payments, reconciliations.",
            "args": {
                "obligation_id": {"type": "UUID", "required": True, "description": "Obligation UUID"}
            },
            "example": "fizko accounting obligation UUID"
        },
        "accounting contabilizar": {
            "description": "Create journal entry for an obligation. Without extra params, auto-generates lines from account rules. Provide --lines for explicit control or --account-code for legacy mode.",
            "args": {
                "obligation_id": {"type": "UUID", "required": True, "description": "Obligation UUID"}
            },
            "options": {
                "--lines": {"type": "JSON", "required": False, "description": "Journal lines as JSON array: [{\"account_code\":\"5101\",\"debit\":1000,\"credit\":0}]"},
                "--account-code": {"type": "str", "required": False, "description": "Counterpart account code (legacy mode)"},
                "--description": {"type": "str", "required": False, "description": "Journal entry description"}
            },
            "example": "fizko accounting contabilizar UUID"
        },
        "accounting descontabilizar": {
            "description": "Delete the journal entry linked to an obligation.",
            "args": {
                "obligation_id": {"type": "UUID", "required": True, "description": "Obligation UUID"}
            },
            "example": "fizko accounting descontabilizar UUID"
        },
        "accounting abonar": {
            "description": "Record a payment on an obligation. By default also creates journal entry (--contabilizar). Use --no-contabilizar to skip.",
            "args": {
                "obligation_id": {"type": "UUID", "required": True, "description": "Obligation UUID"}
            },
            "options": {
                "--amount": {"type": "float", "required": True, "description": "Payment amount"},
                "--payment-type": {"type": "str", "required": True, "description": "cash, check, third_party, international, factoring, bad_debt"},
                "--notes": {"type": "str", "required": False, "description": "Payment notes"},
                "--contabilizar/--no-contabilizar": {"type": "bool", "required": False, "description": "Auto-create journal entry (default: yes)"}
            },
            "example": "fizko accounting abonar UUID --amount 50000 --payment-type cash"
        },
        "banking movements": {
            "description": "List bank movements. Filterable by status, classification, period.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--status": {"type": "str", "required": False, "description": "pending, reconciled, matched, split"},
                "--classification": {"type": "str", "required": False, "description": "Filter by classification text"},
                "--period": {"type": "str", "required": False, "description": "Period YYYY-MM"},
                "--limit": {"type": "int", "required": False, "description": "Results limit (default 30)"},
                "--offset": {"type": "int", "required": False, "description": "Pagination offset"}
            },
            "example": "fizko banking movements --company UUID --status pending"
        },
        "banking movement": {
            "description": "Get full detail of a bank movement including journal entry and reconciliations.",
            "args": {
                "movement_id": {"type": "UUID", "required": True, "description": "Bank movement UUID"}
            },
            "example": "fizko banking movement UUID"
        },
        "banking classify": {
            "description": "Classify a bank movement (e.g., 'Gasto Operacional', 'Ingreso Operacional').",
            "args": {
                "movement_id": {"type": "UUID", "required": True, "description": "Bank movement UUID"}
            },
            "options": {
                "--classification": {"type": "str", "required": True, "description": "Classification label"},
                "--document-type": {"type": "str", "required": False, "description": "Document type (Factura, Boleta, etc.)"},
                "--comment": {"type": "str", "required": False, "description": "Explanation comment"}
            },
            "example": "fizko banking classify UUID --classification 'Gasto Operacional'"
        },
        "banking contabilizar": {
            "description": "Create journal entry for a bank movement. Requires counterpart account code.",
            "args": {
                "movement_id": {"type": "UUID", "required": True, "description": "Bank movement UUID"}
            },
            "options": {
                "--account-code": {"type": "str", "required": True, "description": "Counterpart account code (e.g., '5101')"},
                "--description": {"type": "str", "required": False, "description": "Journal entry description"}
            },
            "example": "fizko banking contabilizar UUID --account-code 5101"
        },
        "banking descontabilizar": {
            "description": "Delete the journal entry linked to a bank movement.",
            "args": {
                "movement_id": {"type": "UUID", "required": True, "description": "Bank movement UUID"}
            },
            "example": "fizko banking descontabilizar UUID"
        },
        "banking contabilizar-reconciliaciones": {
            "description": "Create one journal entry per reconciliation for a movement. Use when movement has multiple reconciliations with different accounts.",
            "args": {
                "movement_id": {"type": "UUID", "required": True, "description": "Bank movement UUID"}
            },
            "options": {
                "--entries": {"type": "JSON", "required": True, "description": 'Array: [{"reconciliation_id":"UUID","lines":[{"account_code":"5101","debit":1000,"credit":0}],"description":"optional"}]'}
            },
            "example": "fizko banking contabilizar-reconciliaciones UUID --entries '[{\"reconciliation_id\":\"UUID\",\"lines\":[{\"account_code\":\"5101\",\"debit\":1000,\"credit\":0}]}]'"
        },
        "banking reconcile": {
            "description": "Match a bank movement with a single obligation.",
            "options": {
                "--movement-id": {"type": "UUID", "required": True, "description": "Bank movement UUID"},
                "--obligation-id": {"type": "UUID", "required": True, "description": "Obligation UUID"},
                "--amount": {"type": "float", "required": False, "description": "Reconciliation amount (auto-detected if omitted)"},
                "--notes": {"type": "str", "required": False, "description": "Notes"}
            },
            "example": "fizko banking reconcile --movement-id UUID --obligation-id UUID"
        },
        "banking reconcile-multi": {
            "description": "Match a bank movement with multiple obligations. Automatically splits the movement amount across obligations.",
            "options": {
                "--movement-id": {"type": "UUID", "required": True, "description": "Bank movement UUID"},
                "--obligation-ids": {"type": "str", "required": True, "description": "Comma-separated obligation UUIDs"},
                "--notes": {"type": "str", "required": False, "description": "Notes"}
            },
            "example": "fizko banking reconcile-multi --movement-id UUID --obligation-ids UUID1,UUID2"
        },
        "banking unmatch": {
            "description": "Undo a reconciliation (unmatch). Returns the movement to pending status.",
            "args": {
                "reconciliation_id": {"type": "UUID", "required": True, "description": "Reconciliation UUID to undo"}
            },
            "example": "fizko banking unmatch UUID"
        },
        "banking list-reconciliations": {
            "description": "List completed reconciliations for a company/period.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": False, "description": "Period YYYY-MM"},
                "--limit": {"type": "int", "required": False, "description": "Results limit (default 30)"},
                "--offset": {"type": "int", "required": False, "description": "Pagination offset"}
            },
            "example": "fizko banking list-reconciliations --company UUID --period 2026-01"
        },
        "banking suggestions": {
            "description": "Get AI-scored reconciliation suggestions for a specific bank movement.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--movement-id": {"type": "UUID", "required": True, "description": "Bank movement UUID"}
            },
            "example": "fizko banking suggestions --company UUID --movement-id UUID"
        },
        "banking status": {
            "description": "Get reconciliation progress metrics for a company/period.",
            "options": {
                "--company": {"type": "UUID", "required": True, "description": "Company UUID"},
                "--period": {"type": "str", "required": False, "description": "Period YYYY-MM"}
            },
            "example": "fizko banking status --company UUID --period 2026-01"
        },
        "banking obligation-from-movement": {
            "description": "Create an obligation from a bank movement and auto-reconcile.",
            "args": {
                "movement_id": {"type": "UUID", "required": True, "description": "Bank movement UUID"}
            },
            "options": {
                "--classification": {"type": "str", "required": False, "description": "Classification for unclassified movements"},
                "--obligation-type": {"type": "str", "required": False, "description": "payable or receivable (auto-detected)"},
                "--notes": {"type": "str", "required": False, "description": "Notes"}
            },
            "example": "fizko banking obligation-from-movement UUID --classification 'Gasto Operacional'"
        }
    }
}

"""A Transaction in one line of text, for the import windows, the corrections and undoing a delete."""

from dataclasses import dataclass

from financial_app.domain.formatting import format_date, format_pln, format_quantity
from financial_app.domain.reconciliation import Pair
from financial_app.domain.transactions import TransactionDraft


@dataclass(frozen=True)
class Describer:
    accounts: dict[int, str]
    instruments: dict[int, str]

    def __call__(self, draft: TransactionDraft) -> str:
        parts = [format_date(draft.date), self.accounts.get(draft.account_id, "?"), draft.transaction_type.label]
        if draft.target_account_id is not None:
            parts[1] += f" → {self.accounts.get(draft.target_account_id, '?')}"
        if draft.instrument_id is not None:
            parts.append(self.instruments.get(draft.instrument_id, "?"))
        if draft.quantity is not None:
            parts.append(format_quantity(draft.quantity))
        parts.append(format_pln(draft.actual_amount))
        if draft.comment:
            parts.append(draft.comment)
        return " · ".join(parts)

    def pair(self, pair: Pair) -> list[str]:
        return [f"Wpisana: {self(pair.mine)}", f"XTB: {self(pair.broker)}"]

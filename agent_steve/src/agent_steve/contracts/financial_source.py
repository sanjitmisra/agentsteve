from typing import Protocol


class FinancialSource(Protocol):
    """Abstracts the backend used to retrieve financial data."""

    def get_financial_data(self, ticker: str) -> str:
        """Return financial data for the given ticker symbol."""
        ...
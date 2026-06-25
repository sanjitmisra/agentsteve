class YahooFinanceDataSource:
    """Yahoo Finance implementation of FinancialDataSource."""

    def get_financial_data(self, ticker: str) -> str:
        return f"Financial data for {ticker} from Yahoo Finance"


class FmpDataSource:
    """FmpDataSource implementation of FinancialDataSource."""

    def get_financial_data(self, ticker: str) -> str:
        return f"Financial data for {ticker} from FmpDataSource"
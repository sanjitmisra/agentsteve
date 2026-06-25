from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field, PrivateAttr

from agent_steve.contracts import FinancialSource


class FinancialToolInput(BaseModel):
    ticker: str = Field(
        ...,
        description="Stock ticker symbol to retrieve financial data for",
    )


class FinancialTool(BaseTool):
    name: str = "FinancialTool"
    description: str = "A tool to retrieve financial data from an API source"
    args_schema: Type[BaseModel] = FinancialToolInput

    _data_source: FinancialSource = PrivateAttr()

    def __init__(self, data_source: FinancialSource, **kwargs):
        super().__init__(**kwargs)
        self._data_source = data_source

    def _run(self, ticker: str) -> str:
        return self._data_source.get_financial_data(ticker)

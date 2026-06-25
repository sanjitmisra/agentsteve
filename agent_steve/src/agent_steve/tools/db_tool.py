from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

class DBToolInput(BaseModel):
    query: str = Field(..., description="The query to execute on the database")

class DBTool(BaseTool):
    name: str = "DBTool"
    description: str = "A tool to execute queries on the database"
    args_schema: Type[BaseModel] = DBToolInput

    def _run(self, query: str) -> str:
        return "The result of the query"
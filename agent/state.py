import operator

from typing import TypedDict, Annotated
from langgraph.graph import MessagesState


class Source(TypedDict):
    title: str
    url: str
    source: str
    content: str


class ResearchNote(TypedDict):
    claim: str
    quote: str
    source_url: str


class ResearchState(MessagesState):

    question: str

    sub_questions: list[str]

    sources: Annotated[list[Source], operator.add]

    notes: Annotated[list[ResearchNote], operator.add]

    gaps: list[str]

    iteration: int

    final_report: str
    
    passages: dict[str, list[str]]
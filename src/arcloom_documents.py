"""A second profile backed by a small, searchable document fixture."""

import re
from typing import Mapping, Optional

from arcloom.contracts import (
    Argument, Context, Decision, Feedback, FinishCheck, Observation, Reply, State,
    Tool, ToolCall, ToolInvocation, ToolSpec,
)
from arcloom_single_tool import SingleToolLoop
from arcloom.profiles import Profile

DOCUMENT_INSTRUCTIONS = "Search the document fixture, then answer with a supporting evidence ID in brackets."
DOCUMENTS = {
    "returns#1": "Unopened items may be returned within 30 days.",
    "shipping#1": "Standard shipping takes five business days after dispatch.",
}
SEARCH = ToolSpec("search_documents", "Search local policy text.", (Argument("query", str, "Search query."),))


def keywords(text: str) -> set[str]:
    stop_words = {"a", "the", "how", "is", "can", "i", "do", "to", "it", "many", "what"}
    return set(re.findall(r"[a-z]+", text.casefold())) - stop_words


def search_documents(arguments: Mapping[str, object], invocation: ToolInvocation) -> Mapping[str, object]:
    query = keywords(str(arguments["query"]))
    ranked = sorted(
        DOCUMENTS,
        key=lambda evidence_id: len(query & keywords(DOCUMENTS[evidence_id])),
        reverse=True,
    )
    matches = [
        {"id": evidence_id, "text": DOCUMENTS[evidence_id]}
        for evidence_id in ranked
        if query & keywords(DOCUMENTS[evidence_id])
    ]
    return {"matches": matches}


class DocumentModel:
    name = "mock-documents@1"

    def decide(self, context: Context) -> Decision:
        for entry in reversed(context.history):
            if isinstance(entry, Observation) and entry.tool == SEARCH.name:
                if entry.result is None:
                    return Decision(Reply("Document search failed.", "failed"))
                matches = entry.result["matches"]
                if not matches:
                    return Decision(Reply("The local documents do not answer this question."))
                evidence = matches[0]
                return Decision(Reply(f"{evidence['text']} [{evidence['id']}]"))
        return Decision(ToolCall(SEARCH.name, {"query": context.task.request}))


def check_citation(state: State, reply: Reply) -> Optional[Feedback]:
    if reply.status != "completed":
        return None
    for entry in reversed(state.history):
        if isinstance(entry, Observation) and entry.tool == SEARCH.name and entry.result is not None:
            matches = entry.result["matches"]
            if not matches or any(f"[{match['id']}]" in reply.text for match in matches):
                return None
            break
    return Feedback("Use the evidence ID returned by document search.")


REQUIRE_CITATION = FinishCheck("require-evidence-id@1", check_citation)
DOCUMENT_PROFILE = Profile(
    "documents@1", DocumentModel(), (Tool(SEARCH, "local-documents@1", search_documents),),
    loop=SingleToolLoop(),
)

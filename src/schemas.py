"""The bodies of the HTTP API: what a client may send and what it gets back."""

from pydantic import BaseModel, ConfigDict, Field, StrictBool


class AskRequest(BaseModel):
    # extra="forbid": a client that sends "user" or "groups" gets an error instead of silently no effect
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    question: str = Field(min_length=1, max_length=2000)
    # the same id in the next request makes it a follow-up; without it every question stands alone
    conversation_id: str | None = Field(default=None, pattern=r"^[A-Za-z0-9-]{8,64}$")


class Usage(BaseModel):
    tokens_in: int
    tokens_out: int
    usd: float
    seconds: float
    model_calls: int = 0


class PendingAction(BaseModel):
    """An action with a side effect that the agent proposes; it runs only after POST /actions/{id}/confirm."""
    id: str
    tool: str
    summary: str
    args: dict = Field(default_factory=dict)     # what exactly would be done, for an interface to show


class Me(BaseModel):
    user: str               # the user of the key, as in API_KEYS
    groups: list[str]       # what the user may read
    operator: bool          # may read /metrics


class Note(BaseModel):
    """A saved note of the user of the key."""
    id: str
    created: str
    title: str
    text: str
    sources: list[str]


class AskResponse(BaseModel):
    trace_id: str
    answer: str
    sources: list[str]
    partial: bool           # True: a limit or a failure stopped the agent before it finished
    stop: str               # why the turn ended: "answer", "max_steps", "llm_error: ..." and so on
    usage: Usage
    pending_action: PendingAction | None = None
    cached: bool = False    # True: an earlier answer to the same question, nothing was spent
    fallback: bool = False  # True: the main model was unavailable and the spare one answered
    searched_again: bool = False    # True: "not in the documents" after one search, so the agent searched once more


class JobAccepted(BaseModel):
    job_id: str
    status: str


class JobStatus(BaseModel):
    job_id: str
    status: str             # "queued", "running", "done", "failed" or "interrupted"
    result: AskResponse | None = None
    error: str | None = None


class ConfirmRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    approve: StrictBool     # only true or false: a string like "yes" must not confirm anything


class ConfirmResponse(BaseModel):
    status: str             # "saved", "already_saved" or "cancelled"
    message: str

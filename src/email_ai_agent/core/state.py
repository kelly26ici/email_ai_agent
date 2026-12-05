from dataclasses import dataclass, field
from typing import Any


@dataclass
class EmailState:
    emails: list[dict[str, Any]] = field(default_factory=list)
    history: list[dict[str, Any]] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    current_email: dict[str, Any] = field(default_factory=dict)

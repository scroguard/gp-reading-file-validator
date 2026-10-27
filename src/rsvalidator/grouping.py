"""How a validated file is divided into report sections."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Grouping:
    line_count: int = 0
    routes: list[tuple[str, int]] = field(default_factory=list)  # (title, first line)
    accounts: list[tuple[str, int]] = field(default_factory=list)  # (title, first line)
    # line number -> ("account" | "route" | "file", index); issues on other lines go to the file section
    owner: dict[int, tuple[str, int]] = field(default_factory=dict)


def meter_label(numbers, limit: int = 5) -> str:
    """'meter # X', 'meters # X, Y' or 'no meter number', for account headings. Many
    customers track accounts by meter number, so headings show both."""
    unique = list(dict.fromkeys(n for n in numbers if n))
    if not unique:
        return "no meter number"
    shown = ", ".join(unique[:limit]) + (f" and {len(unique) - limit} more" if len(unique) > limit else "")
    return f"meter{'s' if len(unique) > 1 else ''} # {shown}"

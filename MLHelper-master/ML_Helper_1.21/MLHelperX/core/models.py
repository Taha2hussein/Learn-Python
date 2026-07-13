from dataclasses import dataclass, field


@dataclass
class Example:
    title: str
    code: str


@dataclass
class Method:
    name: str
    examples: list[Example] = field(default_factory=list)

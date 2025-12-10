from __future__ import annotations


class WorkflowError(Exception):
    """Base exception for Workflow DSL errors."""


class WorkflowParseError(WorkflowError):
    """Raised when parsing a workflow file fails."""

    def __init__(self, message: str, line: int | None = None, column: int | None = None):
        location = f" (line {line}, column {column})" if line is not None and column is not None else ""
        super().__init__(f"{message}{location}")
        self.line = line
        self.column = column


class WorkflowValidationError(WorkflowError):
    """Raised for semantic issues such as missing steps or cycles."""


class WorkflowExecutionError(WorkflowError):
    """Raised when executing a step fails."""

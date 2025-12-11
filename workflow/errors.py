from __future__ import annotations


class WorkflowError(Exception):
    """Exceção base para erros da Workflow DSL."""


class WorkflowParseError(WorkflowError):
    """Erro ao fazer parse de um arquivo de workflow."""

    def __init__(self, message: str, line: int | None = None, column: int | None = None):
        location = f" (linha {line}, coluna {column})" if line is not None and column is not None else ""
        super().__init__(f"{message}{location}")
        self.line = line
        self.column = column


class WorkflowValidationError(WorkflowError):
    """Problemas semânticos, como steps ausentes ou ciclos."""


class WorkflowExecutionError(WorkflowError):
    """Erro ao executar um step."""

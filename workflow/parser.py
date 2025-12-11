from __future__ import annotations

import ast
from pathlib import Path
from typing import Iterable, List

from antlr4 import CommonTokenStream, FileStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from workflow.errors import WorkflowParseError, WorkflowValidationError
from workflow.model import ConditionalRun, Step, Workflow

try:
    from workflow.generated.WorkflowLexer import WorkflowLexer
    from workflow.generated.WorkflowParser import WorkflowParser
    from workflow.generated.WorkflowVisitor import WorkflowVisitor
except ImportError as exc:  # pragma: no cover - helpful message for missing generation step
    raise ImportError(
        "Arquivos gerados pelo ANTLR não encontrados. Rode scripts/generate_parser.sh antes."
    ) from exc


class _ThrowingErrorListener(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise WorkflowParseError(msg, line=line, column=column)


def _decode_string(token_text: str) -> str:
    """Converte um token STRING do ANTLR (com aspas) em uma string Python."""
    try:
        return ast.literal_eval(token_text)
    except Exception as exc:  # pragma: no cover - defensive
        raise WorkflowParseError(f"Literal de string inválido: {token_text}") from exc


class _ModelBuilder(WorkflowVisitor):
    def __init__(self):
        super().__init__()
        self.variables: dict[str, str] = {}

    def visitWorkflowFile(self, ctx) -> List[Workflow]:  # type: ignore[override]
        for var_ctx in ctx.globalVarDecl():
            name, value = self.visit(var_ctx)
            if name in self.variables:
                raise WorkflowValidationError(f"Variável '{name}' definida mais de uma vez")
            self.variables[name] = value

        return [self.visit(workflow_ctx) for workflow_ctx in ctx.workflowDecl()]

    def visitGlobalVarDecl(self, ctx):  # type: ignore[override]
        name = ctx.IDENT().getText()
        value = _decode_string(ctx.stringLiteral().getText())
        return name, value

    def visitWorkflowDecl(self, ctx) -> Workflow:  # type: ignore[override]
        name = ctx.IDENT().getText()
        steps: dict[str, Step] = {}

        for step_ctx in ctx.stepDecl():
            step = self.visit(step_ctx)
            if step.name in steps:
                raise WorkflowValidationError(f"Step '{step.name}' definido mais de uma vez no workflow '{name}'")
            steps[step.name] = step

        return Workflow(name=name, steps=steps, variables=dict(self.variables))

    def visitStepDecl(self, ctx) -> Step:  # type: ignore[override]
        name = ctx.IDENT().getText()
        run_cmds: list[str] = []
        dependencies: list[str] = []
        conditional_runs: list[ConditionalRun] = []

        for stmt_ctx in ctx.stepStmt():
            if stmt_ctx.runStmt():
                run_cmds.append(self.visit(stmt_ctx.runStmt()))
            elif stmt_ctx.dependsStmt():
                dependencies.extend(self.visit(stmt_ctx.dependsStmt()))
            elif stmt_ctx.conditionalStmt():
                conditional_runs.append(self.visit(stmt_ctx.conditionalStmt()))

        if not run_cmds and not conditional_runs:
            raise WorkflowValidationError(
                f"Step '{name}' precisa ter pelo menos um comando run (direto ou condicional)"
            )

        return Step(name=name, run=run_cmds, depends_on=dependencies, conditional_runs=conditional_runs)

    def visitRunStmt(self, ctx) -> str:  # type: ignore[override]
        token_text = ctx.stringLiteral().getText()
        return _decode_string(token_text)

    def visitDependsStmt(self, ctx) -> List[str]:  # type: ignore[override]
        return [ident.getText() for ident in ctx.identList().IDENT()]

    def visitConditionalStmt(self, ctx) -> ConditionalRun:  # type: ignore[override]
        condition = ctx.IDENT().getText()
        run_cmds = [self.visit(run_ctx) for run_ctx in ctx.runStmt()]
        return ConditionalRun(condition=condition, run=run_cmds)


def _parse_stream(stream) -> List[Workflow]:
    lexer = WorkflowLexer(stream)
    lexer.removeErrorListeners()
    lexer.addErrorListener(_ThrowingErrorListener())

    token_stream = CommonTokenStream(lexer)
    parser = WorkflowParser(token_stream)
    parser.removeErrorListeners()
    parser.addErrorListener(_ThrowingErrorListener())

    tree = parser.workflowFile()
    builder = _ModelBuilder()
    return builder.visit(tree)


def parse_workflow_text(text: str, source_name: str = "<input>") -> List[Workflow]:
    """Faz parse de workflows a partir de uma string."""
    stream = InputStream(data=text)
    stream.name = source_name
    return _parse_stream(stream)


def parse_workflow_file(path: str | Path) -> List[Workflow]:
    """Faz parse de workflows a partir de um arquivo."""
    path = Path(path)
    stream = FileStream(str(path), encoding="utf-8")
    return _parse_stream(stream)


__all__ = [
    "parse_workflow_file",
    "parse_workflow_text",
]

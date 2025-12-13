from __future__ import annotations

import os
import re
import subprocess
from typing import Iterable, List, Set

from workflow.errors import WorkflowExecutionError, WorkflowValidationError
from workflow.model import ConditionalRun, Step, Workflow


_VAR_PATTERN = re.compile(r"\$([a-zA-Z_][\w-]*)")
_TRUTHY_VALUES = {"1", "true", "yes", "on"}
_FALSY_VALUES = {"", "0", "false", "no", "off"}


def _substitute_vars(command: str, variables: dict[str, str], workflow_name: str, step_name: str) -> str:
    def replace(match: re.Match[str]) -> str:
        name = match.group(1)
        if name not in variables:
            raise WorkflowValidationError(
                f"Variável '{name}' referenciada no step '{step_name}' do workflow '{workflow_name}' não está definida"
            )
        return variables[name]

    return _VAR_PATTERN.sub(replace, command)


def _coerce_bool(raw: str, condition: str, origin: str) -> bool:
    normalized = raw.strip().lower()
    if normalized in _TRUTHY_VALUES:
        return True
    if normalized in _FALSY_VALUES:
        return False
    raise WorkflowValidationError(
        f"Condição '{condition}' deve ser booleana ({', '.join(sorted(_TRUTHY_VALUES))} = true; "
        f"{', '.join(sorted(_FALSY_VALUES))} = false). Valor recebido de {origin}: '{raw}'"
    )


def _evaluate_condition(condition: str, variables: dict[str, str]) -> bool:
    if condition in variables:
        return _coerce_bool(variables[condition], condition, "variável global")
    if condition in os.environ:
        return _coerce_bool(os.environ[condition], condition, "variável de ambiente")
    raise WorkflowValidationError(f"Condição '{condition}' não está definida como variável ou variável de ambiente")


def _topological_steps(workflow: Workflow, target_step: str | None = None) -> List[Step]:
    visiting: Set[str] = set()
    visited: Set[str] = set()
    ordered: list[Step] = []

    def visit(name: str) -> None:
        if name in visited:
            return
        if name in visiting:
            raise WorkflowValidationError(f"Ciclo detectado envolvendo o step '{name}' no workflow '{workflow.name}'")
        if name not in workflow.steps:
            raise WorkflowValidationError(f"Step '{name}' referenciado mas não definido no workflow '{workflow.name}'")

        visiting.add(name)
        step = workflow.steps[name]
        for dependency in step.depends_on:
            visit(dependency)
        visiting.remove(name)
        visited.add(name)
        ordered.append(step)

    if target_step:
        visit(target_step)
    else:
        for name in workflow.steps:
            visit(name)

    return ordered


def execute_workflow(
    workflow: Workflow,
    target_step: str | None = None,
    *,
    env: dict | None = None,
    cwd: str | None = None,
    dry_run: bool = False,
) -> List[str]:
    """
    Executa um workflow inteiro ou um step específico (com suas dependências).

    Retorna a lista de steps executados, em ordem de execução.
    """
    ordered_steps = _topological_steps(workflow, target_step=target_step)
    executed: list[str] = []

    merged_env = os.environ.copy()
    if env:
        merged_env.update(env)

    for step in ordered_steps:
        for command in step.run:
            command_with_vars = _substitute_vars(command, workflow.variables, workflow.name, step.name)
            if dry_run:
                print(f"[simulacao] {step.name}: {command_with_vars}")
                continue

            result = subprocess.run(command_with_vars, shell=True, cwd=cwd, env=merged_env)
            if result.returncode != 0:
                raise WorkflowExecutionError(
                    f"Step '{step.name}' falhou com código de saída {result.returncode}"
                )

        for conditional in step.conditional_runs:
            if _evaluate_condition(conditional.condition, workflow.variables):
                for command in conditional.run:
                    command_with_vars = _substitute_vars(
                        command, workflow.variables, workflow.name, step.name
                    )
                    if dry_run:
                        print(f"[simulacao] {step.name} [only_if {conditional.condition}]: {command_with_vars}")
                        continue
                    result = subprocess.run(command_with_vars, shell=True, cwd=cwd, env=merged_env)
                    if result.returncode != 0:
                        raise WorkflowExecutionError(
                            f"Step '{step.name}' (only_if {conditional.condition}) falhou com código de saída {result.returncode}"
                        )
            else:
                if dry_run:
                    print(f"[simulacao] {step.name} [only_if {conditional.condition}]: ignorado (condição falsa)")

        executed.append(step.name)
    return executed


__all__ = ["execute_workflow"]

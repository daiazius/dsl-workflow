from __future__ import annotations

import os
import re
import subprocess
from typing import Iterable, List, Set

from workflow.errors import WorkflowExecutionError, WorkflowValidationError
from workflow.model import ConditionalRun, Step, Workflow


_VAR_PATTERN = re.compile(r"\$([a-zA-Z_][\w-]*)")


def _substitute_vars(command: str, variables: dict[str, str], workflow_name: str, step_name: str) -> str:
    def replace(match: re.Match[str]) -> str:
        name = match.group(1)
        if name not in variables:
            raise WorkflowValidationError(
                f"Variable '{name}' referenced in step '{step_name}' of workflow '{workflow_name}' is not defined"
            )
        return variables[name]

    return _VAR_PATTERN.sub(replace, command)


def _is_truthy(value: str) -> bool:
    return value.strip().lower() not in {"", "0", "false", "no", "off"}


def _evaluate_condition(condition: str, variables: dict[str, str]) -> bool:
    if condition in variables:
        return _is_truthy(variables[condition])
    if condition in os.environ:
        return _is_truthy(os.environ[condition])
    raise WorkflowValidationError(f"Condition '{condition}' is not defined as variable or environment variable")


def _topological_steps(workflow: Workflow, target_step: str | None = None) -> List[Step]:
    visiting: Set[str] = set()
    visited: Set[str] = set()
    ordered: list[Step] = []

    def visit(name: str) -> None:
        if name in visited:
            return
        if name in visiting:
            raise WorkflowValidationError(f"Cycle detected involving step '{name}' in workflow '{workflow.name}'")
        if name not in workflow.steps:
            raise WorkflowValidationError(f"Step '{name}' referenced but not defined in workflow '{workflow.name}'")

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
    Execute a workflow or a single step (with its dependencies).

    Returns the list of step names that ran, in execution order.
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
                print(f"[dry-run] {step.name}: {command_with_vars}")
                continue

            result = subprocess.run(command_with_vars, shell=True, cwd=cwd, env=merged_env)
            if result.returncode != 0:
                raise WorkflowExecutionError(
                    f"Step '{step.name}' failed with exit code {result.returncode}"
                )

        for conditional in step.conditional_runs:
            if _evaluate_condition(conditional.condition, workflow.variables):
                for command in conditional.run:
                    command_with_vars = _substitute_vars(
                        command, workflow.variables, workflow.name, step.name
                    )
                    if dry_run:
                        print(f"[dry-run] {step.name} [only_if {conditional.condition}]: {command_with_vars}")
                        continue
                    result = subprocess.run(command_with_vars, shell=True, cwd=cwd, env=merged_env)
                    if result.returncode != 0:
                        raise WorkflowExecutionError(
                            f"Step '{step.name}' (only_if {conditional.condition}) failed with exit code {result.returncode}"
                        )
            else:
                if dry_run:
                    print(f"[dry-run] {step.name} [only_if {conditional.condition}]: skipped (condition false)")

        executed.append(step.name)
    return executed


__all__ = ["execute_workflow"]

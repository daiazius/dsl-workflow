from __future__ import annotations

import argparse
import sys

from workflow.errors import WorkflowError
from workflow.executor import execute_workflow
from workflow.parser import parse_workflow_file


def _select_workflow(workflows, name: str | None):
    if name:
        for workflow in workflows:
            if workflow.name == name:
                return workflow
        raise SystemExit(f"Workflow '{name}' não encontrado. Disponíveis: {', '.join(w.name for w in workflows)}")

    if len(workflows) == 1:
        return workflows[0]

    raise SystemExit(
        "Vários workflows encontrados. Use --workflow para escolher um. Disponíveis: "
        + ", ".join(w.name for w in workflows)
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Executa workflows definidos com a Workflow DSL.")
    parser.add_argument("file", help="Caminho do arquivo de workflow")
    parser.add_argument(
        "--workflow",
        help="Nome do workflow a executar (obrigatório se o arquivo tiver mais de um)",
    )
    parser.add_argument(
        "--step",
        help="Roda apenas um step específico (dependências ainda são executadas antes)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostra o plano de execução sem rodar comandos",
    )
    args = parser.parse_args(argv)

    try:
        workflows = parse_workflow_file(args.file)
        workflow = _select_workflow(workflows, args.workflow)
        executed = execute_workflow(workflow, target_step=args.step, dry_run=args.dry_run)
        print("Steps executados:", ", ".join(executed))
    except WorkflowError as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

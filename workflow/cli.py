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
        raise SystemExit(f"Workflow '{name}' not found. Available: {', '.join(w.name for w in workflows)}")

    if len(workflows) == 1:
        return workflows[0]

    raise SystemExit(
        "Multiple workflows found. Use --workflow to pick one. Available: "
        + ", ".join(w.name for w in workflows)
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Execute workflows defined with the Workflow DSL.")
    parser.add_argument("file", help="Path to the workflow file")
    parser.add_argument(
        "--workflow",
        help="Name of the workflow to execute (required when the file has more than one)",
    )
    parser.add_argument(
        "--step",
        help="Run only a specific step (dependencies still run first)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show the execution plan without running commands",
    )
    args = parser.parse_args(argv)

    try:
        workflows = parse_workflow_file(args.file)
        workflow = _select_workflow(workflows, args.workflow)
        executed = execute_workflow(workflow, target_step=args.step, dry_run=args.dry_run)
        print("Executed steps:", ", ".join(executed))
    except WorkflowError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

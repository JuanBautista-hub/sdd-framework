from __future__ import annotations

import argparse
from pathlib import Path

from .generator import ProjectConfig, build_zip_bytes, generate_project


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate SDD framework specifications.")
    parser.add_argument("--name", required=True)
    parser.add_argument("--backend", required=True)
    parser.add_argument("--frontend", required=True)
    parser.add_argument("--deployment", choices=["local", "zip"], required=True)
    parser.add_argument("--output", required=True, help="Output directory or zip path")
    parser.add_argument("--local-path", help="Absolute local install path")
    parser.add_argument("--template", default="blank", help="Template type (blank, demo_login, demo_console, demo_existing, demo_jira)")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_path = Path(args.output)
    local_path = Path(args.local_path) if args.local_path else None
    config = ProjectConfig(
        project_name=args.name,
        backend_stack=args.backend,
        frontend_stack=args.frontend,
        deployment_method=args.deployment,
        output_dir=output_path,
        local_path=local_path,
        template_type=args.template,
    )

    if args.deployment == "zip":
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(build_zip_bytes(config))
    else:
        generate_project(config)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

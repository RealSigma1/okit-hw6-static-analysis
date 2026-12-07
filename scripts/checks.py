import argparse
import subprocess
import sys
from pathlib import Path

CHECKS = [
    ("Black", ["black", "--check", "--diff", "--workers", "1", "src", "tests"]),
    ("Flake8", ["flake8", "src", "--extend-ignore=CCR001"]),
    (
        "Когнитивная сложность",
        ["flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"],
    ),
    ("Pyrefly", ["pyrefly", "check", "--config", "pyrefly.toml"]),
    ("Vulture", ["vulture", "src"]),
    ("Bandit", ["bandit", "-r", "src"]),
    ("Pytest", ["pytest", "-q"]),
]

TEST_AUDIT = [
    ("Vulture для тестов", ["vulture", "tests"]),
    ("Bandit для тестов", ["bandit", "-r", "tests", "-f", "json"]),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("report", type=Path)
    parser.add_argument("--audit-tests", action="store_true")
    args = parser.parse_args()

    sections = ["# Результаты проверок\n"]
    failed = False
    for title, command in TEST_AUDIT if args.audit_tests else CHECKS:
        result = subprocess.run(
            [sys.executable, "-m", *command],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            errors="replace",
        )
        failed = failed or result.returncode != 0
        output = result.stdout.replace(str(Path.cwd()), ".").rstrip()
        print(f"{title} (код {result.returncode})", flush=True)
        if output:
            print(output, flush=True)
        sections.append(
            f"## {title}\n\nКод возврата {result.returncode}.\n\n"
            f"````text\n$ python -m {' '.join(command)}\n{output}\n````\n"
        )
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(sections), encoding="utf-8")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

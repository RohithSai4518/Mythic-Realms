"""
Mythic Realms - Developer CLI Suite
===================================
Command-line entrypoint for line counting, database integrity verification,
and simulation benchmarking.
"""

import sys

from mythic_realms.tools.balance_tester import BalanceTester
from mythic_realms.tools.content_validator import ContentValidator
from mythic_realms.tools.line_counter import CodeMetricsAnalyzer


def main() -> None:
    args = sys.argv[1:]
    command = args[0].lower() if args else "help"

    if command in ("lines", "count", "metrics"):
        CodeMetricsAnalyzer.print_summary()
    elif command in ("validate", "check", "integrity"):
        is_clean, issues = ContentValidator.validate_all()
        if is_clean:
            print("[OK] Content integrity verified: 0 errors detected.")
        else:
            print(f"[WARN] Issues found ({len(issues)}):")
            for iss in issues:
                print(f"  - {iss}")
    elif command in ("benchmark", "simulate", "balance"):
        BalanceTester.run_full_simulation(5000)
    else:
        print("Mythic Realms Developer Tools")
        print("Usage:")
        print("  python -m mythic_realms.tools.cli lines      - Run codebase line-count report")
        print("  python -m mythic_realms.tools.cli validate   - Run cross-system content checks")
        print("  python -m mythic_realms.tools.cli benchmark  - Run headless simulation benchmark")


if __name__ == "__main__":
    main()

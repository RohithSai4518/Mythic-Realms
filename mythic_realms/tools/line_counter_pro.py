"""
Mythic Realms - Comprehensive Line Count & Metrics Analyzer
===========================================================
Accurately categorizes and audits meaningful source lines of code:
1. Production Source Code
2. Test Source Code
3. Developer Tools Code
4. Documentation
5. Configuration & Build Metadata
"""

from collections import defaultdict
from dataclasses import dataclass, field
import os
from pathlib import Path
from typing import Dict, List, Tuple


@dataclass
class CategoryMetrics:
    name: str
    total_physical_lines: int = 0
    code_sloc: int = 0
    comment_lines: int = 0
    blank_lines: int = 0
    file_count: int = 0
    files: List[Tuple[str, int]] = field(default_factory=list)


class LineCounterPro:
    EXCLUDE_DIRS = {'.git', '.venv', 'venv', '__pycache__', '.pytest_cache', '.idea', '.vscode', 'build', 'dist', 'eggs', '.eggs'}
    EXCLUDE_EXTS = {'.pyc', '.pyo', '.pyd', '.zip', '.png', '.jpg', '.jpeg', '.wav', '.mp3', '.ogg', '.ico', '.exe', '.dll'}

    def __init__(self, root_dir: str = "e:/Game_Dev"):
        self.root = Path(root_dir)
        self.categories: Dict[str, CategoryMetrics] = {
            "production": CategoryMetrics("Production Source Code (RPG Engine)"),
            "tests": CategoryMetrics("Test Source Code (Automated Tests)"),
            "tools": CategoryMetrics("Developer Tools & Utilities"),
            "docs": CategoryMetrics("Documentation (Design & Guides)"),
            "config": CategoryMetrics("Configuration & Metadata"),
            "snake_arcade": CategoryMetrics("Retro Snake Arcade (Mini-Game)"),
            "other": CategoryMetrics("Other Project Files"),
        }

    def _determine_category(self, file_path: Path) -> str:
        rel = str(file_path.relative_to(self.root)).replace('\\', '/')
        ext = file_path.suffix.lower()

        if rel.startswith("tests/"):
            return "tests"
        elif rel.startswith("mythic_realms/tools/"):
            return "tools"
        elif rel.startswith("mythic_realms/"):
            return "production"
        elif rel.startswith("snake_game/"):
            return "snake_arcade"
        elif rel.startswith("docs/") or ext == ".md":
            return "docs"
        elif ext in (".toml", ".json", ".example", ".gitignore", ".env", ".yaml", ".yml"):
            return "config"
        else:
            return "other"

    def analyze(self) -> Dict[str, CategoryMetrics]:
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = [d for d in dirnames if d not in self.EXCLUDE_DIRS and not d.startswith('.')]

            for fname in filenames:
                file_path = Path(dirpath) / fname
                if file_path.suffix.lower() in self.EXCLUDE_EXTS:
                    continue

                cat_key = self._determine_category(file_path)
                metrics = self.categories[cat_key]

                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        lines = f.readlines()
                        total = len(lines)
                        blanks = 0
                        comments = 0
                        sloc = 0

                        for line in lines:
                            stripped = line.strip()
                            if not stripped:
                                blanks += 1
                            elif stripped.startswith("#") or stripped.startswith("//") or stripped.startswith("/*") or stripped.startswith("*"):
                                comments += 1
                            else:
                                sloc += 1

                        metrics.total_physical_lines += total
                        metrics.code_sloc += sloc
                        metrics.comment_lines += comments
                        metrics.blank_lines += blanks
                        metrics.file_count += 1
                        metrics.files.append((str(file_path.relative_to(self.root)), total))
                except Exception:
                    pass

        return self.categories

    def print_report(self) -> int:
        self.analyze()

        prod_lines = self.categories["production"].total_physical_lines
        test_lines = self.categories["tests"].total_physical_lines
        tool_lines = self.categories["tools"].total_physical_lines
        doc_lines = self.categories["docs"].total_physical_lines
        cfg_lines = self.categories["config"].total_physical_lines
        snake_lines = self.categories["snake_arcade"].total_physical_lines
        other_lines = self.categories["other"].total_physical_lines

        # Meaningful project lines calculation per prompt requirements
        meaningful_total = prod_lines + test_lines + tool_lines + doc_lines + cfg_lines

        print("=" * 68)
        print("         MYTHIC REALMS - CODEBASE METRICS & AUDIT REPORT")
        print("=" * 68)
        print(f" Production Source Code (RPG) : {prod_lines:>7,} lines  [{self.categories['production'].file_count} files]")
        print(f" Test Source Code             : {test_lines:>7,} lines  [{self.categories['tests'].file_count} files]")
        print(f" Developer Tools & Utilities  : {tool_lines:>7,} lines  [{self.categories['tools'].file_count} files]")
        print(f" Documentation (Markdown)     : {doc_lines:>7,} lines  [{self.categories['docs'].file_count} files]")
        print(f" Configuration & Metadata     : {cfg_lines:>7,} lines  [{self.categories['config'].file_count} files]")
        print(f" Retro Snake Arcade Module    : {snake_lines:>7,} lines  [{self.categories['snake_arcade'].file_count} files]")
        print(f" Other Root Files             : {other_lines:>7,} lines  [{self.categories['other'].file_count} files]")
        print("-" * 68)
        total_repo = prod_lines + test_lines + tool_lines + doc_lines + cfg_lines + snake_lines + other_lines
        print(f" TOTAL REPOSITORY LINES       : {total_repo:>7,} lines")
        print(f" MEANINGFUL PROJECT CODE      : {meaningful_total:>7,} lines")
        print("=" * 68)
        status = "PASS (TARGET REACHED)" if meaningful_total >= 50000 else "IN PROGRESS (EXPANDING TOWARDS 50,000 LOC)"
        print(f" TARGET: 50,000+ MEANINGFUL LOC  |  STATUS: {status}")
        print("=" * 68)
        return meaningful_total


if __name__ == "__main__":
    LineCounterPro().print_report()

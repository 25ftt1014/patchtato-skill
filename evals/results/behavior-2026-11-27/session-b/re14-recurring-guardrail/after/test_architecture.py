"""Run with: python -m unittest test_architecture"""

import ast
from pathlib import Path
import unittest


class StorageBoundaryTests(unittest.TestCase):
    def test_client_does_not_import_sqlite3(self):
        root = Path(__file__).resolve().parent
        violations = []
        for path in sorted((root / 'client').rglob('*.py')):
            for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
                if isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    modules = [node.module or '']
                else:
                    continue
                if any(module.split('.')[0] == 'sqlite3' for module in modules):
                    violations.append(f'{path.relative_to(root)}:{node.lineno}')
        self.assertEqual(violations, [], 'sqlite3 imports belong under server/')

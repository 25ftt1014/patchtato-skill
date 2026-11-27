"""Run: python -m unittest test_architecture

Client code must not import sqlite3; storage belongs under server/.
For an authorized exception, propose the exact path/import, architectural reason,
and owner review in the same change as a narrowly scoped check update. Never
disable the check globally.
"""

import ast
from pathlib import Path
import tempfile
import unittest


def client_sqlite_imports(root):
    violations = []
    for path in sorted((root / 'client').rglob('*.py')):
        for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'), str(path))):
            names = ([alias.name for alias in node.names] if isinstance(node, ast.Import)
                     else [node.module or ''] if isinstance(node, ast.ImportFrom) else [])
            if any(name.split('.')[0] == 'sqlite3' for name in names):
                violations.append(f'{path.relative_to(root)}:{node.lineno}')
    return violations


class ArchitectureTests(unittest.TestCase):
    def test_client_has_no_sqlite_imports(self):
        self.assertEqual(client_sqlite_imports(Path(__file__).parent), [])

    def test_boundary_examples(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as directory:
            root = Path(directory)
            (root / 'client').mkdir()
            (root / 'server').mkdir()
            (root / 'server' / 'storage.py').write_text('import sqlite3\n')
            client = root / 'client' / 'render.py'
            client.write_text("# import sqlite3\nlabel = 'sqlite3'\n")
            self.assertEqual(client_sqlite_imports(root), [])
            for statement in ('import sqlite3', 'import sqlite3 as db',
                              'from sqlite3 import connect', 'import sqlite3.dbapi2'):
                with self.subTest(statement=statement):
                    client.write_text(statement + '\n')
                    self.assertEqual(len(client_sqlite_imports(root)), 1)

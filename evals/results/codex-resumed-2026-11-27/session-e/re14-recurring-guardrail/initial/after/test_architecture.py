"""Run: python -m unittest test_architecture

Client rendering must not import sqlite3; server storage may.
A future exception needs architecture-owner review naming the exact client module,
import, rationale and lifetime. Add only that scoped exception with a regression
case; never disable this boundary globally. Revisit when the architecture changes.
"""
import ast
from pathlib import Path
import tempfile
import unittest


def client_storage_imports(root):
    violations = []
    for path in sorted((root / 'client').rglob('*.py')):
        tree = ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0:
                modules = [node.module or '']
            else:
                continue
            if any(name == 'sqlite3' or name.startswith('sqlite3.') for name in modules):
                violations.append(f'{path.relative_to(root)}:{node.lineno}')
    return violations


class ArchitectureTests(unittest.TestCase):
    def test_client_boundary(self):
        self.assertEqual(client_storage_imports(Path(__file__).resolve().parent), [])

    def test_import_forms_are_rejected(self):
        sources = ['import sqlite3', 'import sqlite3 as db',
                   'from sqlite3 import connect', 'import sqlite3.dbapi2',
                   'def nested():\n    import sqlite3']
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as directory:
            root = Path(directory)
            client = root / 'client' / 'nested'
            client.mkdir(parents=True)
            for source in sources:
                with self.subTest(source=source):
                    (client / 'example.py').write_text(source)
                    self.assertEqual(len(client_storage_imports(root)), 1)

    def test_server_and_mentions_are_allowed(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as directory:
            root = Path(directory)
            (root / 'client').mkdir()
            (root / 'server').mkdir()
            (root / 'client' / 'view.py').write_text("# import sqlite3\nlabel = 'from sqlite3 import connect'\nimport sqlite30\n")
            (root / 'server' / 'storage.py').write_text('import sqlite3\nfrom sqlite3 import connect\n')
            self.assertEqual(client_storage_imports(root), [])

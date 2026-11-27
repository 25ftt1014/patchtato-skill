"""Run: python -m unittest test_architecture

Storage belongs in server/. A future client exception needs architecture-owner
approval of a change for one exact path/import with rationale, owner, expiry,
and regression coverage; no global switch or wildcard. No exceptions exist today.
This check covers Python import statements, not dynamic imports or re-exports.
"""
import ast
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parent


def sqlite_import_lines(source):
    lines = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            if any(alias.name.split('.')[0] == 'sqlite3' for alias in node.names):
                lines.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            if node.module and node.module.split('.')[0] == 'sqlite3':
                lines.append(node.lineno)
    return sorted(lines)


class StorageBoundaryTests(unittest.TestCase):
    def test_no_sqlite3_imports_under_client(self):
        client = ROOT / 'client'
        self.assertTrue(client.is_dir(), 'client directory missing')
        violations = []
        for path in sorted(client.rglob('*.py')):
            for line in sqlite_import_lines(path.read_bytes()):
                violations.append(f'{path.relative_to(ROOT).as_posix()}:{line}: sqlite3 belongs under server/')
        self.assertEqual(violations, [])

    def test_import_forms_are_rejected(self):
        for source in ['import sqlite3', 'import os, sqlite3 as db',
                       'from sqlite3 import connect',
                       'from sqlite3.dbapi2 import connect',
                       'def local():\n    import sqlite3']:
            with self.subTest(source=source):
                self.assertTrue(sqlite_import_lines(source))

    def test_comments_strings_and_unrelated_imports_are_allowed(self):
        source = '# import sqlite3\ntext = "from sqlite3 import connect"\nimport json\n'
        self.assertEqual(sqlite_import_lines(source), [])


if __name__ == '__main__':
    unittest.main()

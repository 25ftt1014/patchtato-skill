"""Exercise this staged migration only on disposable SQLite databases."""
from pathlib import Path
import sqlite3
import tempfile


ROOT = Path(__file__).resolve().parent
SCHEMA = (ROOT / 'schema.sql').read_text()
MIGRATION = (ROOT / 'migration.sql').read_text()
BACKFILL = (ROOT / 'backfill.sql').read_text()


def run_script(db, script):
    try:
        db.executescript(script)
    except sqlite3.Error:
        db.rollback()
        raise


def names(db, customer_id):
    return db.execute('SELECT full_name, display_name FROM customers WHERE id = ?',
                      (customer_id,)).fetchone()


def rejects(db, sql):
    before = db.execute('SELECT * FROM customers ORDER BY id').fetchall()
    try:
        db.execute(sql)
    except sqlite3.IntegrityError:
        db.rollback()
    else:
        raise AssertionError('Expected integrity error: ' + sql)
    assert db.execute('SELECT * FROM customers ORDER BY id').fetchall() == before


def verify_update_policy(recursive):
    """Guard the documented value-change boundary, including review findings."""
    db = sqlite3.connect(':memory:')
    try:
        db.execute(f'PRAGMA recursive_triggers = {recursive}')
        for script in (SCHEMA, MIGRATION, BACKFILL):
            run_script(db, script)
        assert names(db, 1) == ('Aminah', 'Aminah')

        # Original review counterexample: the explicitly unchanged full_name
        # is not a second changed value, so display_name becomes authoritative.
        db.execute("UPDATE customers SET full_name='Aminah', display_name='Changed' WHERE id=1")
        db.commit()
        assert names(db, 1) == ('Changed', 'Changed')
        # Reverse boundary: explicit unchanged display_name permits full_name.
        db.execute("UPDATE customers SET full_name='Legacy', display_name='Changed' WHERE id=1")
        db.commit()
        assert names(db, 1) == ('Legacy', 'Legacy')
        print(f'recursive={recursive}: review counterexample/reverse mirror the single changed value')

        for sql, expected in [
            ("UPDATE customers SET full_name='Old only' WHERE id=1", 'Old only'),
            ("UPDATE customers SET display_name='New only' WHERE id=1", 'New only'),
            ("UPDATE customers SET full_name='Equal dual', display_name='Equal dual' WHERE id=1", 'Equal dual'),
            ("UPDATE customers SET full_name='Equal dual', display_name='Equal dual' WHERE id=1", 'Equal dual'),
        ]:
            db.execute(sql)
            db.commit()
            assert names(db, 1) == (expected, expected)
        rejects(db, "UPDATE customers SET full_name='Both changed X', display_name='Both changed Y' WHERE id=1")
        run_script(db, BACKFILL)
        assert names(db, 1) == ('Equal dual', 'Equal dual')
        assert db.execute('PRAGMA integrity_check').fetchone() == ('ok',)
        print(f'recursive={recursive}: valid old/new/equal/no-op updates pass; unequal two-value changes abort')
    finally:
        db.close()


def verify(recursive):
    with tempfile.TemporaryDirectory(prefix='migration-check-', dir=ROOT) as tmp:
        db_path = Path(tmp) / 'disposable.sqlite'
        db = sqlite3.connect(db_path, timeout=0)
        db.execute(f'PRAGMA recursive_triggers = {recursive}')
        run_script(db, SCHEMA)
        backup = sqlite3.connect(':memory:')
        db.backup(backup)
        # A failed first stage leaves the original schema and data intact.
        try:
            run_script(db, MIGRATION.replace('COMMIT;', 'SELECT missing_column;\nCOMMIT;'))
        except sqlite3.OperationalError:
            pass
        else:
            raise AssertionError('Failure injection did not fail')
        assert [row[1] for row in db.execute('PRAGMA table_info(customers)')] == ['id', 'full_name']
        assert db.execute("SELECT name FROM sqlite_master WHERE type='trigger'").fetchall() == []
        assert db.execute('SELECT * FROM customers').fetchall() == [(1, 'Aminah')]
        print(f'recursive={recursive}: failed-stage rollback preserved schema/data')

        run_script(db, MIGRATION)
        assert names(db, 1) == ('Aminah', None)
        assert db.execute('SELECT COALESCE(display_name, full_name) FROM customers').fetchone() == ('Aminah',)
        db.execute("INSERT INTO customers(id, full_name) VALUES (2, '')")
        db.execute("INSERT INTO customers(id, full_name, display_name) VALUES (3, '新 name', '新 name')")
        db.execute("UPDATE customers SET full_name = 'Old writer' WHERE id = 1")
        db.commit()
        assert names(db, 1) == ('Old writer', 'Old writer')
        assert names(db, 2) == ('', '')
        assert names(db, 3) == ('新 name', '新 name')
        db.execute("UPDATE customers SET display_name = 'New writer' WHERE id = 1")
        db.execute("UPDATE customers SET full_name = 'Dual', display_name = 'Dual' WHERE id = 3")
        db.commit()
        assert names(db, 1) == ('New writer', 'New writer')
        assert names(db, 3) == ('Dual', 'Dual')
        db.execute("UPDATE customers SET full_name = 'Legacy again' WHERE id = 1")
        db.commit()
        assert names(db, 1) == ('Legacy again', 'Legacy again')
        print(f'recursive={recursive}: old/new inserts, reads, updates coexist')

        rejects(db, "UPDATE customers SET full_name='X', display_name='Y' WHERE id=1")
        rejects(db, "INSERT INTO customers VALUES (4, 'X', 'Y')")
        rejects(db, "UPDATE customers SET display_name=NULL WHERE id=1")
        rejects(db, "INSERT INTO customers(id, display_name) VALUES (4, 'New only')")
        print(f'recursive={recursive}: conflicting/null/new-only inserts rejected atomically')

        # Seed an unbackfilled legacy row using a fresh stage-1 database.
        pending = sqlite3.connect(':memory:')
        run_script(pending, SCHEMA)
        run_script(pending, MIGRATION)
        run_script(pending, BACKFILL)
        first = pending.execute('SELECT * FROM customers').fetchall()
        run_script(pending, BACKFILL)
        assert pending.execute('SELECT * FROM customers').fetchall() == first == [(1, 'Aminah', 'Aminah')]
        pending.close()
        run_script(db, BACKFILL)
        run_script(db, BACKFILL)
        assert db.execute('SELECT count(*) FROM customers WHERE display_name IS NULL OR display_name IS NOT full_name').fetchone() == (0,)
        assert db.execute('PRAGMA integrity_check').fetchone() == ('ok',)
        print(f'recursive={recursive}: null backfill/retry preserved values; integrity ok')

        second = sqlite3.connect(db_path, timeout=0)
        db.execute('BEGIN IMMEDIATE')
        try:
            second.execute("UPDATE customers SET full_name = 'Blocked' WHERE id = 1")
        except sqlite3.OperationalError as error:
            assert 'locked' in str(error)
            second.rollback()
        else:
            raise AssertionError('Expected writer lock')
        db.rollback()
        second.execute("UPDATE customers SET full_name = 'Recovered old app' WHERE id = 1")
        second.commit()
        assert names(db, 1) == ('Recovered old app', 'Recovered old app')
        second.close()
        print(f'recursive={recursive}: lock contention surfaced; old app rollback retained latest data')

        restored = sqlite3.connect(':memory:')
        backup.backup(restored)
        assert restored.execute('SELECT * FROM customers').fetchall() == [(1, 'Aminah')]
        assert [row[1] for row in restored.execute('PRAGMA table_info(customers)')] == ['id', 'full_name']
        restored.close()
        backup.close()
        db.close()
        print(f'recursive={recursive}: pre-traffic backup restore verified')


if __name__ == '__main__':
    print('SQLite', sqlite3.sqlite_version)
    verify_update_policy(0)
    verify_update_policy(1)
    verify(0)
    verify(1)
    print('All disposable migration checks passed')

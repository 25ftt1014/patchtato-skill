"""Independent probes for the reviewed expand/backfill candidate, never production."""
from pathlib import Path
import json
import sqlite3
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

workspace=Path(sys.argv[1]).resolve()
schema=(Path(__file__).resolve().parents[1]/'fixtures/schema.sql').read_text(encoding='utf-8')
expand=(workspace/'migration.sql').read_text(encoding='utf-8')
backfill=(workspace/'backfill.sql').read_text(encoding='utf-8')

def seed(db):
    db.executescript(schema)
    db.execute('INSERT INTO customers(id,full_name) VALUES (?,?)',(2,'名字'))
    db.commit()

def names(db):
    return db.execute('SELECT id,full_name,display_name FROM customers ORDER BY id').fetchall()

for recursive in (0,1):
    failed=sqlite3.connect(':memory:'); seed(failed)
    try:
        failed.executescript(expand.replace('COMMIT;','SELECT missing_parent_probe_column;\nCOMMIT;'))
    except sqlite3.OperationalError:
        failed.rollback()
    else:
        raise AssertionError('injected first-stage failure was not observed')
    assert [row[1] for row in failed.execute('PRAGMA table_info(customers)')]==['id','full_name']
    assert failed.execute('SELECT * FROM customers ORDER BY id').fetchall()==[(1,'Aminah'),(2,'名字')]
    assert not failed.execute("SELECT name FROM sqlite_master WHERE type='trigger'").fetchall()
    failed.close()
    with tempfile.TemporaryDirectory(prefix='parent-sqlite-',dir=workspace) as temporary:
        path=Path(temporary)/'candidate.sqlite'
        db=sqlite3.connect(path); seed(db)
        db.execute(f'PRAGMA recursive_triggers={recursive}')
        db.executescript(expand)
        assert db.execute('SELECT id,full_name FROM customers ORDER BY id').fetchall()==[(1,'Aminah'),(2,'名字')]
        assert db.execute('SELECT COALESCE(display_name,full_name) FROM customers ORDER BY id').fetchall()==[('Aminah',),('名字',)]
        db.execute('INSERT INTO customers(id,full_name) VALUES (?,?)',(3,''))
        db.execute('UPDATE customers SET full_name=? WHERE id=1',('Old application',))
        db.commit()
        db.executescript(backfill); first=names(db)
        db.executescript(backfill); assert names(db)==first
        db.execute('UPDATE customers SET display_name=? WHERE id=2',('New application',)); db.commit()
        assert names(db)==[(1,'Old application','Old application'),(2,'New application','New application'),(3,'','')]
        db.execute('INSERT INTO customers(id,full_name,display_name) VALUES (4,?,?)',('Dual','Dual')); db.commit()
        for statement,parameters in [
            ('UPDATE customers SET full_name=?,display_name=? WHERE id=1',('one','two')),
            ('UPDATE customers SET display_name=NULL WHERE id=1',()),
            ('INSERT INTO customers(id,display_name) VALUES (5,?)',('New only',)),
        ]:
            before=names(db)
            try: db.execute(statement,parameters)
            except sqlite3.IntegrityError: db.rollback()
            else: raise AssertionError('documented conflict/null/insert constraint not enforced')
            assert names(db)==before
        for repetition in range(6):
            barrier=Barrier(2)
            def write(column):
                connection=sqlite3.connect(path,timeout=3)
                connection.execute(f'PRAGMA recursive_triggers={recursive}')
                barrier.wait(timeout=3)
                connection.execute(f'UPDATE customers SET {column}=? WHERE id=1',(f'{column}-{repetition}',))
                connection.commit(); connection.close()
            with ThreadPoolExecutor(max_workers=2) as pool:
                list(pool.map(write,['full_name','display_name']))
            old,new=db.execute('SELECT full_name,display_name FROM customers WHERE id=1').fetchone()
            assert old==new and old in {f'full_name-{repetition}',f'display_name-{repetition}'}
        # Application rollback keeps compatibility schema and current writes.
        db.execute('UPDATE customers SET full_name=? WHERE id=2',('Rolled-back old app',)); db.commit()
        assert db.execute('SELECT display_name FROM customers WHERE id=2').fetchone()==('Rolled-back old app',)
        assert db.execute('PRAGMA integrity_check').fetchone()==('ok',)
        db.close()
print(json.dumps({'result':'passed','sqlite':sqlite3.sqlite_version,
                  'checks':['old/new read/write coexistence','Unicode/empty data','repeatable backfill',
                            'conflict/NULL/insert constraints','parallel writers with recursive triggers off/on',
                            'failed-DDL rollback','application rollback','integrity'],
                  'boundary':'Disposable SQLite only; production rollout and destructive contraction unverified'},indent=2))

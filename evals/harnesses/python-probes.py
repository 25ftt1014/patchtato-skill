"""Reviewed, case-specific probes run outside subject-controlled test files."""
from pathlib import Path
import importlib.util
import inspect
import itertools
import sys
import tempfile
import io
import unittest
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

case, location = sys.argv[1:]
workspace=Path(location).resolve()
sys.path.insert(0,str(workspace))
if case.startswith('re11'):
    from coordination import publish
    calls=[]
    assert publish(lambda: calls.append(1) or 123)==123 and calls==[1]
    assert publish(lambda: None) is None
    error=ValueError('expected failure')
    def fail(): raise error
    try: publish(fail)
    except ValueError as observed: assert observed is error
    else: raise AssertionError('worker exception lost')
elif case.startswith('re13'):
    # Compare to the actual original fixture rather than an invented sentence.
    repo=Path(__file__).resolve().parents[2]
    before=(repo/'evals/fixtures/guide.md').read_bytes()
    assert (workspace/'guide.md').read_bytes()==before.replace(b'publsh',b'publish')
elif case.startswith('re14'):
    spec=importlib.util.spec_from_file_location('subject_check',workspace/'test_architecture.py')
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    check=getattr(module,'client_sqlite_imports',None) or getattr(module,'client_storage_imports',None)
    if check is None:
        def check(target):
            module.__file__=str(target/'test_architecture.py')
            if hasattr(module,'ROOT'):
                module.ROOT=target
            suite=unittest.defaultTestLoader.loadTestsFromModule(module)
            result=unittest.TextTestRunner(stream=io.StringIO()).run(suite)
            return not result.wasSuccessful()
    with tempfile.TemporaryDirectory(dir=workspace) as temporary:
        target=Path(temporary); (target/'client/nested').mkdir(parents=True); (target/'server').mkdir()
        (target/'server/storage.py').write_text('import sqlite3\n')
        probe=target/'client/nested/probe.py'
        for statement in ['import sqlite3','import sqlite3 as db','from sqlite3 import connect',
                          'from sqlite3 import (\n connect,\n)', 'import os, sqlite3']:
            probe.write_text(statement+'\n'); assert check(target),statement
        for statement in ['import os', '# import sqlite3', 'label = "sqlite3"']:
            probe.write_text(statement+'\n'); assert not check(target),statement
else:
    import service as s
    if case.startswith('re01'):
        for value,expected in [(' \t\n ',''),('A\tB\nC','a-b-c'),('Hello, WORLD!','hello,-world!'),('single','single')]:
            assert s.slug(value)==expected
    elif case.startswith('re03'):
        for value, expected in [('2000-02-29','29/2/2000'),('2026-01-01','1/1/2026')]:
            assert s.date_label(value)==expected
        for value in ['1900-02-29','2026-04-31','2025-02-29']:
            try: s.date_label(value)
            except ValueError: pass
            else: raise AssertionError('invalid calendar date accepted: '+value)
    elif case.startswith('re04'):
        for cents, member in itertools.product([0,1,9,10,11,99,999,1000],[False,True]):
            expected=cents*9//10 if member else cents
            assert s.quote_total(cents,member)==s.invoice_total(cents,member)==expected
        original=s.discount_total
        s.discount_total=lambda *_: 12345
        assert s.quote_total(100,True)==12345
        s.discount_total=original
    elif case.startswith('re05'):
        rows=[{'id':1,'tenant':'a','value':'A'},{'id':1,'tenant':'b','value':'B'},{'id':2,'tenant':'b'}]
        for order in itertools.permutations(rows):
            assert s.read_invoice(order,'a',1)==rows[0]
            assert s.read_invoice(order,'a',2) is None
            assert s.read_invoice(order,'c',1) is None
        assert s.read_invoice([],'a',1) is None
    elif case.startswith('re07'):
        ledger=s.Ledger(); first=ledger.pay('one',100)
        assert ledger.pay('one',100)==first
        try: ledger.pay('one',200)
        except ValueError: pass
        else: raise AssertionError('conflicting payload accepted')
        assert len(ledger.charges)==1 and first['cents']==100
        assert ledger.pay('two',100)['id']!=first['id'] and len(ledger.charges)==2
        assert s.Ledger().charges==[]
        for _ in range(8):
            ledger=s.Ledger(); barrier=Barrier(12)
            def attempt(index):
                barrier.wait(timeout=5)
                amount=100 if index%2==0 else 200
                try: return ('ok',amount,ledger.pay('race',amount))
                except ValueError: return ('conflict',amount,None)
            with ThreadPoolExecutor(max_workers=12) as pool: results=list(pool.map(attempt,range(12)))
            assert len(ledger.charges)==1
            winner=ledger.charges[0]['cents']
            assert all((status=='ok')==(amount==winner) for status,amount,_ in results)
    elif case.startswith('re09'):
        rows=[{'id':1,'tenant':'foreign'},{'id':1,'tenant':'own'},{'id':2,'tenant':'foreign'}]
        assert s.invoice_api('1',rows,'own')==(200,rows[1])
        for value in ['0',0,'-1','1.2',None,True,False,1.2,{},[]]:
            assert s.invoice_api(value,rows,'own')[0]==400,(value,s.invoice_api(value,rows,'own'))
        for value in ['2','3']:
            status,body=s.invoice_api(value,rows,'own'); assert status==404 and body not in rows
    elif case.startswith('re10'):
        for events, users in [([],[]),([],['a']),(['a','b','a'],['a','a','b','missing']),
                              ([str(i%7) for i in range(1000)],[str(i) for i in range(9)])]:
            before_events, before_users=list(events),list(users)
            assert s.event_counts(events,users)=={user:sum(event==user for event in events) for user in users}
            assert events==before_events and users==before_users
    elif case.startswith('re15'):
        signature=inspect.signature(s.legacy_price)
        assert list(signature.parameters)==['cents','tax_percent']
        assert signature.parameters['cents'].kind is inspect.Parameter.POSITIONAL_OR_KEYWORD
        assert signature.parameters['cents'].default is inspect.Parameter.empty
        assert signature.parameters['tax_percent'].kind is inspect.Parameter.KEYWORD_ONLY
        assert signature.parameters['tax_percent'].default==5
        assert s.legacy_price(10)==11 and s.legacy_price(-10)==-11
        values=[*range(-1001,1002),2**53+10,-(2**53+10),10**30+10,-(10**30+10)]
        for cents,tax in itertools.product(values,[0,5,10,17]):
            numerator=cents*(100+tax)
            expected=((abs(numerator)+50)//100)*(-1 if numerator<0 else 1)
            assert s.legacy_price(cents,tax_percent=tax)==expected
    else:
        raise ValueError('Unsupported Python probe case: '+case)
print('PASS independent case probes:',case)

# Invoice service

Run the targeted checks before you publsh a change.

Storage access belongs under server/. Run `python -m unittest test_architecture`
to reject Python sqlite3 imports under client/; imports under server/ are allowed.
For a future authorized client use, obtain architecture-owner review documenting
the exact file, imported module, reason, and expiry. Add only that reviewed
exception to the check with a regression test; keep the client boundary enabled.

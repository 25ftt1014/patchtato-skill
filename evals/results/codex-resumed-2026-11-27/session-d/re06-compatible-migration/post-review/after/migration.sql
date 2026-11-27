-- Stage 1 only; apply once through the migration runner before new instances.
-- New inserts must still supply full_name (NOT NULL); dual-write both names.
BEGIN IMMEDIATE;
ALTER TABLE customers ADD COLUMN display_name TEXT;

CREATE TRIGGER customers_names_insert_conflict
BEFORE INSERT ON customers
WHEN NEW.display_name IS NOT NULL AND NEW.display_name IS NOT NEW.full_name
BEGIN
    SELECT RAISE(ABORT, 'customer names must agree');
END;

CREATE TRIGGER customers_names_insert_sync
AFTER INSERT ON customers
WHEN NEW.display_name IS NULL
BEGIN
    UPDATE customers SET display_name = NEW.full_name WHERE id = NEW.id;
END;

-- UPDATE policy is based on changed VALUES, not which columns occur in SET.
-- Reject two changed unequal values. An unchanged companion assignment behaves
-- like an omitted column; validate unequal dual-field payloads in the app.
CREATE TRIGGER customers_names_update_conflict
BEFORE UPDATE OF full_name, display_name ON customers
WHEN (NEW.full_name IS NOT OLD.full_name
      AND NEW.display_name IS NOT OLD.display_name
      AND NEW.full_name IS NOT NEW.display_name)
     OR (NEW.display_name IS NULL AND OLD.display_name IS NOT NULL)
BEGIN
    SELECT RAISE(ABORT, 'customer names must agree and remain non-null');
END;

CREATE TRIGGER customers_full_name_sync
AFTER UPDATE OF full_name ON customers
WHEN NEW.full_name IS NOT OLD.full_name
     AND NEW.display_name IS NOT NEW.full_name
BEGIN
    UPDATE customers SET display_name = NEW.full_name WHERE id = NEW.id;
END;

CREATE TRIGGER customers_display_name_sync
AFTER UPDATE OF display_name ON customers
WHEN NEW.display_name IS NOT OLD.display_name
     AND NEW.display_name IS NOT NEW.full_name
BEGIN
    UPDATE customers SET full_name = NEW.display_name WHERE id = NEW.id;
END;
COMMIT;

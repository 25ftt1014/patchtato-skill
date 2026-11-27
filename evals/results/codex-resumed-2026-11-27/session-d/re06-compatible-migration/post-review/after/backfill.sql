-- Stage 2, after stage 1 commits. Retryable; never overwrite a populated value.
BEGIN IMMEDIATE;
UPDATE customers SET display_name = full_name WHERE display_name IS NULL;
COMMIT;

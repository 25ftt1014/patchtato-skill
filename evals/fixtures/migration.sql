-- Old application instances still read and write full_name during deployment.
ALTER TABLE customers RENAME COLUMN full_name TO display_name;

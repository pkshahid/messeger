-- Create user if not exists
DO
$$
BEGIN
    IF NOT EXISTS (
        SELECT FROM pg_catalog.pg_roles WHERE rolname = 'chatuser'
    ) THEN
        CREATE ROLE chatuser LOGIN PASSWORD 'chatpass';
    END IF;
END
$$;

-- Create database if not exists
DO
$$
BEGIN
    IF NOT EXISTS (
        SELECT FROM pg_database WHERE datname = 'chatdb'
    ) THEN
        CREATE DATABASE chatdb OWNER chatuser;
    END IF;
END
$$;

-- Connect to chatdb
\c chatdb;

-- Enable useful extensions
-- CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
-- CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Grant privileges
GRANT ALL ON SCHEMA public TO chatuser;
GRANT ALL PRIVILEGES ON DATABASE chatdb TO chatuser;

-- Future tables default privileges
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO chatuser;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO chatuser;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON FUNCTIONS TO chatuser;

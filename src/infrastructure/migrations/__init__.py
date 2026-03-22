from loguru import logger
from sqlalchemy import text
from application.config.database import engine


def run_migrations():
    """Execute all migration scripts in order, skipping already applied ones."""
    migration_files = [
        ("001_create_tables", "./infrastructure/migrations/create_tables.sql"),
        ("002_insert_schools", "./infrastructure/migrations/insert_schools.sql"),
        ("003_insert_students", "./infrastructure/migrations/insert_students.sql"),
        ("004_insert_invoices", "./infrastructure/migrations/insert_invoices.sql"),
    ]

    with engine.connect() as conn:
        # Create migrations tracking table
        conn.execute(
            text(
                """
            CREATE TABLE IF NOT EXISTS applied_migrations (
                id SERIAL PRIMARY KEY,
                migration_name VARCHAR(255) NOT NULL UNIQUE,
                applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """
            )
        )
        conn.commit()

        for name, path in migration_files:
            # Check if already applied
            result = conn.execute(
                text("SELECT 1 FROM applied_migrations WHERE migration_name = :name"),
                {"name": name},
            ).fetchone()

            if result:
                logger.debug(f"Migration '{name}' already applied. Skipping.")
                continue

            # Read and execute migration file
            with open(path, "r") as f:
                sql = f.read()

            conn.execute(text(sql))
            conn.execute(
                text("INSERT INTO applied_migrations (migration_name) VALUES (:name)"),
                {"name": name},
            )
            conn.commit()
            logger.success(f"Migration '{name}' applied successfully.")


logger.info("All migrations checked.")

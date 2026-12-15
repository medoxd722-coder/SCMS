# Database

This directory is intentionally kept free of database exports and live database files. SQL dumps can contain personal data, password hashes, or session records, so keep backups in a private, access-controlled location outside Git.

The application schema is created and updated through Django migrations. From the backend directory, run python manage.py migrate to initialize the database. Configure the database connection through the deployment environment; do not commit credentials, .env files, or database backups.

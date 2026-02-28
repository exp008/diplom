# Diplom Project

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Setup PostgreSQL database:
   This project uses PostgreSQL as the database backend. You need to create a database named `diplom_db` and ensure the `postgres` user is accessible.
   Alternatively, you can provide the password via a `.env` file or environment variable `DB_PASSWORD`.

   ```bash
   sudo -u postgres psql -c "CREATE DATABASE diplom_db;"
   sudo -u postgres psql -c "ALTER USER postgres WITH PASSWORD 'postgres';"
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

4. Start the development server:
   ```bash
   python manage.py runserver
   ```

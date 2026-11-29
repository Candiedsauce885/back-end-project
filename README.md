# The World

Project is about The World game concepts.

## Setup

1. Clone the repository and enter the project folder.

2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate the virtual environment (PowerShell):

   ```bash
   .\.venv\Scripts\Activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the app:

   ```bash
   python run.py
   ```



## Environment variables

This project uses a `.env` file for configuration. To set it up:

1. Copy the example file:

   ```bash
   cp .env.example .env
   ```

2. Fill in real values in `.env`:

   - `JWT_SECRET` – secret key for signing JSON Web Tokens.
   - `INTERNAL_SERVICE_TOKEN` – token used for internal service calls.
   - `DATABASE_URL` – database connection URL, e.g. `sqlite:///instance/dev.db`.



## Run with Docker Compose

### 1. Prerequisites

- Docker and Docker Compose installed.
- You do not need Python or a venv to run the app with Compose (everything runs inside containers).

---

### 2. Environment setup

- Copy `.env.example` to `.env`.
- Make sure `.env` only has `KEY=VALUE` lines (no `*.db` or `instance/` entries).
- Fill in `JWT_SECRET` and any other required variables.
- The `docker-compose.yml` file already defines a Postgres database with:
  - `POSTGRES_USER=game_user`
  - `POSTGRES_PASSWORD=game_password`
  - `POSTGRES_DB=game_db`

---

### 3. Start the stack

From the project root, run:

```bash
- docker compose up --build
'''

This will:

- Build the API image
- Start the API container and the Postgres database

Once the containers are up, open this in your browser or with curl:

- http://localhost:8000/health

You should see a 200 response with JSON like:

```json
{"status": "users service ok"}

Two simple rules to keep in mind:

- Inside ```bash → only commands, no `-` bullets.
- Close the code block with the **same** three backticks you opened with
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

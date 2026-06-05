# AI Attendance Project App

This repository has two Python apps:

- `app.py` - the main Streamlit attendance app.
- `ai-attendance-project-landing-main/app.py` - the Flask landing page.

## Project Structure

```text
ai-attendance-project-app-main/
|-- app.py
|-- requirements.txt
|-- supabase_setup.sql
|-- src/
|   |-- components/
|   |-- database/
|   |-- pipelines/
|   |-- screens/
|   `-- ui/
`-- ai-attendance-project-landing-main/
    |-- app.py
    |-- requirements.txt
    |-- static/
    `-- templates/
```

## Run the Main Attendance App

```powershell
pip install -r requirements.txt
streamlit run app.py
```

## Run the Landing Page

```powershell
cd ai-attendance-project-landing-main
pip install -r requirements.txt
python app.py
```

## Supabase Setup

If the app shows `Could not find the table 'public.students' in the schema cache`,
open Supabase SQL Editor and run the SQL from `supabase_setup.sql` once.

Keep local secrets in `.streamlit/secrets.toml`.

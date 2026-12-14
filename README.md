@"
# Django Workouts

## Setup & Run
1. Create and activate a virtual environment:
   python -m venv venv
   .\venv\Scripts\Activate.ps1

2. Install dependencies:
   pip install -r requirements.txt

3. Run the server:
   cd workout1
   python manage.py runserver
"@ | Out-File -FilePath README.md -Encoding utf8
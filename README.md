# H-ai-Safe
## Cybersecurity Awareness Web Application

## 1. Project Overview
H-ai-Safe is a Django-based educational web application designed to improve cybersecurity awareness. It helps users recognize common cyber threats and understand practical ways to protect their digital information.

## 2. Project Objectives
- Raise awareness of common cybersecurity threats.
- Explain the risks associated with online attacks.
- Provide practical cybersecurity safety guidelines.
- Promote safer internet habits.

## 3. Target Audience
Individuals interested in cybersecurity and online safety.

## 4. Application Pages

| Page | URL | Description |
|---|---|---|
| Home | `/` | Dashboard and project statistics |
| Cyber Threats | `/threats/` | Threats with search and category filters |
| Threat Details | `/threats/<threat_id>/` | Individual threat information |
| Safety Tips | `/safety-tips/` | Safety guidelines with search and category filters |
| About | `/about/` | Project information |
| Admin | `/admin/` | Database management |

## 5. Technologies Used
- Python
- Django
- SQLite
- HTML
- CSS

## 6. Database
The application uses SQLite and Django ORM models.

The database contains:
- Threat – cybersecurity threat information.
- SafetyTip – cybersecurity guidelines.
- Category – threat categories.

Sample data includes five threats, five safety tips, and four categories.

## 7. Application Features
- Dynamic database-driven content.
- Threat search by name.
- Threat filtering by category.
- Safety tip search by title.
- Safety tip filtering by category.
- Individual threat detail pages.
- Dashboard statistics.
- Django Admin for managing records.

## 8. Installation and Execution

1. Install Python.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Apply migrations:

   `python manage.py migrate`

4. Start the application:

   `python manage.py runserver`

5. Open `http://127.0.0.1:8000/` in your browser.

## 9. Project Structure
- `manage.py` – Django management script.
- `config/` – Project configuration.
- `core/` – Main application.
- `core/models.py` – Database models.
- `core/views.py` – Application views and database queries.
- `core/urls.py` – Application routes.
- `core/data.py` – Initial sample data.
- `core/templates/` – HTML templates.
- `core/static/` – CSS styling.
- `db.sqlite3` – SQLite database.
- `requirements.txt` – Project dependencies.
- `PLAN.md` – Project planning document.

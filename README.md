# Freelance Manager

Application Django pour gestion freelance:
- Clients
- Projects
- Tasks
- Invoices
- Payments
- Dashboard
- Admin panel

## Installation

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

Installer Django:
```bash
pip install -r requirements.txt
```

Créer database:
```bash
python manage.py makemigrations
python manage.py migrate
```

Créer admin:
```bash
python manage.py createsuperuser
```

Lancer serveur:
```bash
python manage.py runserver
```

Ouvrir:
```text
http://127.0.0.1:8000/
```

Admin:
```text
http://127.0.0.1:8000/admin/
```

## Notes

Database par défaut: SQLite.  
Pour production, remplacer par PostgreSQL.

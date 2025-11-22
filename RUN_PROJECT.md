# How to Run the Django LMS Project

## Quick Start

1. **Navigate to the project directory:**
   ```bash
   cd /home/choice/Documents/projectVC/django-lms
   ```

2. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```
   You should see `(venv)` at the beginning of your command prompt.

3. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

4. **Access the application:**
   - Open your web browser and go to: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## If Port 8000 is Already in Use

If you see "That port is already in use", you can specify a different port:

```bash
python manage.py runserver 8001
```

Then access the application at: `http://127.0.0.1:8001/`

## Additional Commands

### Create a Superuser (Admin Account)
To access the admin panel, you'll need to create a superuser:

```bash
python manage.py createsuperuser
```

Follow the prompts to set up your admin username, email, and password.

### Run Database Migrations (if needed)
If you make changes to models:

```bash
python manage.py makemigrations
python manage.py migrate
```

### Collect Static Files (if needed)
If static files aren't loading properly:

```bash
python manage.py collectstatic
```

## Stopping the Server

Press `Ctrl+C` in the terminal to stop the development server.

## Troubleshooting

- **If dependencies are missing:** Run `pip install -r requirements/local.txt`
- **If you see import errors:** Make sure the virtual environment is activated
- **If the database is empty:** Run `python manage.py migrate` to set up the database tables


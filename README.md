# Django Notes CRUD

A simple notes management application built with **Django 4.1** and **SQLite**. The project demonstrates a complete CRUD workflow using Django models, generic class-based views, templates, URL routing, and automated tests.

## Features

- Create notes with a title and content
- Display the five most recent notes
- View note details
- Edit existing notes
- Delete notes
- Record creation dates automatically
- Manage notes through Django Admin
- Validate CRUD operations with automated tests

## Technologies

- Python
- Django 4.1
- SQLite
- HTML
- Django ORM
- Django Template Language

## Project Structure

```text
Django-Notes-CRUD/
├── manage.py
├── project_notes/
│   ├── settings.py
│   └── urls.py
└── mynotes/
    ├── migrations/
    ├── templates/
    │   ├── note_list.html
    │   ├── note_detail.html
    │   └── note_edit.html
    ├── admin.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
````

## Installation

```bash
git clone https://github.com/CeciliaCode/Django-Notes-CRUD.git
cd Django-Notes-CRUD

python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### macOS or Linux

```bash
source .venv/bin/activate
```

Install Django and prepare the database:

```bash
pip install Django==4.1
python manage.py migrate
```

Run the application:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## Routes

| Route                   | Description           |
| ----------------------- | --------------------- |
| `/mynotes/`             | List recent notes     |
| `/mynotes/new/`         | Create a note         |
| `/mynotes/<id>/`        | View a note           |
| `/mynotes/<id>/edit/`   | Edit a note           |
| `/mynotes/<id>/delete/` | Delete a note         |
| `/admin/`               | Django administration |

## Tests

```bash
python manage.py test
```

The test suite covers note creation, editing, detail visualization, deletion, and list loading.

## License

Distributed under the [MIT License](LICENSE).

```
```

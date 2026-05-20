# Todo App

A simple todo app built with Flask + SQLite.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000 in your browser.

## Structure

```
todo-flask/
├── app.py              # Flask routes + SQLite logic
├── templates/
│   └── index.html      # Jinja HTML template
├── requirements.txt
└── .gitignore
```

The SQLite database (`todos.db`) is created automatically on first run.

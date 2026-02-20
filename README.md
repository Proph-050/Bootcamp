

## Tech Stack
- Python
- Django
- uv (package manager)

## Setup

### Prerequisites
- Python 3.x
- uv

### Installation

1. Clone the repo
```bash
   git clone <your-repo-url>
   cd <project-name>
```

2. Create virtual environment & install dependencies
```bash
   uv venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   uv pip install django
```

3. Run migrations
```bash
   python manage.py migrate
```

4. Start the server
```bash
   python manage.py runserver
```
EOF
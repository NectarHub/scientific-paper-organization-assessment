# Scientific Paper Organization Assessment and Review Recommendation System

A Python-based web application that evaluates the organization and structure of scientific research papers and provides section-wise recommendations for improvement.

## 1. Project Overview

This system aims to help students, researchers, and supervisors assess the structural organization of scientific papers.

### Main Features

- Upload scientific papers in PDF format.
- Extract and preprocess PDF text.
- Detect major scientific paper sections.
- Assess paper organization and section completeness.
- Evaluate section order and structural consistency.
- Generate section-wise improvement recommendations.
- Produce downloadable PDF assessment reports.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Backend | Flask |
| PDF Processing | PyMuPDF |
| Text Processing | Python, Regex |
| NLP | Rule-based NLP |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |
| Frontend | HTML, CSS, Bootstrap, JavaScript |
| PDF Reports | ReportLab |
| Testing | Pytest |
| Version Control | Git & GitHub |

## 3. Project Structure

```text
scientific-paper-review-system/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   ├── utils/
│   ├── templates/
│   └── static/
│
├── instance/
│
├── storage/
│   ├── uploads/
│   └── reports/
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
├── uv.lock
├── run.py
└── README.md
```

*Note: Some files and directories will be added as development progresses.*

## 4. Prerequisites

Before setting up the project, install:

- Python 3.11
- Git
- uv (Python package and project manager)
- Visual Studio Code (recommended)

Check your installations:

```bash
python --version
git --version
uv --version
```

## 5. Getting Started

Follow these steps to set up the project on your local machine.

### Step 1: Clone the Repository

```bash
git clone <REPOSITORY_URL>
```

Navigate into the project directory:

```bash
cd scientific-paper-review-system
```

### Step 2: Switch to the Development Branch

```bash
git switch develop
```

Always start your development work from the latest `develop` branch.

### Step 3: Create Your Environment File

Copy the example environment file:

**Windows (Git Bash):**

```bash
cp .env.example .env
```

**Windows (Command Prompt):**

```cmd
copy .env.example .env
```

Open `.env` and generate your own Flask secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Paste the generated value into `.env`:

```env
SECRET_KEY=your-generated-secret-key
DATABASE_URL=sqlite:///scientific_paper.db
```

**Important:**
- Never commit your `.env` file.
- Never share your actual secret key.
- Each developer should maintain their own local `.env` file.

### Step 4: Install Dependencies

We use `uv` to manage Python dependencies.

```bash
uv sync
```

This command creates the virtual environment and installs the dependencies recorded in the project configuration and lockfile.

### Step 5: Activate the Virtual Environment

**Windows (Git Bash):**

```bash
source .venv/Scripts/activate
```

**Windows (Command Prompt):**

```cmd
.venv\Scripts\activate
```

### Step 6: Run the Application

```bash
python run.py
```

Open your browser:

```text
http://127.0.0.1:5000/
```

### Step 7: Test the Database Connection

Visit:

```text
http://127.0.0.1:5000/test-db
```

Expected response:

```json
{
    "message": "Database connection is working!",
    "status": "success"
}
```

If you receive a successful response, your Flask application can connect to SQLite.

The database file will be created inside the `instance/` directory.

## 6. Git Workflow and Branching Strategy

We follow a feature-branch workflow to keep development organized.

```text
main
  |
  └── develop
        |
        ├── feature/project-setup
        ├── feature/pdf-processing
        ├── feature/text-preprocessing
        ├── feature/section-detection
        ├── feature/organization-assessment
        ├── feature/scoring
        ├── feature/recommendations
        └── feature/frontend
```

### Branch Responsibilities

| Branch | Purpose |
|---|---|
| `main` | Stable and tested code |
| `develop` | Integrated development code |
| `feature/*` | Individual feature development |

### Creating a Feature Branch

Before starting a task:

```bash
git switch develop
git pull origin develop
git switch -c feature/your-feature-name
```

### Committing Your Changes

```bash
git add .
git commit -m "feat: describe your changes"
git push -u origin feature/your-feature-name
```

After pushing, create a Pull Request targeting `develop`.

**Important Team Rules:**

1. Never commit directly to `main`.
2. Do not work directly on `develop`.
3. Create a separate feature branch for your assigned task.
4. Pull the latest `develop` before starting new work.
5. Use meaningful commit messages.
6. Review and test your changes before creating a Pull Request.
7. Do not commit `.env`, virtual environments, generated databases, or uploaded documents.

## 7. Environment Variables

The project uses environment variables for local configuration.

| Variable | Description |
|---|---|
| `SECRET_KEY` | Flask application secret key |
| `DATABASE_URL` | SQLite database connection URI |

Each developer must create their own `.env` file using `.env.example`.

## 8. Development Guidelines

- Follow the existing project structure.
- Write reusable and modular Python code.
- Use meaningful variable and function names.
- Add tests for implemented features.
- Avoid introducing additional frameworks without team agreement.
- Communicate changes that affect shared modules or database structures.



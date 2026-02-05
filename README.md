# Hello Schnelltek (Flask)

Quick setup instructions for Windows (PowerShell).

1. Create and activate a venv:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. Run the app:

```powershell
python app.py
```

Open http://127.0.0.1:5000/ in your browser.

VS Code tips:

- Select the interpreter `.venv\Scripts\python.exe`.
- Install the Python extension for debugging and linting.

Git / GitHub:

- Initialize repo: `git init`, `git add .`, `git commit -m "Initial Flask app"`.
- Create a GitHub repo and add remote: `git remote add origin <url>` then `git push -u origin main`.

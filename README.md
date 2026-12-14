# Flask Portfolio — Azure App Service Semester Project

This starter repository supports the semester lab:

**Automated Deployment of a Web Application on Microsoft Azure App Service Using GitHub Actions CI/CD Pipeline.**

## 1. What is included

- A responsive Flask personal portfolio website (Navigation, Hero, About Me, Education, Technical Skills, Projects, Experience & Certifications, Contact, and Footer).
- Custom 404 and 500 error pages matching the site design.
- Lightweight vanilla JavaScript (`static/js/main.js`) for mobile navigation and dynamic copyright year.
- A health-check endpoint at `/health`.
- A pytest test suite covering routes, portfolio sections, and error handling.
- A GitHub Actions workflow that runs tests before deployment.
- An Azure App Service deployment job using Azure Login and `azure/webapps-deploy`.
- A `Procfile` with the Gunicorn startup command.

## 2. Requirements

- Windows 10/11
- Python 3.11 or newer (workflow currently uses Python 3.12)
- Git
- Antigravity IDE
- GitHub account
- Azure subscription for the real cloud deployment

## 3. Run locally in Antigravity

Open this folder in Antigravity. Open its PowerShell terminal and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pytest
pytest
python app.py
```

Open http://127.0.0.1:5000 in your browser. The health check is at http://127.0.0.1:5000/health.

If PowerShell blocks virtual-environment activation, run this for the current terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Personalize the portfolio

Edit `templates/index.html` and replace:
- `Your Name`
- The about-me paragraph
- Education entries
- Technical skills
- Project descriptions
- Experience and certifications
- Email address
- GitHub and LinkedIn links

You can change the appearance in `static/css/style.css`.

## 5. Push to GitHub

Create an empty GitHub repository (do not initialize it with a README if you plan to push this existing folder). Then, from this folder:

```powershell
git init
git add .
git commit -m "Initial Flask portfolio project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own repository URL.

## 6. Configure Azure before enabling deployment

The workflow expects these GitHub repository Actions secrets:

- `AZURE_CREDENTIALS`: JSON credentials for a Microsoft Entra service principal with appropriately scoped permission to deploy to the target Web App.
- `AZURE_WEBAPP_NAME`: the exact Azure App Service Web App name.

Do not commit Azure credentials, passwords, access tokens, or `.env` files.

The workflow deploys only after the `test` job succeeds. The deployment job runs for pushes to `main` and manual workflow dispatch. The GitHub repository must contain a valid Azure Web App and the required secrets before the deployment job can succeed.

**Important:** Creating an Azure account, subscription, resource group, App Service, service principal, permissions, and GitHub secrets is a separate guided project step. This ZIP does not create Azure resources or contain credentials.

## 7. Azure App Service configuration

For a Linux Python App Service, configure the startup command as:

```bash
gunicorn --bind=0.0.0.0 --timeout 600 app:app
```

The included `Procfile` contains the same command. We will verify the appropriate runtime and startup configuration during the Azure phase.

## 8. Project structure

```text
azure-flask-portfolio-semester-project/
├── .github/
│   └── workflows/
│       └── azure-deploy.yml
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── templates/
│   ├── 404.html
│   ├── 500.html
│   └── index.html
├── tests/
│   └── test_app.py
├── .env.example
├── .gitignore
├── app.py
├── Procfile
├── pytest.ini
├── README.md
└── requirements.txt
```

## 9. Suggested evidence for submission

Capture your own screenshots as you complete each stage:
1. Portfolio running locally.
2. GitHub repository and project structure.
3. Azure App Service overview and configuration.
4. GitHub Actions workflow file.
5. Successful test and deployment workflow.
6. Live Azure-hosted portfolio.
7. A second deployment after changing the homepage.

## 10. Troubleshooting

- **`python` not found:** try `py --version`; install Python if neither command works.
- **Activation blocked:** use the process-scoped PowerShell execution policy command above.
- **Module not found:** activate `.venv` and run `pip install -r requirements.txt`.
- **Tests fail:** run `pytest -q` and inspect the first failing assertion.
- **Workflow does not start:** confirm the file is under `.github/workflows/` and the push targets `main`.
- **Azure login fails:** verify the `AZURE_CREDENTIALS` secret is valid JSON and its principal has the required access.
- **App does not start:** check App Service application logs, runtime configuration, installed dependencies, and the Gunicorn startup command.

## 11. Learning sequence

Complete the project in order:
1. Prepare local environment and run the app.
2. Understand and test the code.
3. Create GitHub repository and push.
4. Set up Azure App Service.
5. Configure secure GitHub-to-Azure authentication.
6. Enable the workflow and deploy.
7. Verify the live site.
8. Change the portfolio and demonstrate continuous deployment.

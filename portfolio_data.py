"""Structured content and project case-study data for Uzair Ahmad's portfolio."""

PROFILE = {
    "name": "Uzair Ahmad",
    "brand_short": "Uzair Ahmad",
    "positioning": "Software Engineer | AI & Intelligent Systems | Quantitative Computing",
    "headline": "Building software, exploring intelligence, and engineering ideas into practical systems.",
    "intro": (
        "Computer Science graduate from the Institute of Management Sciences (IMSciences), "
        "Peshawar. I focus on understanding how systems work beneath the surface — from "
        "web applications and relational data models to machine learning, quantitative "
        "computing, and automated cloud deployment."
    ),
    "location": "Peshawar, Pakistan",
    "institution": "Institute of Management Sciences (IMSciences)",
    "email": "imuzairahmad8@gmail.com",
    "github_url": "https://github.com/UzairAhmad88",
    "github_handle": "UzairAhmad88",
    "linkedin_url": "",
}

JOURNEY_STAGES = [
    {
        "phase": "01",
        "title": "Computer Science Foundations",
        "context": "IMSciences, Peshawar",
        "summary": (
            "Built a foundation in algorithms, data structures, operating systems, "
            "computer networks, and software engineering principles — learning to reason "
            "about how software behaves under the hood rather than relying on abstractions alone."
        ),
    },
    {
        "phase": "02",
        "title": "Web Development & Application Engineering",
        "context": "Full-Stack Systems",
        "summary": (
            "Moved from static pages to interactive full-stack applications using Python, "
            "Flask, JavaScript, TypeScript, React, Next.js, and Node.js, focusing on clean "
            "routing, REST APIs, and responsive user interfaces."
        ),
    },
    {
        "phase": "03",
        "title": "Database & Backend Engineering",
        "context": "Data Modeling & Auth",
        "summary": (
            "Designed relational schemas in PostgreSQL, SQL, and Supabase, working with "
            "SQLAlchemy, authentication and authorization flows, and structured business rules "
            "for management and commercial applications."
        ),
    },
    {
        "phase": "04",
        "title": "AI & Machine Learning Exploration",
        "context": "Intelligent Systems",
        "summary": (
            "Studied and experimented with neural architectures (ANN, CNN, RNN, LSTM, GRU, "
            "Transformers), NLP, feature engineering, and multi-agent decision-support workflows."
        ),
    },
    {
        "phase": "05",
        "title": "Quantitative Modeling & Financial Computing",
        "context": "Time-Series & Risk",
        "summary": (
            "Explored statistical time-series forecasting (ARIMA, SARIMA, VAR), stationarity, "
            "PCA, Hidden Markov Models, Monte Carlo simulation, and Sharpe-ratio portfolio "
            "optimization."
        ),
    },
    {
        "phase": "06",
        "title": "Cloud Engineering & Automated Deployment",
        "context": "DevOps & CI/CD",
        "summary": (
            "Connected development to production using Git, GitHub Actions, automated pytest "
            "suites, OpenID Connect (OIDC) passwordless authentication, Gunicorn, and "
            "Microsoft Azure App Service."
        ),
    },
]

EXPERTISE_CATEGORIES = [
    {
        "code": "01",
        "title": "Programming Languages",
        "note": "Core languages used across systems, web, and analytical work.",
        "items": ["Python", "JavaScript", "TypeScript", "SQL", "HTML5 & CSS3"],
    },
    {
        "code": "02",
        "title": "Frontend Engineering",
        "note": "Responsive, accessible interfaces and component-driven web apps.",
        "items": ["React", "Next.js", "Jinja2 Templates", "Tailwind CSS", "Bootstrap", "Responsive Design"],
    },
    {
        "code": "03",
        "title": "Backend Engineering",
        "note": "Server-side routing, APIs, authentication flows, and WSGI hosting.",
        "items": ["Flask", "Node.js", "Express.js", "REST APIs", "Gunicorn", "Error & Health Endpoints"],
    },
    {
        "code": "04",
        "title": "AI & Machine Learning",
        "note": "Studied architectures and applied experiments in intelligent systems.",
        "items": [
            "Machine Learning & Deep Learning",
            "ANN, CNN, RNN, LSTM, GRU",
            "Transformers & NLP",
            "Multi-Agent Systems",
            "Feature Engineering & Evaluation",
        ],
    },
    {
        "code": "05",
        "title": "Data Science & Quantitative Computing",
        "note": "Academic study, experimental modeling, and portfolio analytics.",
        "items": [
            "NumPy & Pandas",
            "Time-Series (ARIMA, SARIMA, VAR)",
            "Stationarity & Decomposition",
            "PCA, Clustering & HMMs",
            "Monte Carlo Simulation",
            "Portfolio Optimization & Sharpe Ratio",
        ],
    },
    {
        "code": "06",
        "title": "Databases",
        "note": "Relational schema design, integrity constraints, and data access.",
        "items": ["PostgreSQL", "SQL", "Supabase", "SQLAlchemy", "Relational Data Modeling"],
    },
    {
        "code": "07",
        "title": "Cloud & DevOps",
        "note": "Automated testing, CI/CD pipelines, and cloud hosting.",
        "items": [
            "Git & GitHub",
            "GitHub Actions (CI/CD)",
            "Microsoft Azure App Service",
            "OpenID Connect (OIDC)",
            "Docker & Jenkins",
            "Vercel",
        ],
    },
    {
        "code": "08",
        "title": "Engineering & Testing Tools",
        "note": "Verification, environment isolation, and workflow discipline.",
        "items": ["pytest", "uv & Virtual Environments", "Environment Configuration", "Antigravity & VS Code"],
    },
]

PROJECTS = [
    {
        "slug": "azure-flask-portfolio-cicd",
        "number": "01",
        "tier": "featured",
        "category": "Cloud & DevOps Engineering",
        "title": "Azure Flask Portfolio & CI/CD Pipeline",
        "subtitle": "Passwordless OIDC deployment to Microsoft Azure App Service via GitHub Actions",
        "status": "Implemented & Deployed",
        "short_description": (
            "A Python Flask web application engineered with automated pytest verification, "
            "Gunicorn Linux WSGI configuration, and passwordless OpenID Connect (OIDC) "
            "deployment to Microsoft Azure App Service."
        ),
        "problem": (
            "Manual server uploads are error-prone and difficult to reproduce. This project "
            "addresses how to move a Flask application from local Windows development to "
            "Linux cloud hosting safely, automatically running tests before any deployment "
            "and avoiding long-lived cloud secrets."
        ),
        "role": (
            "Designed the Flask application structure, built the responsive frontend, wrote "
            "the pytest suite, configured Gunicorn and Procfile settings, and verified the "
            "GitHub Actions CI/CD workflow with Azure User-Assigned Managed Identity."
        ),
        "stack": [
            "Python 3.11",
            "Flask",
            "pytest",
            "Gunicorn",
            "GitHub Actions",
            "Azure App Service (Linux)",
            "OpenID Connect (OIDC)",
        ],
        "architecture_decisions": [
            "Exposed a dedicated /health endpoint returning HTTP 200 JSON for platform health checks.",
            "Separated test and deploy jobs in GitHub Actions so deployment is blocked if any test fails.",
            "Used Azure User-Assigned Managed Identity with OIDC federated credentials instead of static publish profiles or client secrets.",
            "Configured pythonpath = . in pytest.ini so both local and CI runners resolve application imports consistently.",
        ],
        "implemented_vs_planned": {
            "implemented": [
                "Flask routes (/, /health, /projects/<slug>) and custom 404/500 error handlers.",
                "Automated pytest suite verifying HTTP status codes, templates, and JSON responses.",
                "GitHub Actions workflow (.github/workflows/azure-deploy.yml) with OIDC login and Azure Web Apps deploy.",
            ],
            "planned": [
                "Expanded project case-study pages and ongoing portfolio refinements.",
            ],
        },
        "learned": (
            "Gained practical experience reconciling local Windows development with Linux "
            "production environments, managing OIDC federated credentials, and structuring "
            "CI gates before deployment."
        ),
        "github_url": "https://github.com/UzairAhmad88/azure-flask-portfolio-semester-project",
        "live_url": "",
    },
    {
        "slug": "multi-agent-decision-support",
        "number": "02",
        "tier": "featured",
        "category": "AI Systems & Architecture",
        "title": "Multi-Agent Decision Support for Client Acquisition & Retention",
        "subtitle": "CRM-oriented intelligent decision-support architecture",
        "status": "Architecture & Active Development",
        "short_description": (
            "An intelligent CRM decision-support platform exploring how specialized AI agents "
            "can collaborate on prospect intelligence, client acquisition workflows, and "
            "retention analysis within a database-backed web application."
        ),
        "problem": (
            "Client acquisition and retention workflows often fragment across disconnected "
            "notes, spreadsheets, and manual follow-ups. The system explores organizing "
            "prospect research, qualification, and retention signals into a structured, "
            "auditable multi-agent workflow."
        ),
        "role": (
            "System architect and developer defining the multi-agent coordination model, "
            "relational CRM data schema, backend API boundaries, and automated deployment "
            "workflow."
        ),
        "stack": [
            "Python",
            "Multi-Agent Systems",
            "CRM Workflows",
            "Relational Database",
            "REST APIs",
            "DevOps & CI/CD",
        ],
        "architecture_decisions": [
            "Separated agent responsibilities by domain task (prospect intelligence, acquisition support, retention monitoring) rather than using a single monolithic prompt.",
            "Anchored agent outputs to structured database records so recommendations remain traceable to CRM state.",
            "Designed the application around repeatable deployment pipelines from the outset.",
        ],
        "implemented_vs_planned": {
            "implemented": [
                "System architecture definition, CRM workflow mapping, and core backend/database structure.",
            ],
            "planned": [
                "Full end-to-end agent orchestration evaluation, automated retention scoring pipelines, and production hardening.",
            ],
        },
        "learned": (
            "Learned why multi-agent systems require clear state boundaries, deterministic "
            "data schemas, and human-in-the-loop checkpoints rather than unconstrained "
            "agent autonomy."
        ),
        "github_url": "",
        "live_url": "",
    },
    {
        "slug": "quantitative-portfolio-engine",
        "number": "03",
        "tier": "featured",
        "category": "Quantitative Computing",
        "title": "Quantitative Portfolio Optimization Engine",
        "subtitle": "Risk-return modeling, efficient frontier analysis, and market data caching",
        "status": "Core Modeling & Planned Modules",
        "short_description": (
            "A computational finance project focused on computing expected returns, portfolio "
            "volatility, Sharpe ratios, and optimal asset weights under investment "
            "constraints with validated and cached historical market data."
        ),
        "problem": (
            "Constructing a diversified portfolio requires balancing expected return against "
            "covariance-driven risk while respecting real constraints (weight bounds, "
            "risk-free rate assumptions, and clean historical price series)."
        ),
        "role": (
            "Designed the quantitative computation pipeline, data validation and caching "
            "requirements, and mathematical formulation for mean-variance optimization."
        ),
        "stack": [
            "Python",
            "NumPy",
            "Pandas",
            "Statistical Modeling",
            "Mean-Variance Optimization",
            "Data Validation & Caching",
        ],
        "architecture_decisions": [
            "Isolated market data ingestion, validation, and local caching from the optimization solver so calculations remain reproducible.",
            "Parameterized the risk-free rate and portfolio weight constraints explicitly instead of hardcoding assumptions.",
            "Structured outputs around interpretable metrics: expected return, annualized volatility, Sharpe ratio, and efficient frontier coordinates.",
        ],
        "implemented_vs_planned": {
            "implemented": [
                "Mathematical formulation and core return, volatility, covariance, and Sharpe-ratio computation design.",
            ],
            "planned": [
                "Automated market data caching layer, interactive efficient frontier visualization, and out-of-sample backtesting.",
            ],
        },
        "learned": (
            "Deepened understanding of how sensitive mean-variance optimization is to input "
            "estimation error, data quality, and covariance stability."
        ),
        "github_url": "",
        "live_url": "",
    },
    {
        "slug": "libragems",
        "number": "04",
        "tier": "featured",
        "category": "Full-Stack Product Engineering",
        "title": "LibraGems",
        "subtitle": "Commercial gemstone showcase and catalog platform",
        "status": "Web Application Project",
        "short_description": (
            "A commercial gemstone business and portfolio website combining high-clarity "
            "product presentation, gemstone imagery, and structured backend data integration "
            "with Next.js, React, Tailwind CSS, and Supabase."
        ),
        "problem": (
            "Gemstone businesses need a trustworthy digital storefront where visual "
            "authenticity, clean categorization, and fast page loads matter far more than "
            "cluttered e-commerce templates."
        ),
        "role": (
            "Translated business presentation requirements into a responsive Next.js and "
            "Tailwind CSS frontend integrated with Supabase for structured catalog data "
            "and deployment."
        ),
        "stack": [
            "Next.js",
            "React",
            "TypeScript / JavaScript",
            "Tailwind CSS",
            "Supabase",
            "Web Deployment",
        ],
        "architecture_decisions": [
            "Used Next.js and Tailwind CSS for fast, responsive rendering and consistent visual spacing around gemstone photography.",
            "Backed catalog metadata with Supabase to keep product updates structured and decoupled from UI components.",
            "Prioritized restrained typography and neutral surfaces so gemstone colors remain the visual focal point.",
        ],
        "implemented_vs_planned": {
            "implemented": [
                "Frontend product presentation, responsive layout, gemstone showcase structure, and Supabase integration.",
            ],
            "planned": [
                "Extended filtering and ongoing catalog refinements.",
            ],
        },
        "learned": (
            "Practiced aligning technical architecture with commercial presentation needs — "
            "balancing image quality, layout restraint, and maintainable backend data."
        ),
        "github_url": "",
        "live_url": "",
    },
    {
        "slug": "teacher-salary-management",
        "number": "05",
        "tier": "supporting",
        "category": "Database & Backend Systems",
        "title": "Teacher Salary Management System",
        "subtitle": "Relational payroll, attendance, leave, and advance-loan tracking",
        "status": "Academic Database Project",
        "short_description": (
            "A database-driven management application modeling teacher profiles, monthly "
            "attendance, leave adjustments, advance loans, and automated salary record "
            "calculations through normalized relational tables."
        ),
        "problem": (
            "Manual payroll tracking in educational institutions frequently leads to "
            "miscalculations when combining base pay, attendance deductions, approved leaves, "
            "and recurring advance-loan installments."
        ),
        "role": (
            "Modeled the relational database schema, foreign-key relationships, and salary "
            "calculation logic linking attendance, leave, and loan records."
        ),
        "stack": ["SQL", "Relational Database Design", "Python / Backend Logic", "CRUD Workflows"],
        "architecture_decisions": [
            "Normalized teacher profiles, attendance logs, leave records, advance loans, and salary slips into distinct linked tables.",
            "Separated base salary definitions from monthly computed payroll records to preserve historical accuracy.",
        ],
        "implemented_vs_planned": {
            "implemented": [
                "Relational schema design, teacher/attendance/leave/loan data relationships, and salary calculation workflows.",
            ],
            "planned": [
                "Exportable monthly payroll summaries.",
            ],
        },
        "learned": (
            "Strengthened practical SQL modeling skills, particularly around referential "
            "integrity and auditability in financial record-keeping."
        ),
        "github_url": "",
        "live_url": "",
    },
    {
        "slug": "management-applications",
        "number": "06",
        "tier": "supporting",
        "category": "Applied Software Systems",
        "title": "Event, Complaint & Blood Donation Management Systems",
        "subtitle": "Database-backed operational workflows for campus and community use",
        "status": "Academic Applications",
        "short_description": (
            "A suite of practical management applications — covering Event Management, "
            "Complaint Tracking, and Blood Donation & Camp Management — built to practice "
            "structured CRUD workflows, role-based actions, and relational data integrity."
        ),
        "problem": (
            "Operational coordination for events, institutional complaints, and blood "
            "donation camps breaks down when registrations, status updates, and donor/camp "
            "records are tracked informally."
        ),
        "role": (
            "Designed database schemas, user workflows, and core application logic across "
            "all three management systems."
        ),
        "stack": ["Python", "SQL", "HTML5 & CSS3", "Web Forms & Validation", "Relational Modeling"],
        "architecture_decisions": [
            "Modeled explicit status lifecycles (e.g., complaint submission -> review -> resolution) to prevent inconsistent state.",
            "Structured donor, camp, and event registration entities with clear relational keys.",
        ],
        "implemented_vs_planned": {
            "implemented": [
                "Core data models, registration/tracking workflows, and foundational interfaces across academic coursework.",
            ],
            "planned": [
                "Consolidation into unified API-driven services where needed.",
            ],
        },
        "learned": (
            "Built fluency in translating real-world administrative processes into clean "
            "database schemas and predictable user workflows."
        ),
        "github_url": "",
        "live_url": "",
    },
]

RESEARCH_INTERESTS = [
    {
        "area": "Multi-Agent AI Systems",
        "label": "Active Exploration",
        "summary": "Coordinating specialized agents with clear state boundaries, tool use, and structured outputs for decision support.",
    },
    {
        "area": "Time-Series Forecasting",
        "label": "Studied & Experimented",
        "summary": "Stationarity testing, seasonal decomposition, ARIMA, SARIMA, and Vector Autoregression (VAR) for temporal data.",
    },
    {
        "area": "Quantitative Finance & Portfolio Optimization",
        "label": "Studied & Applied",
        "summary": "Risk-return trade-offs, Sharpe ratio optimization, efficient frontier geometry, and Monte Carlo simulation.",
    },
    {
        "area": "Deep Learning Architectures",
        "label": "Studied",
        "summary": "Understanding inductive biases across ANNs, CNNs, RNNs, LSTMs, GRUs, and Transformer attention mechanisms.",
    },
    {
        "area": "Stochastic Processes & Hidden Markov Models",
        "label": "Studied",
        "summary": "Regime-switching intuition, latent state transitions, and probabilistic modeling under uncertainty.",
    },
    {
        "area": "Intelligent Decision Support & Predictive Analytics",
        "label": "Active Exploration",
        "summary": "Combining feature engineering, model evaluation, and interpretable interfaces to support human decisions.",
    },
]

ENGINEERING_PRINCIPLES = [
    {
        "step": "01",
        "title": "Understand the Problem First",
        "detail": "Clarify the domain constraints, failure modes, and user needs before choosing tools or writing code.",
    },
    {
        "step": "02",
        "title": "Define Clear Requirements",
        "detail": "Separate core functionality from nice-to-have scope so systems stay focused and maintainable.",
    },
    {
        "step": "03",
        "title": "Design the Architecture",
        "detail": "Establish clean boundaries between routing, business logic, data access, and presentation.",
    },
    {
        "step": "04",
        "title": "Model the Data",
        "detail": "Design normalized schemas, explicit state transitions, and validation rules early.",
    },
    {
        "step": "05",
        "title": "Implement Incrementally",
        "detail": "Build in small, inspectable phases rather than large, untestable rewrites.",
    },
    {
        "step": "06",
        "title": "Test and Validate",
        "detail": "Verify routes, edge cases, and expected behavior with automated tests like pytest.",
    },
    {
        "step": "07",
        "title": "Deploy and Verify",
        "detail": "Use repeatable CI/CD pipelines, health checks, and least-privilege authentication such as OIDC.",
    },
    {
        "step": "08",
        "title": "Document Important Decisions",
        "detail": "Record architectural trade-offs and operational steps so the system remains understandable over time.",
    },
]


def get_project_by_slug(slug: str) -> dict | None:
    """Return a project case study dictionary matching the given slug, or None."""
    for project in PROJECTS:
        if project["slug"] == slug:
            return project
    return None

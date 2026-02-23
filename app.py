from flask import Flask, render_template, jsonify
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-in-production")

# ── Sample data — replace with your own ──────────────────────────────────────

PROJECTS = [
    {
        "id": "nfl-team-profiling",
        "title": "NFL Team Profiling",
        "category": "Machine Learning",
        "year": "2026",
        "summary": "Exploring team play styles with ML techniques like PCA and clustering to scout your next opponent.",
        "description": "Full description of the project goes here. What problem did it solve? What tech did you use? What did you learn?",
        "tags": ["Python", "scikit-learn", "PCA", "t-SNE", "Clustering", "Plotly"],
        "article_url": "#",   # Link to write-up / blog post
        "github_url": "https://github.com/jmiller240/nfl-team-clustering",    # GitHub repo (set to None to hide)
        "image": None,        # Path to static image, e.g. "img/project-alpha.png"
    },
    {
        "id": "nfl-game-predictions",
        "title": "NFL Game Prediction Model",
        "category": "Machine Learning",
        "year": "2025",
        "summary": "Since everyone is talking about EPA... how predictive is it really?",
        "description": "Full project description. Talk about the challenges, your approach, and the outcome.",
        "tags": ["Python", "scikit-learn", "Logistic Regression", "Linear Regression"],
        "article_url": "#",
        "github_url": "https://github.com/jmiller240/nfl-game-prediction",
        "image": None,
    },
    {
        "id": "fandom-dot-com",
        "title": "fandom.com",
        "category": "Web Development",
        "year": "2025",
        "summary": "A lightweight, mobile-first, games-focused sports app.",
        "description": "Longer narrative about the project.",
        "tags": ["Flask", ],
        "article_url": None,
        "github_url": "#",
        "image": None,
    },
]

ARTICLES = [
    {
        "title": "NFL Conference Championship Weekend Recap",
        "date": "January 2026",
        "publication": "Clanker Analytic",
        "summary": "Seahawks vs. Patriots, take 2",
        "url": "https://substack.com/home/post/p-185914186",
        "tags": ["Python", "Sports Analytics"],
    },
]

RESUME = {
    "name": "Jack Miller",
    "title": "Software Engineer / Data Scientist",
    "email": "millerjd125@gmail.com",
    "github": "github.com/jmiller240",
    "linkedin": "linkedin.com/in/jack-miller-8b3a8319a/",
    "summary": (
        "A driven engineer with a passion for building things that matter. "
        "Experienced across the full stack with a specialization in data-intensive systems."
    ),
    "experience": [
        {
            "company": "Acme Corp",
            "role": "Senior Software Engineer",
            "period": "2022 — Present",
            "bullets": [
                "Led migration of monolith to microservices, reducing deploy time by 60%.",
                "Designed and maintained data pipelines processing 10M+ events per day.",
                "Mentored 3 junior engineers and ran bi-weekly tech talks.",
            ],
        },
        {
            "company": "Startup Inc.",
            "role": "Software Engineer",
            "period": "2019 — 2022",
            "bullets": [
                "Built and shipped core product features used by 50k+ users.",
                "Integrated third-party APIs and payment systems from scratch.",
            ],
        },
    ],
    "education": [
        {
            "school": "Taylor University",
            "degree": "B.S. Computer Science / Systems",
            "year": "2023",
        }
    ],
    "skills": ["Python", "SQL", "Flask", "React", "AWS", "Docker", "PostgreSQL", "dbt", "Spark"],
}

# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    featured = PROJECTS[:3]
    recent_articles = ARTICLES[:2]
    return render_template("index.html", projects=featured, articles=recent_articles, resume=RESUME)

@app.route("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS, resume=RESUME)

@app.route("/projects/<project_id>")
def project_detail(project_id):
    project = next((p for p in PROJECTS if p["id"] == project_id), None)
    if project is None:
        return render_template("404.html"), 404
    return render_template("project_detail.html", project=project, resume=RESUME)

@app.route("/articles")
def articles():
    return render_template("articles.html", articles=ARTICLES, resume=RESUME)

@app.route("/resume")
def resume():
    return render_template("resume.html", resume=RESUME)

@app.route("/api/projects")
def api_projects():
    return jsonify(PROJECTS)

if __name__ == "__main__":
    debug = os.environ.get("FLASK_ENV") == "development"
    app.run(debug=debug, host="0.0.0.0", port=5000)

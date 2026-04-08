from flask import Flask, render_template, request
import fitz
import re

app = Flask(__name__)

# Full skill database
skills_db = [
    # Programming Languages
    "python","java","c","c++","c#","javascript","typescript","go","ruby","php","rust","kotlin","swift",
    # Web Development
    "html","css","react","angular","vue","nodejs","express","flask","django","spring","spring boot",
    # Backend / API
    "rest api","graphql","microservices","api development","api integration",
    # Databases
    "sql","mysql","postgresql","mongodb","redis","oracle","sqlite","nosql",
    # Data Science / AI
    "machine learning","deep learning","data analysis","data science","pandas","numpy","scikit-learn","tensorflow","pytorch","nlp","computer vision",
    # Cloud
    "aws","azure","gcp","cloud computing","cloud architecture",
    # DevOps
    "docker","kubernetes","jenkins","ci cd","devops","terraform","ansible",
    # Tools
    "git","github","gitlab","jira","postman","linux","bash","shell scripting",
    # Mobile Development
    "android","ios","react native","flutter","xamarin",
    # Data Engineering
    "spark","hadoop","kafka","airflow","etl","data pipeline","big data",
    # Security
    "cybersecurity","penetration testing","network security","ethical hacking",
    # Testing
    "selenium","unit testing","automation testing","pytest","junit",
    # Soft tech skills
    "system design","distributed systems","agile","scrum"
]

def extract_skills(text):
    """Extract only skills that exist in skills_db from text."""
    text = text.lower()
    found_skills = set()
    for skill in skills_db:
        # match whole words or phrases
        if re.search(r'\b' + re.escape(skill.lower()) + r'\b', text):
            found_skills.add(skill)
    return found_skills

def analyze_resume(resume_text, job_desc):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_desc)

    matched = resume_skills.intersection(jd_skills)
    missing = jd_skills - resume_skills

    if len(jd_skills) == 0:
        score = 0
    else:
        score = int((len(matched) / len(jd_skills)) * 100)

    suggestions = []

    if missing:
        suggestions.append("Add missing skills like: " + ", ".join(list(missing)[:5]))

    if score < 70:
        suggestions.append("Improve resume with more relevant technical skills.")

    suggestions.append("Include project experience related to the job role.")

    return score, matched, missing, suggestions

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["resume"]
        jd = request.form["jobdesc"]

        pdf = fitz.open(stream=file.read(), filetype="pdf")

        resume_text = ""
        for page in pdf:
            resume_text += page.get_text()

        score, matched, missing, suggestions = analyze_resume(resume_text, jd)

        return render_template(
            "result.html",
            score=score,
            matched=list(matched),
            missing=list(missing),
            suggestions=suggestions
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
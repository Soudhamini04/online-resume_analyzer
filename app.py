from flask import Flask, render_template, request
from parser import extract_text
from analyzer import analyze_resume
from roles import job_roles

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", roles=job_roles.keys())

@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["resume"]
    selected_role = request.form["role"]

    text = extract_text(file)
    result = analyze_resume(text, selected_role)

    return render_template(
        "index.html",
        roles=job_roles.keys(),
        result=result
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
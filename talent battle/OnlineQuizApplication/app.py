from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


# Create database
def init_db():
    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            option_a TEXT NOT NULL,
            option_b TEXT NOT NULL,
            option_c TEXT NOT NULL,
            option_d TEXT NOT NULL,
            answer TEXT NOT NULL
        )
    """)

    # Check whether questions already exist
    cursor.execute("SELECT COUNT(*) FROM questions")
    count = cursor.fetchone()[0]

    if count == 0:
        questions = [
            (
                "What is the full form of CPU?",
                "Central Processing Unit",
                "Central Program Unit",
                "Computer Processing Unit",
                "Control Processing Unit",
                "A"
            ),
            (
                "Which language is used for web page structure?",
                "Python",
                "HTML",
                "Java",
                "C++",
                "B"
            ),
            (
                "Which database is lightweight and serverless?",
                "MySQL",
                "Oracle",
                "SQLite",
                "MongoDB",
                "C"
            ),
            (
                "Which keyword is used to define a function in Python?",
                "function",
                "define",
                "def",
                "fun",
                "C"
            ),
            (
                "What does HTTP stand for?",
                "Hyper Text Transfer Protocol",
                "High Transfer Text Protocol",
                "Hyper Transfer Text Program",
                "High Text Transfer Program",
                "A"
            )
        ]

        cursor.executemany("""
            INSERT INTO questions
            (question, option_a, option_b, option_c, option_d, answer)
            VALUES (?, ?, ?, ?, ?, ?)
        """, questions)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Quiz page
@app.route("/quiz")
def quiz():
    conn = sqlite3.connect("quiz.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM questions")

    questions = cursor.fetchall()

    conn.close()

    return render_template("quiz.html", questions=questions)


# Submit quiz
@app.route("/submit", methods=["POST"])
def submit():

    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM questions")
    questions = cursor.fetchall()

    score = 0

    for question in questions:
        question_id = str(question[0])
        correct_answer = question[6]

        user_answer = request.form.get("question_" + question_id)

        if user_answer == correct_answer:
            score += 1

    conn.close()

    total = len(questions)

    return render_template(
        "result.html",
        score=score,
        total=total
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
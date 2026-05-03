# # from flask import Flask, render_template_string, request, redirect, session
# # import json

# # app = Flask(__name__)
# # app.secret_key = "secret123"

# # # ---------------- QUESTIONS ----------------
# # questions = {
# #     "Geography": [
# #         {"question": "Capital of France?", "options": ["Paris", "Rome", "Berlin", "Madrid"], "correct": "Paris"},
# #         {"question": "Longest river?", "options": ["Nile", "Amazon", "Yangtze", "Mississippi"], "correct": "Nile"}
# #     ],
# #     "Math": [
# #         {"question": "2 + 2?", "options": ["3", "4", "5", "6"], "correct": "4"},
# #         {"question": "Square root of 16?", "options": ["2", "4", "8", "16"], "correct": "4"}
# #     ],
# #     "Physics": [
# #         {"question": "Unit of force?", "options": ["Newton", "Joule", "Volt", "Watt"], "correct": "Newton"}
# #     ],
# #     "Planets": [
# #         {"question": "Red planet?", "options": ["Earth", "Mars", "Venus", "Jupiter"], "correct": "Mars"}
# #     ]
# # }

# # # ---------------- LOGIN PAGE ----------------
# # login_html = """
# # <!DOCTYPE html>
# # <html>
# # <body style="font-family:Arial;background:#667eea;display:flex;justify-content:center;align-items:center;height:100vh;">
# # <form method="post" action="/login" style="background:white;padding:30px;border-radius:10px;">
# # <h2>Login</h2>
# # <input name="username" placeholder="Username" required><br><br>
# # <input type="password" name="password" placeholder="Password" required><br><br>
# # <button>Login</button>
# # </form>
# # </body>
# # </html>
# # """

# # # ---------------- TOPIC SELECTION ----------------
# # select_topic_html = """
# # <!DOCTYPE html>
# # <html>
# # <body style="font-family:Arial;background:#764ba2;color:white;">
# # <h2 style="text-align:center;">Select Topic & Background Color</h2>
# # <form method="post" action="/start_quiz" style="background:white;color:black;padding:20px;width:400px;margin:auto;border-radius:10px;">
# # {% for topic in topics %}
# # <label>
# # <input type="radio" name="topic" value="{{topic}}" required> {{topic}}
# # </label><br>
# # R <input type="range" name="r_{{topic}}" min="0" max="255" value="120">
# # G <input type="range" name="g_{{topic}}" min="0" max="255" value="120">
# # B <input type="range" name="b_{{topic}}" min="0" max="255" value="120">
# # <hr>
# # {% endfor %}
# # <button>Start Quiz</button>
# # </form>
# # </body>
# # </html>
# # """

# # # ---------------- QUIZ PAGE ----------------
# # quiz_html = """
# # <!DOCTYPE html>
# # <html>
# # <head>
# # <style>
# # body {
# #     background: rgb({{r}},{{g}},{{b}});
# #     font-family: Arial;
# #     display:flex;
# #     justify-content:center;
# #     align-items:center;
# #     height:100vh;
# # }
# # .box {
# #     background:white;
# #     padding:30px;
# #     border-radius:10px;
# #     width:400px;
# #     text-align:center;
# # }
# # .correct {
# #     color:green;
# #     animation: fade 0.5s;
# # }
# # @keyframes fade { from {opacity:0;} to {opacity:1;} }
# # </style>

# # <script>
# # let q = {{ questions|tojson }};
# # let i = 0;
# # let answers = [];
# # let time = 30;
# # let timer;

# # function show() {
# #     if (i >= q.length) {
# #         document.getElementById("ans").value = JSON.stringify(answers);
# #         document.getElementById("f").submit();
# #         return;
# #     }
# #     document.getElementById("q").innerHTML = "<h3>"+q[i].question+"</h3>" +
# #     q[i].options.map(o => `<label><input type='radio' name='a' value='${o}'> ${o}</label><br>`).join("");
# #     time = 30;
# #     document.getElementById("t").innerText = time;
# #     timer = setInterval(() => {
# #         time--;
# #         document.getElementById("t").innerText = time;
# #         if(time==0){ clearInterval(timer); next(); }
# #     },1000);
# # }

# # function next() {
# #     let s = document.querySelector("input[name=a]:checked");
# #     answers.push(s ? s.value : "");
# #     if (s && s.value == q[i].correct)
# #         document.getElementById("msg").innerText = "Correct!";
# #     setTimeout(() => { document.getElementById("msg").innerText=""; i++; show(); }, 800);
# # }

# # window.onload = show;
# # </script>
# # </head>

# # <body>
# # <div class="box">
# # <h2>{{topic}}</h2>
# # Time: <span id="t"></span>
# # <div id="q"></div>
# # <button onclick="clearInterval(timer);next()">Submit</button>
# # <div id="msg" class="correct"></div>
# # <form id="f" method="post" action="/submit">
# # <input type="hidden" name="answers" id="ans">
# # </form>
# # </div>
# # </body>
# # </html>
# # """

# # # ---------------- RESULT PAGE ----------------
# # result_html = """
# # <!DOCTYPE html>
# # <html>
# # <body style="font-family:Arial;background:#667eea;display:flex;justify-content:center;align-items:center;height:100vh;">
# # <div style="background:white;padding:30px;border-radius:10px;text-align:center;">
# # <h2>Quiz Finished 🎉</h2>
# # <h3>Score: {{score}} / {{total}}</h3>
# # <a href="/select">Try Again</a>
# # </div>
# # </body>
# # </html>
# # """

# # # ---------------- ROUTES ----------------
# # @app.route("/")
# # def home():
# #     return render_template_string(login_html)

# # @app.route("/login", methods=["POST"])
# # def login():
# #     session["user"] = request.form["username"]
# #     return redirect("/select")

# # @app.route("/select")
# # def select():
# #     return render_template_string(select_topic_html, topics=questions.keys())

# # @app.route("/start_quiz", methods=["POST"])
# # def start_quiz():
# #     topic = request.form["topic"]
# #     session["topic"] = topic
# #     r = request.form[f"r_{topic}"]
# #     g = request.form[f"g_{topic}"]
# #     b = request.form[f"b_{topic}"]
# #     return render_template_string(
# #         quiz_html,
# #         topic=topic,
# #         questions=questions[topic],
# #         r=r, g=g, b=b
# #     )

# # @app.route("/submit", methods=["POST"])
# # def submit():
# #     user_ans = json.loads(request.form["answers"])
# #     topic = session["topic"]
# #     score = sum(1 for a,q in zip(user_ans,questions[topic]) if a==q["correct"])
# #     return render_template_string(result_html, score=score, total=len(questions[topic]))

# # # ---------------- RUN ----------------
# # if __name__ == "__main__":
# #     app.run(debug=True)


#      ########. NEXT MODEL ########
# from flask import Flask, render_template_string, request, redirect, session
# import json, random

# app = Flask(__name__)
# app.secret_key = "secret123"

# # ---------------- AI QUESTION GENERATOR ----------------
# def generate_questions(topic, difficulty):
#     generated = []

#     if topic == "Math":
#         for _ in range(10):
#             a, b = random.randint(1, 10), random.randint(1, 10)
#             generated.append({
#                 "question": f"What is {a} + {b}?",
#                 "options": [str(a+b), str(a+b+1), str(a+b-1), str(a+b+2)],
#                 "correct": str(a+b)
#             })

#     if topic == "Geography":
#         caps = {"France":"Paris","Germany":"Berlin","India":"Delhi"}
#         for c in caps:
#             generated.append({
#                 "question": f"Capital of {c}?",
#                 "options": ["Paris","Berlin","Delhi","Rome"],
#                 "correct": caps[c]
#             })
#     return generated[:10]

# questions = {
#     "Math": {},
#     "Geography": {}
# }

# # ---------------- LOGIN PAGE ----------------
# login_html = """
# <!DOCTYPE html>
# <html>
# <body style="font-family:Arial;background:#667eea;height:100vh;display:flex;justify-content:center;align-items:center;">
# <form method="post" action="/login" style="background:white;padding:30px;border-radius:10px;width:300px;text-align:center;">
# <h2>Login</h2>

# <input type="text" name="username"
#  placeholder="Enter Number ID"
#  pattern="[0-9]+"
#  maxlength="10"
#  required><br><br>

# <input type="password" name="password" placeholder="Enter Password" required><br><br>

# <button>Login</button>

# <p style="margin-top:15px;">
# <a href="#">Create New Account</a>
# </p>

# <p style="font-size:13px;color:gray;">
# Welcome to our Quiz App 🎉
# </p>

# </form>
# </body>
# </html>
# """

# # ---------------- SELECT PAGE ----------------
# select_html = """
# <!DOCTYPE html>
# <html>
# <body style="font-family:Arial;background:#764ba2;color:white;">
# <form method="post" action="/start" style="background:white;color:black;width:300px;margin:100px auto;padding:20px;border-radius:10px;">
# <h3>Select Topic</h3>
# {% for t in topics %}
# <input type="radio" name="topic" value="{{t}}" required> {{t}}<br>
# {% endfor %}
# <br>
# <button>Start Quiz</button>
# </form>
# </body>
# </html>
# """

# # ---------------- QUIZ PAGE ----------------
# quiz_html = """
# <!DOCTYPE html>
# <html>
# <script>
# let q={{questions|tojson}};
# let i=0,ans=[];
# function show(){
#  if(i>=q.length){
#   document.getElementById("a").value=JSON.stringify(ans);
#   document.getElementById("f").submit(); return;
#  }
#  document.getElementById("q").innerHTML=
#  `<h3>${q[i].question}</h3>`+
#  q[i].options.map(o=>`<input type=radio name=x value="${o}">${o}<br>`).join("");
# }
# function next(){
#  let s=document.querySelector("input[name=x]:checked");
#  ans.push(s?s.value:"");
#  i++; show();
# }
# window.onload=show;
# </script>
# <body style="font-family:Arial;background:#5868b1;height:100vh;display:flex;justify-content:center;align-items:center;">
# <div style="background:white;padding:20px;border-radius:10px;width:300px;">
# <div id="q"></div>
# <button onclick="next()">Next</button>
# <form id="f" method="post" action="/submit">
# <input type="hidden" id="a" name="answers">
# </form>
# </div>
# </body>
# </html>
# """

# # ---------------- RESULT ----------------
# result_html = """
# <!DOCTYPE html>
# <html>
# <body style="font-family:Arial;background:#667eea;height:100vh;display:flex;justify-content:center;align-items:center;">
# <div style="background:white;padding:30px;border-radius:10px;">
# <h2>Quiz Finished 🎉</h2>
# <h3>Score: {{score}} / {{total}}</h3>
# </div>
# </body>
# </html>
# """

# # ---------------- ROUTES ----------------
# @app.route("/")
# def home():
#     return render_template_string(login_html)

# @app.route("/login", methods=["POST"])
# def login():
#     session["user"]=request.form["username"]
#     return redirect("/select")

# @app.route("/select")
# def select():
#     return render_template_string(select_html, topics=questions.keys())

# @app.route("/start", methods=["POST"])
# def start():
#     topic=request.form["topic"]
#     session["topic"]=topic
#     q=generate_questions(topic,"Simple")
#     session["q"]=q
#     return render_template_string(quiz_html, questions=q)

# @app.route("/submit", methods=["POST"])
# def submit():
#     user=json.loads(request.form["answers"])
#     q=session["q"]
#     score=sum(1 for a,x in zip(user,q) if a==x["correct"])
#     return render_template_string(result_html, score=score, total=len(q))

# # ---------------- RUN ----------------
# if __name__ == "__main__":
#     app.run(debug=True)
   
from flask import Flask, render_template_string, request
import hashlib

app = Flask(__name__)

# ---------------- HTML TEMPLATE ----------------
html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Text to Hash Converter</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea, #764ba2);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            color: white;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
            width: 500px;
            text-align: center;
            animation: fadeIn 1s ease-in-out;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        h1 {
            margin-bottom: 20px;
            font-size: 24px;
        }
        textarea {
            width: 100%;
            height: 100px;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
            resize: none;
            font-size: 16px;
            margin-bottom: 20px;
        }
        button {
            width: 48%;
            padding: 12px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            transition: background 0.3s;
            margin: 1%;
        }
        button:hover {
            background: #5a6fd8;
        }
        .output {
            margin-top: 20px;
            padding: 10px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 5px;
            text-align: left;
        }
        pre {
            background: #f4f4f4;
            color: #333;
            padding: 10px;
            border-radius: 5px;
            overflow-x: auto;
            font-family: monospace;
        }
    </style>
    <script>
        function copyToClipboard(text) {
            navigator.clipboard.writeText(text).then(() => alert('Copied to clipboard!'));
        }
    </script>
</head>
<body>
    <div class="container">
        <h1>Text to Hash Converter</h1>
        <form method="post">
            <textarea name="text" placeholder="Enter your text here..." required>{{ current_text or '' }}</textarea>
            <button type="submit" name="action" value="hash">Convert to Hash</button>
            {% if hashed %}
            <button type="submit" name="action" value="hash_again">Hash Again</button>
            {% endif %}
        </form>
        {% if hashed %}
        <div class="output">
            <strong>Hashed Text (SHA-256):</strong><br>
            <pre><code>{{ hashed }}</code></pre>
            <button onclick="copyToClipboard('{{ hashed }}')">Copy Hash</button>
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    hashed = None
    current_text = ""
    if request.method == "POST":
        action = request.form.get("action")
        if action == "hash":
            text = request.form["text"]
            current_text = text
            hashed = hashlib.sha256(text.encode()).hexdigest()
        elif action == "hash_again" and "hashed" in request.form:
            # Hash the previous hash again
            previous_hash = request.form["hashed"]
            hashed = hashlib.sha256(previous_hash.encode()).hexdigest()
            current_text = previous_hash  # For display
    return render_template_string(html_template, hashed=hashed, current_text=current_text)

if __name__ == "__main__":
    app.run(debug=True)
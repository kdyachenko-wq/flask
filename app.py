from flask import Flask, render_template # Додали render_template

app = Flask(__name__)

@app.route("/")
def home():
       # Передаємо просту змінну в шаблон
       user = "Студент 1-го курсу"
       return render_template("index.html", username=user)

@app.route("/about")
def about():
      # Створюємо список на Python, який передамо в HTML
      tech_list = ["Git & GitHub", "Python", "Virtual Environments (venv)", "Flask Framework", "Jinja2 Templates"]
      return render_template("about.html", technologies=tech_list)

if __name__ == "__main__":
      app.run(debug=True)

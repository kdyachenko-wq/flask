# Додали імпорт 'request' до існуючих модулів
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", username="Студент 1-го курсу")

@app.route("/about")
def about():
    tech_list = ["Git", "Python", "venv", "Flask", "Jinja2", "HTTP Forms"]
    return render_template("about.html", technologies=tech_list)

# Новий маршрут для обробки форми. Дозволяємо і GET (просто відкрити), і POST (відправити дані)
@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        # Витягуємо дані з форми за атрибутами 'name'
        form_name = request.form.get("user_name")
        form_message = request.form.get("user_message")
        
        # Передаємо отримані дані в шаблон успіху
        return render_template("success.html", name=form_name, message=form_message)
    
    # Якщо користувач просто відкрив сторінку (метод GET) — показуємо порожню форму
    return render_template("feedback.html")

if __name__ == "__main__":
    app.run(debug=True)
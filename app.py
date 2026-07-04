import os
import subprocess
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    username = ""
    error = None
    
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        if username:
            try:
                # Запускаем скрипт из папки sherlock_project
                subprocess.run([
                    "python3", "sherlock", username, "--print-found", "--timeout", "5"
                ], cwd=os.path.dirname(__file__), check=True)
                
                filename = f"{username}.txt"
                if os.path.exists(filename):
                    with open(filename, "r", encoding="utf-8") as f:
                        for line in f:
                            line = line.strip()
                            if line.startswith("http"):
                                results.append(line)
                    os.remove(filename)
                else:
                    error = "Профилей не найдено."
            except Exception as e:
                error = f"Ошибка сканирования: {str(e)}"
                
    return render_template("index.html", results=results, username=username, error=error)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

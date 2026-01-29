from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    if request.method == "POST":
        text = request.form["text"]
        lang = request.form["language"]
        translated_text = GoogleTranslator(source='auto', target=lang).translate(text)

    return render_template("index.html", result=translated_text)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

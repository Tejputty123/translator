from flask import Flask, render_template, request, jsonify, send_file
from deep_translator import GoogleTranslator
from gtts import gTTS
import uuid
import os


app = Flask(__name__)


def translate_text(text, source, target):

    return GoogleTranslator(
        source="auto",
        target=target
    ).translate(text)



@app.route("/")
def home():

    return render_template("index.html")



@app.route("/translate", methods=["POST"])
def translate():

    try:

        data = request.json

        result = translate_text(
            data["text"],
            "auto",
            data["target"]
        )

        return jsonify({
            "translation": result
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        })

@app.route("/speech", methods=["POST"])
def speech():

    data = request.json

    text = data["text"]
    lang = data["language"]


    filename = f"audio/{uuid.uuid4()}.mp3"


    tts = gTTS(
        text=text,
        lang=lang
    )


    tts.save(filename)


    return send_file(
        filename,
        mimetype="audio/mp3"
    )

if __name__ == "__main__":

    app.run
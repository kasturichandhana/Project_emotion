from flask import Flask, render_template, request
import speech_recognition as sr
from textblob import TextBlob
import datetime
import os

app = Flask(__name__)

emotion_log = []

@app.route("/", methods=["GET", "POST"])
def index():
    sentiment = None
    text_output = None

    if request.method == "POST":
        audio_file = request.files["audio"]

        if audio_file:
            filename = "temp.wav"
            audio_file.save(filename)

            recognizer = sr.Recognizer()
            with sr.AudioFile(filename) as source:
                audio = recognizer.record(source)
                try:
                    text_output = recognizer.recognize_google(audio)

                    analysis = TextBlob(text_output)
                    polarity = analysis.sentiment.polarity

                    if polarity > 0:
                        sentiment = "Positive 😊"
                        emotion = "Positive"
                    elif polarity < 0:
                        sentiment = "Negative 😞"
                        emotion = "Negative"
                    else:
                        sentiment = "Neutral 😐"
                        emotion = "Neutral"

                    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
                    emotion_log.append({"time": timestamp, "emotion": emotion})

                except:
                    sentiment = "Could not recognize audio"

            os.remove(filename)

    return render_template(
        "index.html",
        sentiment=sentiment,
        text_output=text_output,
        emotion_log=emotion_log
    )

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
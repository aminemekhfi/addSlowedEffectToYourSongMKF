from flask import Flask, request, send_file
from flask_cors import CORS
from pydub import AudioSegment
import os

app = Flask(__name__)
CORS(app)  # autorise toutes les origines (localhost:5173 par ex.)

@app.route("/slowed", methods=["POST"])
def slowed():
    # Récupérer le fichier envoyé par Vue.js
    fichier = request.files["file"]
    input_path = "input.mp3"
    output_path = "slowed.wav"

    # Sauvegarder temporairement
    fichier.save(input_path)

    # Charger avec pydub
    audio = AudioSegment.from_file(input_path)

    # Appliquer effet slowed (90%)
    slowed = audio._spawn(audio.raw_data, overrides={
        "frame_rate": int(audio.frame_rate * 0.9)
    }).set_frame_rate(audio.frame_rate)

    # Exporter
    slowed.export(output_path, format="wav")

    # Renvoyer le fichier à l’utilisateur
    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)

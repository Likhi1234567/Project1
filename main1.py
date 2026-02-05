from flask import Flask, request, jsonify, render_template
from google import genai
from google.genai import types

client=genai.Client(api_key="AAIzaSyCCWUX3ibbnCgSPMwTCNlXPGHlgaw-9BB8")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    return client.models.generate_content(
         model="gemini-2.0-flash",
         contents=request.json["msg"]
).text
app.run(port=5001)
        
if __name__ == "_main_":
    app.run(debug=True,  port=5002)
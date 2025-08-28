from flask import Flask, request, render_template_string

app = Flask(__name__)

chat_page = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Unistyle Chatbot</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #f0f2f5;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      margin: 0;
    }
    .chat-container {
      width: 400px;
      max-width: 95%;
      height: 600px;
      background: white;
      border-radius: 15px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.2);
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }
    .chat-header {
      background: #4CAF50;
      color: white;
      padding: 15px;
      text-align: center;
      font-weight: bold;
    }
    .chat-messages {
      flex: 1;
      padding: 15px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
    }
    .message {
      max-width: 75%;
      margin-bottom: 10px;
      padding: 10px 14px;
      border-radius: 15px;
      line-height: 1.4;
    }
    .user {
      background: #DCF8C6;
      align-self: flex-end;
      border-bottom-right-radius: 0;
    }
    .bot {
      background: #e5e5ea;
      align-self: flex-start;
      border-bottom-left-radius: 0;
    }
    .chat-input {
      display: flex;
      border-top: 1px solid #ddd;
    }
    .chat-input input {
      flex: 1;
      border: none;
      padding: 12px;
      font-size: 14px;
    }
    .chat-input button {
      border: none;
      background: #4CAF50;
      color: white;
      padding: 12px 18px;
      cursor: pointer;
      font-weight: bold;
    }
    .chat-input button:hover {
      background: #45a049;
    }
  </style>
</head>
<body>
  <div class="chat-container">
    <div class="chat-header">💇‍♀️ Unistyle Klagenfurt</div>
    <div class="chat-messages">
      {% if verlauf %}
        {% for eintrag in verlauf %}
          <div class="message {{ eintrag['sender'] }}">{{ eintrag['text'] }}</div>
        {% endfor %}
      {% endif %}
    </div>
    <form method="post" class="chat-input">
      <input name="frage" placeholder="Nachricht eingeben..." autocomplete="off" />
      <button type="submit">➤</button>
    </form>
  </div>
</body>
</html>
"""

# Verlauf im Speicher halten
chat_history = []

@app.route("/", methods=["GET", "POST"])
def home():
    global chat_history
    if request.method == "POST":
        frage = request.form["frage"].lower()
        chat_history.append({"sender": "user", "text": frage})

        # Antworten
        if any(x in frage for x in ["hallo", "hi", "hey", "guten tag"]):
            antwort = "Hallo 👋 Willkommen bei Unistyle Klagenfurt! Wie kann ich dir helfen?"
        elif any(x in frage for x in ["öffnungszeiten", "wann offen", "wann habt ihr offen", "wann habt ihr auf", "wann geöffnet"]):
            antwort = (
                "Unsere Öffnungszeiten sind:\n"
                "- Montag: geschlossen\n"
                "- Dienstag – Freitag: 08:00 – 18:00 Uhr\n"
                "- Samstag: nach Vereinbarung\n"
                "- Sonntag: geschlossen"
            )
        elif any(x in frage for x in ["adresse", "wo seid ihr", "standort", "wo finde ich euch"]):
            antwort = "Unsere Adresse: Luegerstraße 29, 9020 Klagenfurt 📍"
        elif any(x in frage for x in ["telefon", "kontakt", "email", "nummer"]):
            antwort = "Du erreichst uns unter ☎️ +43 463 21767 oder per ✉️ hair@unistyle.at"
        elif any(x in frage for x in ["termin", "buchen", "reservieren", "appointment"]):
            antwort = "Termine kannst du direkt hier online buchen 👉 <a href='https://www.treatwell.at/ort/intercoiffure-unistyle/' target='_blank'>Treatwell Link</a>"
        elif any(x in frage for x in ["preis", "kosten", "schnitt", "farbe", "balayage", "highlights", "make-up"]):
            antwort = (
                "Hier unsere Preisliste ✂️:\n"
                "- Calligraphy Cut: 89–99 €\n"
                "- Cut & Style: 68–78 €\n"
                "- Best Finish Look: 31–52 €\n"
                "- Hair-up-do: 60 €\n"
                "- Coloration: ab 51 €\n"
                "- Highlights: ab 55 €\n"
                "- Balayage: ab 140 €\n"
                "- Fashion Lights: ab 98 €\n"
                "- Straight Therapy: ab 180 €\n"
                "- Curl Up Your Hair: 65–90 €\n"
                "- Man's Cut & Style: 48–66 €\n"
                "- Fresh Up Colour for Man: 22 €\n"
                "- Wellness fürs Haar: 12–49 €\n"
                "- Wimpern färben: 17 €\n"
                "- Augenbrauen färben: 11 €\n"
                "- Augenbrauen formen: 11 €\n"
                "- Visagisten-Make-up: ab 49 €, Abend-Make-up 90 €"
            )
        else:
            antwort = "Das habe ich leider nicht verstanden 🤔. Frag mich gerne nach Öffnungszeiten, Preisen oder Terminen 😊"

        chat_history.append({"sender": "bot", "text": antwort})

    return render_template_string(chat_page, verlauf=chat_history)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

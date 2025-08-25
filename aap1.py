from flask import Flask, render_template_string
import random

app = Flask(__name__)

quotes = [
    "Believe you can and you're halfway there.",
    "Your limitation—it’s only your imagination.",
    "Push yourself, because no one else is going to do it for you.",
    "Great things never come from comfort zones.",
    "Dream it. Wish it. Do it.",
    "Success doesn’t just find you. You have to go out and get it."
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Quote of the Day</title>
    <style>
        body { font-family: Arial; text-align: center; padding: 50px; background-color: #f0f0f0; }
        .quote { font-size: 24px; margin: 20px; }
        button { padding: 10px 20px; font-size: 16px; }
    </style>
</head>
<body>
    <h1>Quote of the Day</h1>
    <div class="quote">{{ quote }}</div>
    <form method="POST">
        <button type="submit">Show Another Quote</button>
    </form>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    quote = random.choice(quotes)
    return render_template_string(HTML_TEMPLATE, quote=quote)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)

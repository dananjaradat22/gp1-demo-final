from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Simple Addition Web App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 50px;
        }
        h1 {
            font-size: 34px;
            margin-bottom: 30px;
        }
        label {
            font-size: 18px;
            display: inline-block;
            width: 160px;
            margin-bottom: 15px;
        }
        input {
            width: 230px;
            height: 28px;
            font-size: 16px;
        }
        button {
            margin-top: 10px;
            width: 55px;
            height: 35px;
            font-size: 18px;
        }
        h2 {
            margin-top: 30px;
            font-size: 34px;
        }
    </style>
</head>
<body>
    <h1>Simple Addition Web App</h1>

    <form method="POST">
        <div>
            <label for="a">First number:</label>
            <input type="number" step="any" id="a" name="a" required>
        </div>

        <div>
            <label for="b">Second number:</label>
            <input type="number" step="any" id="b" name="b" required>
        </div>

        <button type="submit">Add</button>
    </form>

    {% if result is not none %}
        <h2>Result: {{ result }}</h2>
    {% endif %}
</body>
</html>
"""

def add_numbers(a, b):
    return a + b

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        a = float(request.form["a"])
        b = float(request.form["b"])
        result = add_numbers(a, b)
    return render_template_string(HTML_PAGE, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
    
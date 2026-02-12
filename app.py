from flask import Flask, render_template, request

app = Flask(__name__)

# Store calculation history (in-memory)
history = []

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = None

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        operation = request.form["operation"]

        if operation == "add":
            result = num1 + num2
            symbol = "+"
        elif operation == "sub":
            result = num1 - num2
            symbol = "-"
        elif operation == "mul":
            result = num1 * num2
            symbol = "*"
        elif operation == "div":
            if num2 == 0:
                result = "Error: Division by zero"
                symbol = "/"
            else:
                result = num1 / num2
                symbol = "/"

        history.append(f"{num1} {symbol} {num2} = {result}")

    return render_template("index.html", result=result, history=history)


@app.route("/clear")
def clear_history():
    history.clear()
    return render_template("index.html", history=history)


if __name__ == "__main__":
    app.run(debug=True)

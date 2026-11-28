from flask import Flask, render_template, render_template_string, request

app = Flask(__name__)
app.config["WORKSHOP_MESSAGE"] = "You found the Flask configuration!"

app.jinja_env.autoescape = lambda name: name is not None


@app.route("/", methods=["GET", "POST"])
def index():
    source = ""
    output = ""

    if request.method == "POST":
        source = request.form.get("template", "")
        mode = request.form.get("mode", "safe")

        try:
            if mode == "vulnerable":
                # Vulnerable implementation
                output = render_template_string(f"Hello {source}")

            elif mode == "safe":
                # Safe implementation
                output = render_template_string("Hello {{ name }}", name=source)

        except Exception as error:
            output = f"{type(error).__name__}: {error}"

    return render_template("index.html", source=source, output=output)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=1338, debug=False)
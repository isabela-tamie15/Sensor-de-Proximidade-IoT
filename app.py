from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    distancia = 100
    led_verde = False
    led_amarelo = False
    led_vermelho = False
    motor = False

    if request.method == "POST":
        distancia = int(request.form["distancia"])

        if distancia < 70:
            led_verde = True

        if distancia < 40:
            led_amarelo = True

        if distancia < 20:
            led_vermelho = True
            motor = True

    return render_template("index.html",
                           distancia=distancia,
                           led_verde=led_verde,
                           led_amarelo=led_amarelo,
                           led_vermelho=led_vermelho,
                           motor=motor)

if __name__ == "__main__":
    app.run(debug=True)

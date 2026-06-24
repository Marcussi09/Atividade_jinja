from flask import Flask, render_template

app = Flask(__name__)


@app.route("/ex1")
def ex1():
    return render_template("ex1.html", nome="Carlos")


@app.route("/ex2")
def ex2():
    return render_template("ex2.html", nome="Carlos", idade=22)


@app.route("/ex3")
def ex3():
    usuario = {"nome": "Ana", "email": "ana@email.com"}
    return render_template("ex3.html", usuario=usuario)


@app.route("/ex4")
def ex4():
    alunos = [
        {"nome": "Ana"},
        {"nome": "Bruno"},
        {"nome": "Carla"},
        {"nome": "Diego"},
    ]
    return render_template("ex4.html", alunos=alunos)


@app.route("/ex5")
def ex5():
    alunos = [
        {"nome": "Ana", "nota": 9.0},
        {"nome": "Bruno", "nota": 6.5},
        {"nome": "Carla", "nota": 7.0},
        {"nome": "Diego", "nota": 4.5},
    ]
    return render_template("ex5.html", alunos=alunos)


if __name__ == "__main__":
    app.run(debug=True)

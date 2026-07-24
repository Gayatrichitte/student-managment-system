from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def login():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/add")
def add():
    return render_template("add.html")

@app.route("/save", methods=["POST"])
def save():

    name = request.form["name"]
    standard = request.form["standard"]
    division = request.form["division"]
    roll = request.form["roll"]
    marks = request.form["marks"]

    with open("data/students.txt", "a") as file:
        file.write(f"{name},{standard},{division},{roll},{marks}\n")

    return f"""
    <h2>Student Added Successfully!</h2>

    <hr>

    <p><b>Name:</b> {name}</p>
    <p><b>Standard:</b> {standard}</p>
    <p><b>Division:</b> {division}</p>
    <p><b>Roll Number:</b> {roll}</p>
    <p><b>Marks:</b> {marks}</p>

    <br>

    <a href="/dashboard">Back to Dashboard</a>
    """

@app.route("/view")
def view():

    students = []

    with open("data/students.txt", "r") as file:

        for line in file:

            student = line.strip().split(",")

            if len(student) == 5:
                students.append(student)

    return render_template("view.html", students=students)

@app.route("/search", methods=["GET", "POST"])
def search():

    if request.method == "POST":

        roll = request.form["roll"]

        with open("data/students.txt", "r") as file:

            for line in file:

                student = line.strip().split(",")

                if len(student) == 5 and student[3] == roll:
                    return render_template(
                        "search.html",
                        student=student,
                        searched=True
                    )

        return render_template(
            "search.html",
            student=None,
            searched=True
        )

    return render_template(
        "search.html",
        student=None,
        searched=False
    )
@app.route("/update", methods=["GET", "POST"])
def update():

    if request.method == "POST":

        roll = request.form["roll"]
        name = request.form["name"]
        standard = request.form["standard"]
        division = request.form["division"]
        marks = request.form["marks"]

        students = []

        with open("data/students.txt", "r") as file:

            for line in file:

                student = line.strip().split(",")

                if len(student) == 5:

                    if student[3] == roll:
                        student = [name, standard, division, roll, marks]

                    students.append(student)

        with open("data/students.txt", "w") as file:

            for student in students:
                file.write(",".join(student) + "\n")

        return """
        <h2>Student Updated Successfully!</h2>

        <br>

        <a href="/dashboard">Back to Dashboard</a>
        """

    return render_template("update.html")

@app.route("/delete", methods=["GET", "POST"])
def delete():

    if request.method == "POST":

        roll = request.form["roll"]

        students = []

        with open("data/students.txt", "r") as file:

            for line in file:

                student = line.strip().split(",")

                if len(student) == 5:

                    if student[3] != roll:
                        students.append(student)

        with open("data/students.txt", "w") as file:

            for student in students:
                file.write(",".join(student) + "\n")

        return """
        <h2>Student Deleted Successfully!</h2>

        <br>

        <a href="/dashboard">Back to Dashboard</a>
        """

    return render_template("delete.html")


if __name__ == "__main__":
    app.run(debug=True)
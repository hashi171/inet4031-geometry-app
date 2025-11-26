# INET 4031 Intro to Systems
# 
# Project: Geometry Calculator Web App
#
# Sample Code for the Python Flask Web App Implementation of the Geometry Calculator
#
# Author: Joe Axberg
# Orig Date: 3/31/2022
# Mod Date: 12/30/2023
# Mod Date: 12/31/2024
#

from flask import Flask, request, render_template, redirect, url_for
import cylinder          # for cylinder.volume()
import sphere            # for sphere.volume()

app = Flask(__name__)

# ---------------- Home Page ----------------

@app.route("/", methods=["GET", "POST"])
def mainForm():
    if request.method == "POST":
        sphere_choice = request.form.get("sphere")
        cylinder_choice = request.form.get("cylinder")
        print("Selection was: ", sphere_choice, cylinder_choice)

        if sphere_choice == "on":
            print("User selected sphere")
            return redirect(url_for("sphereForm"))
        elif cylinder_choice == "on":
            print("User selected cylinder")
            return redirect(url_for("cylinderForm"))

    return render_template("index.html")

# ---------------- Cylinder Page ----------------

@app.route("/cylinder", methods=["GET", "POST"])
def cylinderForm():
    if request.method == "POST":
        radius = request.form.get("rad")
        height = request.form.get("hgt")
        vol = cylinder.volume(int(radius), int(height))
        return (
            "User entered: Radius "
            + str(radius)
            + " and Height: "
            + str(height)
            + ". <p>The Volume is: "
            + str(vol)
        )
    return render_template("cylinder.html")

# ---------------- Sphere Page ----------------

@app.route("/sphere", methods=["GET", "POST"])
def sphereForm():
    if request.method == "POST":
        radius = request.form.get("rad", "").strip()

        if radius == "":
            return """
                <h1>Sphere Volume Calculator</h1>
                <p style='color:red;'>Please enter a radius.</p>
                <form method="post">
                  Radius: <input type="text" name="rad">
                  <button type="submit">Calculate Volume</button>
                </form>
                <p><a href="/">Home</a></p>
            """

        try:
            r = float(radius)
        except ValueError:
            return """
                <h1>Sphere Volume Calculator</h1>
                <p style='color:red;'>Radius must be a number.</p>
                <form method="post">
                  Radius: <input type="text" name="rad">
                  <button type="submit">Calculate Volume</button>
                </form>
                <p><a href="/">Home</a></p>
            """

        vol = sphere.volume(r)
        return f"""
            <h1>Sphere Volume Calculator</h1>
            <p>Radius: {r}</p>
            <p>Volume: {vol}</p>
            <form method="post">
              Radius: <input type="text" name="rad">
              <button type="submit">Recalculate</button>
            </form>
            <p><a href="/">Home</a></p>
        """

    # GET request – first load
    return """
        <h1>Sphere Volume Calculator</h1>
        <form method="post">
          Radius: <input type="text" name="rad">
          <button type="submit">Calculate Volume</button>
        </form>
        <p><a href="/">Home</a></p>
    """


# --------------------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0")

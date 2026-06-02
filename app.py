from flask import Flask, render_template, request

app = Flask(__name__)

servers = [
    "SERVER 1",
    "SERVER 2",
    "SERVER 3"
]

counter = 0
total_pendaftar = 0

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard", methods=["POST"])
def dashboard():

    global counter
    global total_pendaftar

    nama = request.form.get("nama", "-")
    nim = request.form.get("nim", "-")
    email = request.form.get("email", "-")
    prodi = request.form.get("prodi", "-")

    server = servers[counter]

    counter = (counter + 1) % len(servers)

    total_pendaftar += 1

    return render_template(
        "dashboard.html",
        nama=nama,
        nim=nim,
        email=email,
        prodi=prodi,
        server=server,
        total=total_pendaftar
    )

if __name__ == "__main__":
    app.run(debug=True)
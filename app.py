import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
DB = "harcamalar.db"


def baglan():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def tablo_olustur():
    with baglan() as con:
        con.execute(
            """CREATE TABLE IF NOT EXISTS harcamalar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                aciklama TEXT NOT NULL,
                tutar REAL NOT NULL
            )"""
        )


@app.route("/", methods=["GET", "POST"])
def anasayfa():
    if request.method == "POST":
        aciklama = request.form["aciklama"]
        ham = request.form["tutar"].strip()
        if "," in ham:
            ham = ham.replace(".", "").replace(",", ".")
        try:
            tutar = float(ham)
        except ValueError:
            return redirect("/")
        with baglan() as con:
            con.execute(
                "INSERT INTO harcamalar (aciklama, tutar) VALUES (?, ?)",
                (aciklama, tutar),
            )
        return redirect("/")

    with baglan() as con:
        harcamalar = con.execute(
            "SELECT * FROM harcamalar ORDER BY id DESC"
        ).fetchall()
        toplam = con.execute(
            "SELECT COALESCE(SUM(tutar), 0) FROM harcamalar"
        ).fetchone()[0]
    return render_template("index.html", harcamalar=harcamalar, toplam=toplam)


@app.route("/sil/<int:id>", methods=["POST"])
def sil(id):
    with baglan() as con:
        con.execute("DELETE FROM harcamalar WHERE id = ?", (id,))
    return redirect("/")


tablo_olustur()

if __name__ == "__main__":
    app.run(debug=True)
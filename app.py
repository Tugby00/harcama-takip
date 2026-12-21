from flask import Flask, render_template, request, redirect

app = Flask(__name__)

harcamalar = []

@app.route("/", methods=["GET", "POST"])
def anasayfa():
    if request.method == "POST":
        aciklama = request.form["aciklama"]
        tutar = float(request.form["tutar"])
        harcamalar.append({"aciklama": aciklama, "tutar":tutar})
        return redirect("/")

    toplam = sum(h["tutar"] for h in harcamalar)
    return render_template("index.html", harcamalar=harcamalar, toplam=toplam)
if __name__ == "__main__":
    app.run(debug=True)
import os
from io import BytesIO

from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont, ImageOps, UnidentifiedImageError

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


@app.get("/")
def index():
    okolje = os.environ.get("APP_ENV", "Lokalno okolje")
    return render_template("index.html", okolje=okolje)


def narisi_besedilo(slika, besedilo, spodaj=False):
    if not besedilo:
        return

    risanje = ImageDraw.Draw(slika)
    velikost = max(10, min(slika.width // 12, slika.height // 6))
    rob = max(1, min(slika.size) // 30)
    obroba = max(1, velikost // 20)

    # Zmanjšujemo pisavo, dokler besedilo ne ustreza širini slike.
    while True:
        pisava = ImageFont.load_default(size=velikost)
        okvir = risanje.textbbox(
            (0, 0), besedilo, font=pisava, stroke_width=obroba
        )
        sirina = okvir[2] - okvir[0]

        if sirina <= slika.width - 2 * rob or velikost == 1:
            break

        velikost -= 1

    visina = okvir[3] - okvir[1]
    x = (slika.width - sirina) / 2 - okvir[0]
    y = rob - okvir[1]

    if spodaj:
        y = slika.height - rob - visina - okvir[1]

    risanje.text(
        (x, y),
        besedilo,
        font=pisava,
        fill="white",
        stroke_width=obroba,
        stroke_fill="black",
    )


@app.post("/generate")
def generate():
    datoteka = request.files.get("image")

    if datoteka is None or not datoteka.filename:
        return "Izberi sliko.", 400

    zgoraj = request.form.get("top_text", "").strip()
    spodaj = request.form.get("bottom_text", "").strip()

    if len(zgoraj) > 120 or len(spodaj) > 120:
        return "Vsako besedilo lahko vsebuje največ 120 znakov.", 400

    try:
        with Image.open(datoteka.stream) as izvirnik:
            slika = ImageOps.exif_transpose(izvirnik).convert("RGB")
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        return "Datoteke ni mogoče prebrati kot sliko.", 400

    if min(slika.size) < 100:
        return "Slika mora biti široka in visoka vsaj 100 pik.", 400

    slika.thumbnail((1600, 1600))

    narisi_besedilo(slika, zgoraj)
    narisi_besedilo(slika, spodaj, spodaj=True)

    rezultat = BytesIO()
    slika.save(rezultat, format="PNG")
    rezultat.seek(0)

    return send_file(
        rezultat,
        mimetype="image/png",
        download_name="meme.png",
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
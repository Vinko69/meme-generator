# Meme Generator

Spletna aplikacija v Pythonu, izdelana s Flaskom in Pillow.
Omogoča nalaganje slike, vnos zgornjega in spodnjega besedila
ter prikaz ustvarjenega mema v brskalniku.

## Zahteve

Nameščen in zagnan Docker.

## Gradnja slike

V terminalu odpri mapo projekta in izvedi:

```bash
docker build -t meme-generator .
```

## Zagon

```bash
docker run -p 5000:5000 meme-generator
```

V brskalniku odpri http://localhost:5000.

Izberi sliko JPG ali PNG, vnesi besedilo in klikni »Ustvari meme«.
Slika mora biti široka in visoka vsaj 100 pik.
Največja dovoljena velikost zahteve je 10 MB.

## Ustavitev

V terminalu, kjer teče kontejner, pritisni Ctrl+C.
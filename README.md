# Meme Generator

Spletna aplikacija za ustvarjanje lastnih memov, izdelana v Pythonu s pomočjo Flask in Pillow.

## Opis projekta

Meme Generator omogoča uporabniku, da naloži poljubno sliko, doda zgornje in spodnje besedilo ter ustvari meme. Končna slika se prikaže neposredno v spletnem brskalniku.

## Uporabljene tehnologije

- Python 3.12
- Flask
- Pillow
- HTML
- CSS
- Docker
- Docker Compose

## Struktura projekta

- `app.py` – glavna Python aplikacija
- `templates/index.html` – spletni obrazec
- `static/style.css` – oblikovanje spletne strani
- `requirements.txt` – potrebne Python knjižnice
- `Dockerfile` – navodila za izdelavo Docker image
- `docker-compose.yml` – konfiguracija Docker Compose

## Zagon aplikacije z Dockerjem

Izdelava Docker image:

```bash
docker build -t meme-generator .
```

Zagon aplikacije:

```bash
docker run -p 5000:5000 meme-generator
```

Aplikacija je dostopna na naslovu:

http://localhost:5000

## Zagon z Docker Compose

```bash
docker compose up
```

## Avtor

Jaka Ozvatic
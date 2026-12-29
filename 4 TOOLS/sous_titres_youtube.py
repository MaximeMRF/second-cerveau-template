#!/usr/bin/env python3
"""Récupère les sous-titres d'une vidéo YouTube dans un fichier texte horodaté.

    python3 "4 TOOLS/sous_titres_youtube.py" --installer      (une seule fois)
    python3 "4 TOOLS/sous_titres_youtube.py" "<lien YouTube>"

Sous Windows : `python` ou `py` au lieu de `python3`.

Le texte va dans le dossier temporaire du système, pas dans les notes.
Le module youtube-transcript-api est installé à part, dans ~/.second-cerveau/venv :
rien n'est ajouté au Python du système ni au dossier de notes.

Codes de sortie : 0 = réussi, 1 = échec, 3 = module à installer (--installer).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

# Console Windows : forcer l'UTF-8 pour les accents.
for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

VENV = Path.home() / ".second-cerveau" / "venv"
VENV_PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
MODULE = "youtube-transcript-api>=1.2,<2"


def install() -> int:
    try:
        subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)
        subprocess.run([str(VENV_PYTHON), "-m", "pip", "install", "--quiet", "--upgrade", MODULE], check=True)
    except (OSError, subprocess.CalledProcessError) as e:
        print(f"Installation impossible : {e}", file=sys.stderr)
        print("Sous Debian ou Ubuntu, il manque souvent le paquet python3-venv.", file=sys.stderr)
        return 1
    print("Installation terminée.")
    return 0


def video_id(link: str) -> str:
    link = link.strip()
    m = re.search(r"(?:[?&]v=|youtu\.be/|/(?:shorts|live|embed)/)([\w-]{11})(?![\w-])", link)
    if m:
        return m.group(1)
    if re.fullmatch(r"[\w-]{11}", link):
        return link
    raise ValueError("Ce n'est pas un lien vers une vidéo YouTube.")


def title_and_author(vid: str) -> tuple:
    page = urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}", safe="")
    try:
        with urllib.request.urlopen(f"https://www.youtube.com/oembed?url={page}&format=json", timeout=10) as r:
            data = json.load(r)
        return data["title"], data["author_name"]
    except (OSError, ValueError, KeyError):
        return "inconnu", "inconnu"


def timestamp(seconds: float) -> str:
    h, rest = divmod(int(seconds), 3600)
    m, s = divmod(rest, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Sous-titres d'une vidéo YouTube dans un fichier texte.")
    parser.add_argument("lien", nargs="?", help="lien ou identifiant de la vidéo")
    parser.add_argument("--langues", default="fr,en", help="langues préférées, dans l'ordre (défaut : fr,en)")
    parser.add_argument("--installer", action="store_true", help="installe le module nécessaire")
    args = parser.parse_args()

    if args.installer:
        return install()
    if not args.lien:
        parser.error("il manque le lien de la vidéo")

    try:
        from youtube_transcript_api import NoTranscriptFound, YouTubeTranscriptApi
    except ImportError:
        # Relancer avec le Python du venv, sauf si on y est déjà.
        if VENV_PYTHON.exists() and Path(sys.prefix).resolve() != VENV.resolve():
            return subprocess.run([str(VENV_PYTHON), str(Path(__file__).resolve()), *sys.argv[1:]]).returncode
        print("Module manquant : relancer ce script avec --installer (une seule fois).", file=sys.stderr)
        return 3

    try:
        vid = video_id(args.lien)
        available = YouTubeTranscriptApi().list(vid)
        try:
            chosen = available.find_transcript([x.strip() for x in args.langues.split(",") if x.strip()])
        except NoTranscriptFound:
            chosen = next(iter(available))  # à défaut, la première langue disponible
        lines = list(chosen.fetch())
        if not lines:
            raise ValueError("Les sous-titres de cette vidéo sont vides.")
    except Exception as e:  # vidéo privée, sans sous-titres, YouTube qui bloque, pas de réseau…
        print(f"Sous-titres non récupérés ({type(e).__name__}) : {e}", file=sys.stderr)
        return 1

    title, author = title_and_author(vid)
    kind = "automatiques" if chosen.is_generated else "écrits à la main"
    header = [
        f"Titre : {title}",
        f"Auteur : {author}",
        f"Durée : {timestamp(lines[-1].start + lines[-1].duration)}",
        f"Lien : https://www.youtube.com/watch?v={vid}",
        f"Sous-titres : {chosen.language_code}, {kind}",
    ]
    body = [f"[{timestamp(x.start)}] {' '.join(x.text.split())}" for x in lines]
    out = Path(tempfile.gettempdir()) / f"sous_titres_{vid}.txt"
    out.write_text("\n".join(header + [""] + body) + "\n", encoding="utf-8")
    print("\n".join(header + [f"Fichier : {out}"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

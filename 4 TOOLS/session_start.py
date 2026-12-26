#!/usr/bin/env python3
"""Contexte de début de session du Second Cerveau.

Affiche la date, PRIORITES.md et les rappels des rituels hebdomadaires.
Bibliothèque standard uniquement ; fonctionne sous Linux et Windows.

- Appelé automatiquement par les outils qui ont un hook de démarrage (ex. Claude Code).
- Sinon, l'agent l'exécute lui-même (voir AGENTS.md, « Début de Session »).
"""
import re
import sys
from datetime import date
from pathlib import Path

# Console Windows : forcer l'UTF-8 pour les emojis et les accents.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

ROOT = Path(__file__).resolve().parent.parent
TODAY = date.today()
RITUALS_AFTER_DAYS = 14  # pas de quiz ni de revue juste après l'onboarding
DATE_ROW = re.compile(r"^\| (\d{4}-\d{2}-\d{2})", re.MULTILINE)


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def first_name() -> str:
    m = re.search(r"\*\*Prénom :\*\*\s*(.+)", read(ROOT / "2 CAPS" / "Manifeste_Personnel.md"))
    return m.group(1).strip() if m and m.group(1).strip() else "l'utilisateur"


def rituals_open() -> bool:
    """Faux pendant les 14 jours qui suivent l'onboarding. Sans date lisible : vrai."""
    m = re.search(
        r"\*\*Onboarding fait le :\*\*\s*(\d{4}-\d{2}-\d{2})",
        read(ROOT / "2 CAPS" / "Manifeste_Personnel.md"),
    )
    try:
        return not m or (TODAY - date.fromisoformat(m.group(1))).days >= RITUALS_AFTER_DAYS
    except ValueError:
        return True


def last_entry(journal: Path):
    """Date de la première ligne du tableau (la plus récente), ou None."""
    m = DATE_ROW.search(read(journal))
    return date.fromisoformat(m.group(1)) if m else None


def ritual_due(journal: Path, propose_if_never_outside_weekend: bool):
    """Renvoie (dû, dernière date). Dû si pas fait cette semaine ISO
    et (on est le week-end ou le dernier date de 7 jours ou plus)."""
    weekend = TODAY.isoweekday() >= 6
    last = last_entry(journal)
    if last is None:
        return (weekend or propose_if_never_outside_weekend), None
    same_week = last.isocalendar()[:2] == TODAY.isocalendar()[:2]
    return (not same_week and (weekend or (TODAY - last).days >= 7)), last


def main() -> None:
    name = first_name()
    manifeste = ROOT / "2 CAPS" / "Manifeste_Personnel.md"
    out = [f"📅 Aujourd'hui : {TODAY.isoformat()}."]

    if not manifeste.exists():
        out.append(
            "🚀 Onboarding pas encore fait : le proposer (MODE 1 d'AGENTS.md, 3 questions, 5 min). "
            "L'utilisateur débute sûrement : le guider pas à pas, une question à la fois, sans jargon. "
            "S'il est reporté, le reproposer à la prochaine session."
        )

    prio = read(ROOT / "PRIORITES.md").strip()
    if not re.search(r"^\s*- \[ \]", prio, re.MULTILINE):
        out.append("Aucune tâche dans PRIORITES.md.")
    else:
        out.append(
            f"Rappelle à {name} les tâches ci-dessous, en signalant d'abord celles dont "
            "l'objectif ou la deadline est dépassé ou à moins de 7 jours.\n"
        )
        out.append(prio)

    journaux = ROOT / "5 RESSOURCES" / "00_Journaux"
    rituals = [
        ("🧠 Quiz hebdo", journaux / "Journal_Quiz_Hebdo.md", "4 TOOLS/Rituels/Quiz_Hebdo.md", True),
        ("🗂️ Revue hebdo", journaux / "Journal_Revue_Hebdo.md", "4 TOOLS/Rituels/Checklist_Revue_Hebdo.md", False),
    ]
    if manifeste.exists() and rituals_open():
        for label, journal, procedure, anytime in rituals:
            if not journal.exists():
                continue
            due, last = ritual_due(journal, anytime)
            if due:
                when = f"dernière fois le {last.isoformat()}" if last else "pas encore faite"
                out.append(f"\n{label} à proposer ({when}) : suivre {procedure} si {name} est d'accord.")

    print("\n".join(out))


if __name__ == "__main__":
    main()

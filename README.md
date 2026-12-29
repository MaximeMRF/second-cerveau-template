# Second Cerveau — Template

Un système de notes en Markdown piloté par un agent IA. Fonctionne avec **n'importe quel agent qui lit `AGENTS.md`**, sous **Linux et Windows**. Se lit aussi tel quel dans Obsidian.

## Démarrer
1. Lance ton agent dans ce dossier.
2. **Onboarding (5 min) :** dis « lance l'onboarding ». L'agent te pose 3 questions, une par une, puis te sort tes premières priorités. Rien à remplir ni à ranger toi-même.
3. Ensuite, jette tes idées brutes dans `0 INBOX/` et demande « trie l'inbox ». Pour une tâche importante : « ajoute X aux priorités ».

Pas à l'aise ? C'est prévu : l'agent te guide pas à pas. Si tu es perdu, dis-lui « je ne sais pas quoi faire ».

## Ce que fait l'agent
- **À chaque session :** rappelle `PRIORITES.md` (dates proches ou dépassées en premier).
- **Chaque projet** a une section « État actuel » : l'agent reprend où vous en étiez sans tout relire.
- **Le week-end, à partir de 2 semaines d'utilisation :** propose un **quiz** sur une de tes fiches (pour retenir) et une **revue** des projets (20-30 min).
- **Quand tu colles un lien YouTube :** te résume la vidéo, puis en fait une fiche rangée si tu veux (il faut Python et une vidéo avec sous-titres).
- **Quand une demande revient souvent :** propose d'en faire une procédure ou un script.

## Compatibilité
Les règles sont dans `AGENTS.md`, seul fichier à modifier. Les autres ne font qu'y renvoyer.

| Outil | Lecture des règles | Rappels de début de session |
|---|---|---|
| Claude Code | `CLAUDE.md` → `AGENTS.md` | Automatiques (hook dans `.claude/settings.json`) + commandes `/quiz-hebdo`, `/revue-hebdo`, `/video-en-note` |
| Gemini CLI | `GEMINI.md` → `AGENTS.md` | L'agent lance le script lui-même |
| Codex, GitHub Copilot, Cursor, Windsurf, opencode… | `AGENTS.md` directement | L'agent lance le script lui-même |

Les rappels viennent de `4 TOOLS/session_start.py` (Python 3.8+, bibliothèque standard). **Sous Windows**, installe Python depuis python.org ou `winget install Python.Python.3.12`. Sans Python, l'agent lit directement `PRIORITES.md` et les journaux : seuls les calculs de dates sont moins fiables.

## Structure
| Dossier | Contenu |
|---|---|
| `PRIORITES.md` | Ce qui reste à faire en priorité |
| `0 INBOX/` | Tout ce qui arrive, en vrac |
| `1 PROJECTS/` | Projets (objectif, état actuel, actions) + `00_Casquettes/` (tes responsabilités permanentes) |
| `2 CAPS/` | Connaissances synthétisées (capsules) + ton Manifeste |
| `3 GARDEN/` | Idées en cours de maturation |
| `4 TOOLS/` | Scripts, prompts, méthodes ; `Rituels/` = procédures de l'agent |
| `5 RESSOURCES/` | Références ; `00_Journaux/` = historique du quiz et de la revue |
| `6 ARCHIVE/` | Ce qui est terminé ou abandonné |

Les sous-dossiers thématiques sont créés par l'agent au fil de l'eau, selon tes sujets.

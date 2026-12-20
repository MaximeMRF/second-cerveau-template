# 🧠 Procédure du Quiz Hebdo (active recall)

> **But :** que les fiches du Second Cerveau ne meurent pas. Une séance courte (**2 questions**, 5 minutes) sur **une fiche**, une fois par semaine. Historique dans [[Journal_Quiz_Hebdo]].
>
> **Quand :** quand le script de session affiche « 🧠 Quiz hebdo à proposer », ou quand l'utilisateur dit « quiz », « teste-moi sur mes notes ».

## Étape 1 : Choisir la fiche
- Demander d'abord : **un sujet précis ou au hasard ?**
- **Vivier :** les fiches de `2 CAPS/` (tous les sous-dossiers) et les notes de lecture de `5 RESSOURCES/`. Exclure le Manifeste et les simples listes (à lire, à voir, comparatifs d'outils sans idée à retenir).
- Si une fiche tirée est obsolète, ne pas l'utiliser : proposer de l'archiver dans `6 ARCHIVE/`.
- Lire le journal, puis choisir dans cet ordre :
  1. une fiche marquée ❌ ou ⚠️ il y a **3 semaines ou plus** (rappel espacé) ;
  2. sinon une fiche **jamais testée**, d'un autre domaine que les 2 dernières séances ;
  3. sinon la fiche ✅ la plus ancienne.
- Tirer au hasard parmi les candidates. Annoncer seulement le domaine, pas le titre (sinon l'utilisateur relit la fiche en tête).
- Lire la fiche en entier avant d'écrire les questions.

## Étape 2 : Poser 2 questions, une par une
- **QCM** (4 options A–D) par défaut ; questions ouvertes seulement si l'utilisateur le demande.
- Questions de **compréhension**, pas de mémoire brute : un mécanisme (« pourquoi X marche ? »), une mise en situation, ou le lien entre deux idées de la fiche. Éviter les dates et chiffres isolés, sauf s'ils sont le cœur de la fiche.
- Si possible, relier la fiche à la vie de l'utilisateur (projets, métier, casquettes du Manifeste).
- Distracteurs plausibles (contresens fréquent, idée voisine, vrai en général mais faux ici). Varier la position de la bonne réponse, options de longueur comparable.
- Ne poser que ce que la fiche permet de trancher. Si la fiche est floue ou fausse, le signaler au débrief.

## Étape 3 : Débriefer après chaque réponse
1. Verdict ✅ / ❌.
2. Pourquoi la bonne réponse, en 2-3 lignes.
3. Les distracteurs, une ligne chacun.
4. Le lien de la fiche : `[[Nom_De_La_Fiche]]`.

## Étape 4 : Enregistrer
- Résultat : ✅ (2/2), ⚠️ (1/2), ❌ (0/2).
- Ajouter une ligne **en haut** du tableau du journal (juste sous l'en-tête), format exact :
  `| AAAA-MM-JJ | [[Nom_De_La_Fiche]] | Domaine | ⚠️ 1/2 | Notion à revoir en quelques mots |`
- Si une erreur révèle un vrai trou, proposer d'ajouter 1-2 lignes à la fiche (avec accord).
- Commit (et push si un remote existe).

## Pièges
- Une fiche, 2 questions : ne pas transformer le quiz en séance longue, sauf si l'utilisateur demande « encore une ».
- Si l'utilisateur conteste une correction : relire la fiche, reconnaître si la question était ambiguë, corriger le journal.

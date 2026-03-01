"""
engine.py — Moteur d'évaluation cognitive.

Gère :
  - L'affichage des questions une par une
  - L'application des limites de temps (signal.alarm, Linux/macOS)
  - La notation des réponses (objective et par mots-clés)
  - La règle d'arrêt (3 échecs consécutifs par sous-test)
  - La collecte des scores pour le rapport final
"""

import signal
import sys
import time
import os

from questions import ALL_SUBTESTS

# ──────────────────────────────────────────────
# Questions fictives pour le mode démonstration
# 1 question par sous-test — format identique au vrai test
# ──────────────────────────────────────────────

_DEMO_SUBTESTS = [
    # ── ST1 : Raisonnement Matriciel ───────────────────────────────────────
    {
        "id": 1,
        "nom": "Raisonnement Matriciel",
        "description": (
            "Chaque item présente une matrice 3×3 avec une case manquante.\n"
            "Identifiez la règle logique et sélectionnez le symbole manquant\n"
            "parmi les choix proposés (tapez A, B, C ou D)."
        ),
        "temps": 120,
        "chronometre": True,
        "type": "choix_multiple",
        "max_score": 1,
        "items": [
            {
                "figure": (
                    "  ■  |  □  |  ■  \n"
                    " ─────┼─────┼─────\n"
                    "  □  |  ■  |  □  \n"
                    " ─────┼─────┼─────\n"
                    "  ■  |  □  |  ?  "
                ),
                "question": "Quel symbole complète la matrice ?",
                "choix": ["A) ■", "B) □", "C) ▲", "D) ○"],
                "reponse": "A",
            }
        ],
    },
    # ── ST2 : Séquences Logiques Numériques ───────────────────────────────
    {
        "id": 2,
        "nom": "Séquences Logiques Numériques",
        "description": (
            "Trouvez le nombre qui suit logiquement la séquence.\n"
            "Entrez uniquement le nombre manquant."
        ),
        "temps": 60,
        "chronometre": True,
        "type": "numerique",
        "max_score": 1,
        "items": [
            {
                "question": "Quelle est la suite : 2, 4, 6, ?",
                "reponse": ["8"],
            }
        ],
    },
    # ── ST3 : Vocabulaire ─────────────────────────────────────────────────
    {
        "id": 3,
        "nom": "Vocabulaire",
        "description": (
            "Définissez chaque mot avec vos propres mots.\n"
            "Une réponse complète et précise vaut 2 points ;\n"
            "une réponse partielle vaut 1 point."
        ),
        "chronometre": False,
        "type": "texte_libre",
        "max_score": 2,
        "items": [
            {
                "question": "Que signifie le mot « pomme » ?",
                "keywords_2pts": ["fruit", "arbre", "rouge", "verte", "manger", "comestible"],
                "keywords_1pt": ["aliment", "nourriture", "plante", "vegetale"],
            }
        ],
    },
    # ── ST4 : Similitudes ─────────────────────────────────────────────────
    {
        "id": 4,
        "nom": "Similitudes",
        "description": (
            "Pour chaque paire de mots, expliquez en quoi ces deux éléments\n"
            "se ressemblent ou appartiennent à la même catégorie.\n"
            "Visez une réponse générale et conceptuelle."
        ),
        "chronometre": False,
        "type": "texte_libre",
        "max_score": 2,
        "items": [
            {
                "question": "En quoi un chat et un chien sont-ils similaires ?",
                "keywords_2pts": ["animal", "mammifere", "domestique", "compagnie"],
                "keywords_1pt": ["poils", "pattes", "quadrupede", "vivant", "bete"],
            }
        ],
    },
    # ── ST5 : Empan de Chiffres ───────────────────────────────────────────
    {
        "id": 5,
        "nom": "Mémoire de Travail — Empan de Chiffres",
        "description": (
            "Ce sous-test comporte 3 phases :\n"
            "  Phase A : Répétez les chiffres dans le MÊME ordre.\n"
            "  Phase B : Répétez les chiffres en ordre INVERSE.\n"
            "  Phase C : Répétez les chiffres en ordre CROISSANT (du plus petit au plus grand).\n"
            "Entrez les chiffres séparés par des espaces (ex. : 3 7 2)."
        ),
        "temps": 15,
        "chronometre": True,
        "type": "chiffres",
        "max_score": 3,
        "phases": [
            {
                "label": "Phase A — Ordre direct",
                "instruction": "Mémorisez, puis répétez les chiffres dans le MÊME ordre.",
                "series": [
                    {"chiffres": "1   2", "reponse": "1 2"},
                ],
            },
            {
                "label": "Phase B — Ordre inverse",
                "instruction": "Mémorisez, puis répétez les chiffres en ordre INVERSE (du dernier au premier).",
                "series": [
                    {"chiffres": "3   4", "reponse": "4 3"},
                ],
            },
            {
                "label": "Phase C — Ordre croissant",
                "instruction": "Mémorisez, puis répétez les chiffres en ordre CROISSANT (du plus petit au plus grand).",
                "series": [
                    {"chiffres": "5   2", "reponse": "2 5"},
                ],
            },
        ],
    },
    # ── ST6 : Arithmétique Mentale ────────────────────────────────────────
    {
        "id": 6,
        "nom": "Arithmétique Mentale",
        "description": (
            "Résolvez chaque problème de tête, sans papier ni calculatrice.\n"
            "Entrez uniquement le résultat numérique."
        ),
        "temps": 30,
        "chronometre": True,
        "type": "numerique",
        "max_score": 1,
        "items": [
            {
                "question": "Combien font 3 + 5 ?",
                "reponse": ["8"],
            }
        ],
    },
    # ── ST7 : Connaissances Générales ─────────────────────────────────────
    {
        "id": 7,
        "nom": "Connaissances Générales",
        "description": (
            "Répondez brièvement à chaque question de culture générale.\n"
            "Un ou deux mots suffisent."
        ),
        "chronometre": False,
        "type": "texte_court",
        "max_score": 1,
        "items": [
            {
                "question": "Quelle est la couleur du ciel par temps clair ?",
                "reponse": ["bleu", "bleue", "azur"],
            }
        ],
    },
    # ── ST8 : Compréhension Sociale et Jugement ───────────────────────────
    {
        "id": 8,
        "nom": "Compréhension Sociale et Jugement",
        "description": (
            "Lisez chaque situation et expliquez ce qu'il serait le plus\n"
            "approprié de faire ou pourquoi certaines règles existent."
        ),
        "chronometre": False,
        "type": "texte_libre",
        "max_score": 2,
        "items": [
            {
                "question": "Pourquoi faut-il s'arrêter à un feu rouge ?",
                "keywords_2pts": ["securite", "accident", "danger", "circulation", "loi", "regle"],
                "keywords_1pt": ["arreter", "prudence", "signal", "code", "proteger"],
            }
        ],
    },
    # ── ST9 : Codage Symbolique ───────────────────────────────────────────
    {
        "id": 9,
        "nom": "Vitesse de Traitement — Codage Symbolique",
        "description": (
            "Une clé d'association lettre → chiffre vous sera présentée.\n"
            "Décodez chaque série de lettres en chiffres correspondants.\n"
            "Entrez les chiffres séparés par des espaces (ex. : 1 2 3).\n"
            "La clé reste affichée pendant toute la durée de chaque série."
        ),
        "chronometre": True,
        "type": "codage",
        "max_score": 1,
        "cle": "  A=1   B=2   C=3",
        "cle_dict": {"A": "1", "B": "2", "C": "3"},
        "series": [
            {
                "label": "Série d'entraînement",
                "sequence": "A  B  C",
                "reponse": "1 2 3",
                "temps": 30,
            }
        ],
    },
    # ── ST10 : Raisonnement Spatial ───────────────────────────────────────
    {
        "id": 10,
        "nom": "Raisonnement Spatial — Rotation Mentale",
        "description": (
            "Chaque item présente une figure de référence et quatre figures\n"
            "candidates. Identifiez la figure candidate qui est une\n"
            "rotation (sans miroir) de la figure de référence."
        ),
        "temps": 60,
        "chronometre": True,
        "type": "choix_multiple",
        "max_score": 1,
        "items": [
            {
                "figure": (
                    "Référence : →\n"
                    "\n"
                    "A) →   B) ←   C) ↑   D) ↓"
                ),
                "question": "Quelle figure est identique à la référence (pas de miroir) ?",
                "choix": ["A) →", "B) ←", "C) ↑", "D) ↓"],
                "reponse": "A",
            }
        ],
    },
]

# ──────────────────────────────────────────────
# Gestion du délai d'expiration
# ──────────────────────────────────────────────

class TempsEcoule(Exception):
    """Levée quand le chronomètre expire."""


def _handler_alarme(signum, frame):
    raise TempsEcoule()


def entree_avec_timeout(invite: str, secondes: int):
    """
    Affiche l'invite, attend la saisie.
    Retourne (texte_saisi, a_expire).
    Si le délai expire, retourne (None, True).
    """
    signal.signal(signal.SIGALRM, _handler_alarme)
    signal.alarm(secondes)
    try:
        reponse = input(invite)
        signal.alarm(0)
        return reponse.strip(), False
    except TempsEcoule:
        print()
        return None, True
    except EOFError:
        signal.alarm(0)
        return None, True


def entree_sans_timeout(invite: str):
    """
    Saisie sans limite de temps.
    Utilisé pour les tests non chronométrés (Vocabulaire, Similitudes,
    Connaissances générales, Compréhension sociale) conformément au
    protocole WAIS-IV où ces sous-tests ne sont pas limités en temps.
    Retourne (texte_saisi, False).
    """
    try:
        reponse = input(invite)
        return reponse.strip(), False
    except EOFError:
        return None, True


# ──────────────────────────────────────────────
# Utilitaires d'affichage
# ──────────────────────────────────────────────

LARGEUR = 70


def ligne(car: str = "─", n: int = LARGEUR) -> str:
    return car * n


def titre_boite(texte: str) -> None:
    print()
    print("╔" + "═" * (LARGEUR - 2) + "╗")
    for ligne_texte in texte.strip().split("\n"):
        print("║  " + ligne_texte.ljust(LARGEUR - 4) + "  ║")
    print("╚" + "═" * (LARGEUR - 2) + "╝")
    print()


def section(texte: str) -> None:
    print()
    print("┌" + "─" * (LARGEUR - 2) + "┐")
    for ligne_texte in texte.strip().split("\n"):
        print("│  " + ligne_texte.ljust(LARGEUR - 4) + "  │")
    print("└" + "─" * (LARGEUR - 2) + "┘")
    print()


def afficher_chrono(secondes: int) -> None:
    print(f"  ⏱  Temps accordé : {secondes} seconde(s)")
    print()


def pause_breve() -> None:
    """Pause de 0,8 s pour laisser le temps de lire les transitions."""
    time.sleep(0.8)


# ──────────────────────────────────────────────
# Fonctions de notation
# ──────────────────────────────────────────────

def normaliser(texte: str) -> str:
    """Mise en minuscules, suppression des accents courants."""
    t = texte.lower().strip()
    remplacements = {
        "é": "e", "è": "e", "ê": "e", "ë": "e",
        "à": "a", "â": "a", "ä": "a",
        "ô": "o", "ö": "o",
        "ù": "u", "û": "u", "ü": "u",
        "î": "i", "ï": "i",
        "ç": "c",
    }
    for accent, base in remplacements.items():
        t = t.replace(accent, base)
    return t


def noter_choix_multiple(reponse: str, correcte: str) -> int:
    """Retourne 1 si la réponse (A/B/C/D) est correcte, sinon 0."""
    if reponse is None:
        return 0
    return 1 if reponse.strip().upper() == correcte.upper() else 0


def noter_numerique(reponse: str, acceptables: list) -> int:
    """Retourne 1 si la réponse correspond à l'une des valeurs acceptables."""
    if reponse is None:
        return 0
    rep = reponse.strip().replace(" ", "").replace(",", ".").lower()
    for valeur in acceptables:
        if rep == valeur.strip().replace(" ", "").replace(",", ".").lower():
            return 1
    return 0


def noter_texte_court(reponse: str, acceptables: list) -> int:
    """Retourne 1 si la réponse (normalisée) figure dans la liste des réponses correctes."""
    if reponse is None:
        return 0
    rep_norm = normaliser(reponse)
    for valeur in acceptables:
        if normaliser(valeur) in rep_norm or rep_norm in normaliser(valeur):
            return 1
    return 0


def noter_texte_libre(reponse: str, kw2: list, kw1: list) -> int:
    """
    Notation sur 0-2 points par mots-clés.
      2 pts : ≥ 2 mots-clés de la liste kw2 présents dans la réponse
      1 pt  : ≥ 1 mot-clé de kw2 OU ≥ 2 mots-clés de kw1
      0 pt  : aucun mot-clé reconnu
    """
    if reponse is None or not reponse.strip():
        return 0
    rep_norm = normaliser(reponse)
    score_2 = sum(1 for kw in kw2 if normaliser(kw) in rep_norm)
    score_1 = sum(1 for kw in kw1 if normaliser(kw) in rep_norm)
    if score_2 >= 2:
        return 2
    if score_2 >= 1 or score_1 >= 2:
        return 1
    return 0


def noter_chiffres(reponse: str, correcte: str) -> int:
    """Compare l'empan de chiffres en ignorant les espaces superflus."""
    if reponse is None:
        return 0
    rep = " ".join(reponse.strip().split())
    cor = " ".join(correcte.strip().split())
    return 1 if rep == cor else 0


def noter_codage(reponse: str, correcte: str) -> int:
    """Compare le décodage symbolique en ignorant les espaces."""
    if reponse is None:
        return 0
    rep = " ".join(reponse.strip().split())
    cor = " ".join(correcte.strip().split())
    return 1 if rep == cor else 0


# ──────────────────────────────────────────────
# Moteur principal
# ──────────────────────────────────────────────

class MoteurEvaluation:

    AVERTISSEMENT = (
        "⚠  AVERTISSEMENT\n"
        "\n"
        "Cette évaluation est une SIMULATION LUDIQUE ET ÉDUCATIVE.\n"
        "Elle ne remplace en aucun cas une évaluation neuropsychologique\n"
        "réalisée par un professionnel qualifié.\n"
        "Les scores générés sont des ESTIMATIONS APPROXIMATIVES et ne\n"
        "constituent pas un QI cliniquement valide.\n"
        "Pour une évaluation officielle, consultez un neuropsychologue."
    )

    def __init__(self, demo_mode: bool = False):
        self.demo_mode = demo_mode
        self.resultats = {}          # {id_test: {"score": int, "max": int, "temps_moyen": float}}
        self.temps_reponses = {}     # {id_test: [float, ...]}
        self.meta = {}               # {"age": int, "debut": float, "fin": float}

    # ─── Point d'entrée ────────────────────────

    def lancer(self):
        self._introduction()
        subtests = _DEMO_SUBTESTS if self.demo_mode else ALL_SUBTESTS
        for sous_test in subtests:
            self._executer_sous_test(sous_test)
        self._conclusion()

    # ─── Introduction ──────────────────────────

    def _introduction(self):
        os.system("clear || cls")
        if self.demo_mode:
            titre_boite(
                "SIMULATEUR D'ÉVALUATION COGNITIVE\n"
                "*** MODE DÉMONSTRATION — Questions fictives ***\n"
                "Ce mode permet de pratiquer l'exécution sans spoiler\n"
                "les vraies questions. Les résultats ne sont pas valides."
            )
        else:
            titre_boite(
                "SIMULATEUR D'ÉVALUATION COGNITIVE\n"
                "Version éducative — Administration en français"
            )
        print(self.AVERTISSEMENT)
        print()
        print(ligne())
        print()
        print("Bonjour et bienvenue.")
        print()
        print("Je suis votre évaluateur virtuel.")
        print("Cette session comprend 10 sous-tests couvrant différentes")
        print("facettes de vos capacités cognitives :\n")
        noms = [
            " 1. Raisonnement matriciel",
            " 2. Séquences logiques numériques",
            " 3. Vocabulaire",
            " 4. Similitudes",
            " 5. Mémoire de travail — Empan de chiffres",
            " 6. Arithmétique mentale",
            " 7. Connaissances générales",
            " 8. Compréhension sociale et jugement",
            " 9. Vitesse de traitement — Codage symbolique",
            "10. Raisonnement spatial — Rotation mentale",
        ]
        for nom in noms:
            print(f"  {nom}")
        print()
        print(ligne())
        print()
        print("RÈGLES D'ADMINISTRATION :")
        print("  • Une seule question à la fois.")
        print("  • Chaque question a un temps limite : répondez rapidement.")
        print("  • Aucun indice ne sera fourni pendant le test.")
        print("  • Après 3 échecs consécutifs dans un sous-test, on passe au suivant.")
        print("  • Le score final vous sera communiqué uniquement à la fin.")
        print()
        print(ligne())
        print()
        # Collecte de l'âge (nécessaire pour contextualiser Gs / vitesse de traitement)
        print()
        print("  Avant de commencer, une information importante :")
        print()
        age = None
        while age is None:
            try:
                s = input("  Votre âge (18–90 ans) : ").strip()
                a = int(s)
                if 18 <= a <= 90:
                    age = a
                else:
                    print("  Veuillez entrer un âge compris entre 18 et 90 ans.")
            except ValueError:
                print("  Veuillez entrer un nombre entier.")
        self.meta["age"] = age
        print()
        print(ligne())
        print()
        self.meta["debut"] = time.time()
        input("Appuyez sur ENTRÉE lorsque vous êtes prêt(e) à commencer... ")

    # ─── Exécution d'un sous-test ──────────────

    def _executer_sous_test(self, st: dict):
        sid = st["id"]
        stype = st["type"]

        self.temps_reponses[sid] = []

        os.system("clear || cls")
        section(
            f"SOUS-TEST {sid}/10 — {st['nom'].upper()}\n"
            f"\n"
            f"{st['description']}"
        )
        input("Appuyez sur ENTRÉE pour commencer... ")

        score = 0
        echecs_consecutifs = 0

        # ── SOUS-TEST 5 : traitement spécial par phases ──
        if stype == "chiffres":
            score = self._executer_empan(st)

        # ── SOUS-TEST 9 : traitement spécial codage ──
        elif stype == "codage":
            score = self._executer_codage(st)

        # ── Sous-tests à items classiques ──
        else:
            chrono = st.get("chronometre", True)
            items = st.get("items", [])
            for idx, item in enumerate(items, 1):
                if echecs_consecutifs >= 3:
                    print()
                    print("  [Règle d'arrêt : 3 échecs consécutifs — passage au sous-test suivant]")
                    pause_breve()
                    break

                temps = item.get("temps", st.get("temps", 30))
                resultat = self._poser_question(sid, idx, len(items), item, stype, temps, chrono)

                if resultat == 0:
                    echecs_consecutifs += 1
                else:
                    echecs_consecutifs = 0
                score += resultat

        self.resultats[sid] = {
            "nom": st["nom"],
            "score": score,
            "max": st["max_score"],
            "temps_moyen": (
                sum(self.temps_reponses[sid]) / len(self.temps_reponses[sid])
                if self.temps_reponses[sid] else 0.0
            ),
        }

        os.system("clear || cls")
        if sid < 10:
            print()
            print(f"  ✓  Sous-test {sid} terminé.")
            print()
            input(f"  Passons au sous-test {sid + 1}. Appuyez sur ENTRÉE lorsque vous êtes prêt(e)... ")

    # ─── Question standard ─────────────────────

    def _poser_question(self, sid: int, idx: int, total: int, item: dict,
                        stype: str, temps: int, chronometre: bool = True) -> int:
        os.system("clear || cls")
        print()
        print(f"  Sous-test {sid}  —  Question {idx}/{total}")
        print(f"  {ligne('─', 50)}")
        if chronometre:
            afficher_chrono(temps)
        else:
            print("  (Prenez tout le temps nécessaire pour répondre.)")
            print()

        # Affichage de la figure (matrices, spatial)
        if "figure" in item:
            print()
            for ligne_fig in item["figure"].split("\n"):
                print(f"    {ligne_fig}")
            print()

        # Affichage de la question
        for ligne_q in item["question"].split("\n"):
            print(f"  {ligne_q}")
        print()

        # Choix multiples
        if stype in ("choix_multiple",) and "choix" in item:
            for choix in item["choix"]:
                for sous_ligne in choix.split("\n"):
                    print(f"    {sous_ligne}")
            print()

        # Saisie — avec ou sans minuterie selon le type de test
        debut = time.time()
        if chronometre:
            invites = {
                "choix_multiple": "  Votre réponse (A/B/C/D) : ",
                "numerique":      "  Votre réponse (nombre) : ",
            }
            invite = invites.get(stype, "  Votre réponse : ")
            reponse, expire = entree_avec_timeout(invite, temps)
        else:
            invites = {
                "choix_multiple": "  Votre réponse (A/B/C/D) : ",
                "numerique":      "  Votre réponse (nombre) : ",
            }
            invite = invites.get(stype, "  Votre réponse : ")
            reponse, expire = entree_sans_timeout(invite)

        duree = time.time() - debut
        self.temps_reponses[sid].append(duree)

        if expire:
            print("  ⏰  Temps écoulé — item noté comme non répondu.")
            pause_breve()
            return 0

        print("  Noté. Question suivante.")
        pause_breve()

        # Notation selon le type
        if stype == "choix_multiple":
            return noter_choix_multiple(reponse, item["reponse"])
        elif stype == "numerique":
            return noter_numerique(reponse, item["reponse"])
        elif stype == "texte_court":
            return noter_texte_court(reponse, item["reponse"])
        elif stype == "texte_libre":
            pts = noter_texte_libre(reponse, item.get("keywords_2pts", []), item.get("keywords_1pt", []))
            return pts
        return 0

    # ─── Empan de chiffres (sous-test 5) ───────

    def _executer_empan(self, st: dict) -> int:
        score_total = 0
        for phase in st["phases"]:
            os.system("clear || cls")
            section(
                f"SOUS-TEST 5 — {st['nom'].upper()}\n"
                f"\n"
                f"{phase['label']}\n"
                f"\n"
                f"{phase['instruction']}"
            )
            input("  Appuyez sur ENTRÉE pour commencer cette phase... ")

            echecs_consecutifs = 0
            for idx, serie in enumerate(phase["series"], 1):
                if echecs_consecutifs >= 3:
                    print()
                    print("  [Règle d'arrêt : passage à la phase suivante]")
                    pause_breve()
                    break

                os.system("clear || cls")
                print()
                print(f"  {phase['label']}  —  Série {idx}/{len(phase['series'])}")
                print(f"  {ligne('─', 50)}")
                afficher_chrono(st["temps"])
                print()
                print(f"  Mémorisez la série :")
                print()
                print(f"     {serie['chiffres']}")
                print()
                print("  (Les chiffres disparaîtront dans 3 secondes...)")
                time.sleep(3)

                os.system("clear || cls")
                print()
                print(f"  {phase['label']}  —  Série {idx}/{len(phase['series'])}")
                print(f"  {ligne('─', 50)}")
                afficher_chrono(st["temps"])
                print()
                print(f"  {phase['instruction']}")
                print()

                debut = time.time()
                reponse, expire = entree_avec_timeout(
                    "  Votre réponse (chiffres séparés par des espaces) : ",
                    st["temps"],
                )
                duree = time.time() - debut
                self.temps_reponses[5].append(duree)

                if expire:
                    print("  ⏰  Temps écoulé.")
                    echecs_consecutifs += 1
                    pause_breve()
                    continue

                pts = noter_chiffres(reponse, serie["reponse"])
                if pts == 0:
                    echecs_consecutifs += 1
                else:
                    echecs_consecutifs = 0
                score_total += pts
                print("  Noté. Série suivante.")
                pause_breve()

        return score_total

    # ─── Codage symbolique (sous-test 9) ───────

    def _executer_codage(self, st: dict) -> int:
        score_total = 0
        os.system("clear || cls")
        section(
            f"SOUS-TEST 9 — {st['nom'].upper()}\n"
            f"\n"
            f"{st['description']}"
        )
        print(f"  CLÉ D'ASSOCIATION (mémorisez-la) :\n")
        print(f"     {st['cle']}")
        print()
        input("  Appuyez sur ENTRÉE pour commencer... ")

        for serie in st["series"]:
            os.system("clear || cls")
            print()
            print(f"  Sous-test 9 — {serie['label']}")
            print(f"  {ligne('─', 50)}")
            afficher_chrono(serie["temps"])
            print()
            print(f"  CLÉ :  {st['cle']}")
            print()
            print(f"  Décodez la séquence suivante :")
            print()
            print(f"     {serie['sequence']}")
            print()

            debut = time.time()
            reponse, expire = entree_avec_timeout(
                "  Votre réponse (chiffres séparés par des espaces) : ",
                serie["temps"],
            )
            duree = time.time() - debut
            self.temps_reponses[9].append(duree)

            if expire:
                print("  ⏰  Temps écoulé.")
                pause_breve()
                continue

            pts = noter_codage(reponse, serie["reponse"])
            score_total += pts
            print("  Noté. Série suivante.")
            pause_breve()

        return score_total

    # ─── Conclusion ────────────────────────────

    def _conclusion(self):
        self.meta["fin"] = time.time()
        self.meta["demo_mode"] = self.demo_mode
        os.system("clear || cls")
        print()
        print(ligne("═"))
        print()
        print("  L'évaluation est terminée. Merci pour votre participation.")
        print()
        print("  Calcul du rapport en cours...")
        print()
        time.sleep(1.5)

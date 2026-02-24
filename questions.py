"""
questions.py — Banque de questions pour les 10 sous-tests d'évaluation cognitive.
"""

# ─────────────────────────────────────────────
# SOUS-TEST 1 : Raisonnement Matriciel
# 10 items | 60 s | choix multiple (A-D)
# ─────────────────────────────────────────────
SOUS_TEST_1 = {
    "id": 1,
    "nom": "Raisonnement Matriciel",
    "description": (
        "Chaque item présente une matrice 3×3 avec une case manquante.\n"
        "Identifiez la règle logique et sélectionnez le symbole manquant\n"
        "parmi les choix proposés (tapez A, B, C ou D)."
    ),
    "temps": 120,          # Généreux — ce test mesure le raisonnement, pas la vitesse
    "chronometre": True,   # Raven's matrices : timed mais avec large marge
    "type": "choix_multiple",
    "max_score": 10,
    "items": [
        # Item 1 — Alternance en damier
        {
            "figure": (
                "  ●  |  ○  |  ●  \n"
                " ─────┼─────┼─────\n"
                "  ○  |  ●  |  ○  \n"
                " ─────┼─────┼─────\n"
                "  ●  |  ○  |  ?  "
            ),
            "question": "Quel symbole complète la matrice ?",
            "choix": ["A) ●", "B) ○", "C) ■", "D) □"],
            "reponse": "A",
        },
        # Item 2 — Comptage croissant par ligne
        {
            "figure": (
                "  ▲  |  ▲▲  | ▲▲▲ \n"
                " ─────┼──────┼──────\n"
                "  ■  |  ■■  | ■■■ \n"
                " ─────┼──────┼──────\n"
                "  ○  |  ○○  |  ?  "
            ),
            "question": "Quel groupe complète la matrice ?",
            "choix": ["A) ○", "B) ○○", "C) ○○○", "D) ○○○○"],
            "reponse": "C",
        },
        # Item 3 — Rotation de direction (90° sens horaire)
        {
            "figure": (
                "  →  |  ↓  |  ←  \n"
                " ─────┼─────┼─────\n"
                "  ↓  |  ←  |  ↑  \n"
                " ─────┼─────┼─────\n"
                "  ←  |  ↑  |  ?  "
            ),
            "question": "Quelle flèche complète la matrice ?",
            "choix": ["A) →", "B) ↓", "C) ←", "D) ↑"],
            "reponse": "A",
        },
        # Item 4 — Carré latin (3 symboles)
        {
            "figure": (
                "  ■  |  ▧  |  □  \n"
                " ─────┼─────┼─────\n"
                "  ▧  |  □  |  ■  \n"
                " ─────┼─────┼─────\n"
                "  □  |  ■  |  ?  "
            ),
            "question": "Quel symbole complète la matrice ?",
            "choix": ["A) ■", "B) ▧", "C) □", "D) ▪"],
            "reponse": "B",
        },
        # Item 5 — Latin square de comptage
        {
            "figure": (
                "  ●  | ●●  | ●●● \n"
                " ─────┼──────┼──────\n"
                " ●●  | ●●● |  ●  \n"
                " ─────┼──────┼──────\n"
                " ●●● |  ●  |  ?  "
            ),
            "question": "Quel groupe complète la matrice ?",
            "choix": ["A) ●", "B) ●●", "C) ●●●", "D) ●●●●"],
            "reponse": "B",
        },
        # Item 6 — Forme × Modificateur
        {
            "figure": (
                " ○+  | □+  | △+  \n"
                " ─────┼─────┼─────\n"
                " ○×  | □×  | △×  \n"
                " ─────┼─────┼─────\n"
                " ○-  | □-  |  ?  "
            ),
            "question": "Quel élément complète la matrice ?",
            "choix": ["A) ○-", "B) □-", "C) △-", "D) △×"],
            "reponse": "C",
        },
        # Item 7 — Carrés parfaits : cellule(i,j) = (i+j)²
        {
            "figure": (
                "   1   |   4   |   9   \n"
                " ───────┼───────┼───────\n"
                "   4   |   9   |  16   \n"
                " ───────┼───────┼───────\n"
                "   9   |  16   |   ?   "
            ),
            "question": "Quel nombre complète la matrice ?",
            "choix": ["A) 20", "B) 23", "C) 25", "D) 30"],
            "reponse": "C",
        },
        # Item 8 — Double règle : direction + quantité décroissante
        {
            "figure": (
                " →→→  | ↓↓↓  | ←←←  \n"
                " ──────┼──────┼──────\n"
                "  →→  |  ↓↓  |  ←←  \n"
                " ──────┼──────┼──────\n"
                "   →  |   ↓  |   ?  "
            ),
            "question": "Quel élément complète la matrice ?",
            "choix": ["A) ←←", "B) ←", "C) ↓", "D) →"],
            "reponse": "B",
        },
        # Item 9 — Séquence alternante de longueur croissante
        {
            "figure": (
                "  ●○   |  ●○●   | ●○●○  \n"
                " ───────┼────────┼────────\n"
                "  □▲   |  □▲□   | □▲□▲  \n"
                " ───────┼────────┼────────\n"
                "  ◆▽   |  ◆▽◆   |   ?   "
            ),
            "question": "Quel élément complète la matrice ?",
            "choix": ["A) ◆▽", "B) ◆▽◆", "C) ◆▽◆▽", "D) ▽◆▽◆"],
            "reponse": "C",
        },
        # Item 10 — Double carré latin (lettres ET chiffres)
        {
            "figure": (
                "  A1  |  B2  |  C3  \n"
                " ──────┼──────┼──────\n"
                "  B3  |  C1  |  A2  \n"
                " ──────┼──────┼──────\n"
                "  C2  |  A3  |   ?  "
            ),
            "question": (
                "Quel élément complète la matrice ?\n"
                "(Les lettres et les chiffres suivent chacun leur propre carré latin.)"
            ),
            "choix": ["A) A1", "B) B1", "C) B2", "D) C1"],
            "reponse": "B",
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 2 : Séquences Logiques Numériques
# 8 items | 45 s | réponse numérique
# ─────────────────────────────────────────────
SOUS_TEST_2 = {
    "id": 2,
    "nom": "Séquences Logiques Numériques",
    "description": (
        "Chaque item présente une suite de nombres avec un terme manquant.\n"
        "Trouvez la règle et entrez uniquement le nombre manquant."
    ),
    "temps": 60,
    "chronometre": True,   # Raisonnement quantitatif : délai raisonnable
    "type": "numerique",
    "max_score": 8,
    "items": [
        {
            "question": "2,  4,  6,  8,  ___",
            "reponse": ["10"],
        },
        {
            "question": "1,  2,  4,  8,  ___",
            "reponse": ["16"],
        },
        {
            "question": "1,  1,  2,  3,  5,  ___",
            "reponse": ["8"],
        },
        {
            "question": "100,  90,  81,  73,  66,  ___",
            "reponse": ["60"],
        },
        {
            "question": "2,  6,  12,  20,  30,  ___",
            "reponse": ["42"],
        },
        {
            "question": "3,  5,  8,  13,  21,  ___",
            "reponse": ["34"],
        },
        {
            "question": "1,  4,  9,  16,  25,  ___",
            "reponse": ["36"],
        },
        {
            "question": "1,  2,  6,  24,  120,  ___",
            "reponse": ["720"],
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 3 : Vocabulaire
# 12 items | 30 s | texte libre | 0-2 pts
# ─────────────────────────────────────────────
SOUS_TEST_3 = {
    "id": 3,
    "nom": "Vocabulaire",
    "description": (
        "Donnez la définition la plus précise et la plus complète possible\n"
        "du mot présenté. Vous avez 30 secondes par mot."
    ),
    "chronometre": False,  # WAIS-IV : Vocabulaire NON chronométré
    "type": "texte_libre",
    "max_score": 24,  # 12 items × 2 pts
    "items": [
        {
            "question": "Définissez le mot : TABLE",
            "keywords_2pts": ["meuble", "surface", "plateau", "repas", "pieds", "poser"],
            "keywords_1pt": ["objet", "plat", "manger", "bois", "cuisin"],
        },
        {
            "question": "Définissez le mot : COURAGEUX",
            "keywords_2pts": ["brave", "peur", "danger", "affronter", "audacieux"],
            "keywords_1pt": ["fort", "hardi", "intrépide", "vaillant", "téméraire"],
        },
        {
            "question": "Définissez le mot : RÉSIDENCE",
            "keywords_2pts": ["domicile", "habitation", "logement", "demeure", "habiter"],
            "keywords_1pt": ["maison", "lieu", "vivre", "appartement", "demeurer"],
        },
        {
            "question": "Définissez le mot : ANALOGIE",
            "keywords_2pts": ["ressemblance", "comparaison", "similitude", "rapport", "correspondance"],
            "keywords_1pt": ["lien", "relation", "semblable", "parallèle", "similaire"],
        },
        {
            "question": "Définissez le mot : PRAGMATIQUE",
            "keywords_2pts": ["pratique", "concret", "efficace", "utilitaire", "réel"],
            "keywords_1pt": ["réaliste", "action", "résultat", "fonctionnel", "applicabl"],
        },
        {
            "question": "Définissez le mot : DICHOTOMIE",
            "keywords_2pts": ["division", "deux", "opposés", "dualité", "partition"],
            "keywords_1pt": ["séparation", "distincts", "moitiés", "catégories", "binaire"],
        },
        {
            "question": "Définissez le mot : ALTRUISME",
            "keywords_2pts": ["autrui", "désintéressé", "générosité", "philanthropie", "don de soi"],
            "keywords_1pt": ["aider", "dévouement", "sacrifice", "partage", "bienveill"],
        },
        {
            "question": "Définissez le mot : ÉPHÉMÈRE",
            "keywords_2pts": ["passager", "temporaire", "fugace", "court", "transitoire"],
            "keywords_1pt": ["bref", "momentané", "fugitif", "provisoire", "fragile"],
        },
        {
            "question": "Définissez le mot : SYLLOGISME",
            "keywords_2pts": ["raisonnement", "déduction", "prémisses", "logique", "conclusion"],
            "keywords_1pt": ["argument", "déductif", "formelle", "proposition", "inférence"],
        },
        {
            "question": "Définissez le mot : HÉGÉMONIE",
            "keywords_2pts": ["domination", "suprématie", "pouvoir", "autorité", "prédominance"],
            "keywords_1pt": ["supériorité", "influence", "contrôle", "empire", "puissance"],
        },
        {
            "question": "Définissez le mot : AXIOME",
            "keywords_2pts": ["postulat", "évident", "vérité", "démonstration", "proposition"],
            "keywords_1pt": ["principe", "base", "fondamental", "admis", "indémontrable"],
        },
        {
            "question": "Définissez le mot : MÉTONYMIE",
            "keywords_2pts": ["figure", "style", "partie", "tout", "désignation"],
            "keywords_1pt": ["rhétorique", "substitution", "représentation", "symbole", "langage"],
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 4 : Similitudes
# 8 items | 30 s | texte libre | 0-2 pts
# ─────────────────────────────────────────────
SOUS_TEST_4 = {
    "id": 4,
    "nom": "Similitudes",
    "description": (
        "Pour chaque paire de concepts, expliquez en quoi ils se ressemblent.\n"
        "Cherchez la caractéristique commune la plus abstraite et précise."
    ),
    "chronometre": False,  # WAIS-IV : Similitudes NON chronométré
    "type": "texte_libre",
    "max_score": 16,  # 8 items × 2 pts
    "items": [
        {
            "question": "En quoi un CHIEN et un CHAT se ressemblent-ils ?",
            "keywords_2pts": ["animaux", "mammifères", "domestiques", "quadrupèdes", "vertébrés"],
            "keywords_1pt": ["poils", "pattes", "compagnie", "vivants", "apprivoisé"],
        },
        {
            "question": "En quoi un PIANO et une GUITARE se ressemblent-ils ?",
            "keywords_2pts": ["instruments", "musique", "sons", "cordes", "mélodies"],
            "keywords_1pt": ["jouer", "notes", "harmonie", "musical", "acoustique"],
        },
        {
            "question": "En quoi la COLÈRE et la JOIE se ressemblent-elles ?",
            "keywords_2pts": ["émotions", "sentiments", "états affectifs", "ressentis", "psychologiques"],
            "keywords_1pt": ["humeur", "éprouver", "intérieurs", "affects", "mentaux"],
        },
        {
            "question": "En quoi un DICTIONNAIRE et une ENCYCLOPÉDIE se ressemblent-ils ?",
            "keywords_2pts": ["référence", "connaissances", "informations", "livres", "savoirs"],
            "keywords_1pt": ["consulter", "définitions", "culture", "ouvrages", "documentation"],
        },
        {
            "question": "En quoi une MONTAGNE et un OCÉAN se ressemblent-ils ?",
            "keywords_2pts": ["nature", "géographie", "immenses", "étendus", "naturels"],
            "keywords_1pt": ["paysage", "grands", "planète", "reliefs", "environnement"],
        },
        {
            "question": "En quoi une SCULPTURE et un POÈME se ressemblent-ils ?",
            "keywords_2pts": ["arts", "créations", "expression", "oeuvres", "artistiques"],
            "keywords_1pt": ["créer", "beauté", "culture", "humain", "imaginaire"],
        },
        {
            "question": "En quoi la JUSTICE et la LIBERTÉ se ressemblent-elles ?",
            "keywords_2pts": ["valeurs", "droits", "fondamentaux", "démocratie", "principes"],
            "keywords_1pt": ["société", "humain", "lois", "moral", "universels"],
        },
        {
            "question": "En quoi le TEMPS et l'ESPACE se ressemblent-ils ?",
            "keywords_2pts": ["dimensions", "physique", "relatif", "concepts", "fondamentaux"],
            "keywords_1pt": ["infini", "univers", "mesurer", "abstraits", "réalité"],
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 5 : Mémoire de Travail — Empan de Chiffres
# 3 phases × 4 séries | 15 s | répétition exacte
# ─────────────────────────────────────────────
SOUS_TEST_5 = {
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
    "chronometre": True,   # WAIS-IV Digit Span : la limite de temps s'applique APRÈS présentation
    "type": "chiffres",
    "max_score": 12,  # 3 phases × 4 séries × 1 pt
    "phases": [
        {
            "label": "Phase A — Ordre direct",
            "instruction": "Mémorisez, puis répétez les chiffres dans le MÊME ordre.",
            "series": [
                {"chiffres": "3   7",           "reponse": "3 7"},
                {"chiffres": "5   2   9",        "reponse": "5 2 9"},
                {"chiffres": "8   1   4   7",    "reponse": "8 1 4 7"},
                {"chiffres": "3   6   2   9   4","reponse": "3 6 2 9 4"},
            ],
        },
        {
            "label": "Phase B — Ordre inverse",
            "instruction": "Mémorisez, puis répétez les chiffres en ordre INVERSE (du dernier au premier).",
            "series": [
                {"chiffres": "4   8",            "reponse": "8 4"},
                {"chiffres": "2   7   5",        "reponse": "5 7 2"},
                {"chiffres": "9   3   6   1",    "reponse": "1 6 3 9"},
                {"chiffres": "5   2   8   4   7","reponse": "7 4 8 2 5"},
            ],
        },
        {
            "label": "Phase C — Ordre croissant",
            "instruction": "Mémorisez, puis répétez les chiffres en ordre CROISSANT (du plus petit au plus grand).",
            "series": [
                {"chiffres": "3   1",            "reponse": "1 3"},
                {"chiffres": "7   2   5",        "reponse": "2 5 7"},
                {"chiffres": "4   9   2   6",    "reponse": "2 4 6 9"},
                {"chiffres": "8   3   6   1   7","reponse": "1 3 6 7 8"},
            ],
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 6 : Arithmétique Mentale
# 8 items | 30-60 s | réponse numérique
# ─────────────────────────────────────────────
SOUS_TEST_6 = {
    "id": 6,
    "nom": "Arithmétique Mentale",
    "description": (
        "Résolvez chaque problème de tête, sans papier ni calculatrice.\n"
        "Entrez uniquement le résultat numérique."
    ),
    "chronometre": True,   # WAIS-IV Arithmétique : 30–60 s par problème
    "type": "numerique",
    "max_score": 8,
    "items": [
        {"question": "15 + 27 = ?",            "reponse": ["42"],  "temps": 30},
        {"question": "56 − 18 = ?",            "reponse": ["38"],  "temps": 30},
        {"question": "8 × 7 = ?",              "reponse": ["56"],  "temps": 30},
        {"question": "144 ÷ 12 = ?",           "reponse": ["12"],  "temps": 30},
        {"question": "25 % de 160 = ?",        "reponse": ["40"],  "temps": 45},
        {
            "question": (
                "J'ai 3 boîtes contenant chacune 12 crayons.\n"
                "Je donne 17 crayons au total. Combien m'en reste-t-il ?"
            ),
            "reponse": ["19"],
            "temps": 45,
        },
        {
            "question": "Un article coûte 80 €, soldé de 35 %. Quel est le nouveau prix (en €) ?",
            "reponse": ["52"],
            "temps": 60,
        },
        {
            "question": "Les deux tiers de 90, divisés ensuite par 2, donnent ?",
            "reponse": ["30"],
            "temps": 60,
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 7 : Connaissances Générales
# 10 items | 20 s | texte court (réponse exacte)
# ─────────────────────────────────────────────
SOUS_TEST_7 = {
    "id": 7,
    "nom": "Connaissances Générales",
    "description": (
        "Répondez le plus précisément possible à chaque question\n"
        "de culture générale. Vous avez 20 secondes par question."
    ),
    "chronometre": False,  # WAIS-IV Information : NON chronométré
    "type": "texte_court",
    "max_score": 10,
    "items": [
        {
            "question": "Quelle est la capitale de l'Australie ?",
            "reponse": ["canberra"],
        },
        {
            "question": "Qui a peint la Joconde ?",
            "reponse": ["léonard de vinci", "leonard de vinci", "da vinci", "leonardo da vinci"],
        },
        {
            "question": "Combien le système solaire compte-t-il de planètes ?",
            "reponse": ["8", "huit"],
        },
        {
            "question": "Quel est le plus long fleuve du monde ?",
            "reponse": ["nil", "nile", "amazone", "amazon"],
        },
        {
            "question": "En quelle année l'Organisation des Nations Unies (ONU) a-t-elle été fondée ?",
            "reponse": ["1945"],
        },
        {
            "question": "Quel élément chimique a pour symbole chimique « Au » ?",
            "reponse": ["or", "aurum", "gold"],
        },
        {
            "question": "Qui a écrit « Les Misérables » ?",
            "reponse": ["victor hugo", "hugo"],
        },
        {
            "question": "Quelle est la formule chimique de l'eau ?",
            "reponse": ["h2o"],
        },
        {
            "question": "Quel est le plus grand désert du monde (en superficie totale) ?",
            "reponse": ["antarctique", "antarctica", "sahara"],
        },
        {
            "question": "Quel scientifique a formulé la théorie de la relativité générale ?",
            "reponse": ["einstein", "albert einstein"],
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 8 : Compréhension Sociale et Jugement
# 6 items | 45 s | texte libre | 0-2 pts
# ─────────────────────────────────────────────
SOUS_TEST_8 = {
    "id": 8,
    "nom": "Compréhension Sociale et Jugement",
    "description": (
        "Répondez aux questions sur des situations sociales ou des principes.\n"
        "Expliquez votre raisonnement de façon aussi complète que possible."
    ),
    "chronometre": False,  # WAIS-IV Compréhension : NON chronométré
    "type": "texte_libre",
    "max_score": 12,  # 6 items × 2 pts
    "items": [
        {
            "question": "Pourquoi les lois existent-elles dans une société ?",
            "keywords_2pts": ["règles", "protection", "ordre", "justice", "vivre ensemble"],
            "keywords_1pt": ["interdire", "punir", "sécurité", "droits", "normes"],
        },
        {
            "question": "Pourquoi est-il important de tenir ses promesses ?",
            "keywords_2pts": ["confiance", "fiabilité", "engagement", "parole", "respect"],
            "keywords_1pt": ["honnêteté", "intégrité", "relation", "croire", "décevoir"],
        },
        {
            "question": (
                "Si vous trouvez un portefeuille plein d'argent dans la rue,\n"
                "que devriez-vous faire et pourquoi ?"
            ),
            "keywords_2pts": ["remettre", "propriétaire", "police", "honnêteté", "restituer"],
            "keywords_1pt": ["signaler", "déposer", "valeurs", "moral", "droit"],
        },
        {
            "question": "Pourquoi les bibliothèques publiques existent-elles ?",
            "keywords_2pts": ["accès", "savoir", "gratuit", "partage", "culture", "connaissances"],
            "keywords_1pt": ["livres", "lecture", "éducation", "public", "égalité"],
        },
        {
            "question": "Que signifie, selon vous, être un bon citoyen ?",
            "keywords_2pts": ["responsabilités", "communauté", "participation", "droits", "devoirs"],
            "keywords_1pt": ["lois", "voter", "contribuer", "respecter", "engagé"],
        },
        {
            "question": "Pourquoi est-il important de préserver l'environnement ?",
            "keywords_2pts": ["planète", "avenir", "ressources", "générations", "écosystème"],
            "keywords_1pt": ["vie", "nature", "survie", "biodiversité", "climat"],
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 9 : Vitesse de Traitement — Codage Symbolique
# 3 séries | 45/60/90 s | décodage exact
# ─────────────────────────────────────────────
SOUS_TEST_9 = {
    "id": 9,
    "nom": "Vitesse de Traitement — Codage Symbolique",
    "description": (
        "Une clé d'association lettre → chiffre vous sera présentée.\n"
        "Décodez chaque série de lettres en chiffres correspondants.\n"
        "Entrez les chiffres séparés par des espaces (ex. : 4 7 1 9).\n"
        "La clé reste affichée pendant toute la durée de chaque série."
    ),
    "chronometre": True,   # WAIS-IV Codage : test de VITESSE, toujours chronométré
    "type": "codage",
    "max_score": 3,
    "cle": "  A=4   B=7   C=1   D=9   E=3   F=6   G=2   H=8   I=5",
    "cle_dict": {
        "A": "4", "B": "7", "C": "1", "D": "9",
        "E": "3", "F": "6", "G": "2", "H": "8", "I": "5",
    },
    "series": [
        {
            "label": "Série 1",
            "sequence": "A  B  C  D",
            "reponse": "4 7 1 9",
            "temps": 45,
        },
        {
            "label": "Série 2",
            "sequence": "E  F  G  H  A  B",
            "reponse": "3 6 2 8 4 7",
            "temps": 60,
        },
        {
            "label": "Série 3",
            "sequence": "G  E  I  B  C  A  D  F  H",
            "reponse": "2 3 5 7 1 4 9 6 8",
            "temps": 90,
        },
    ],
}

# ─────────────────────────────────────────────
# SOUS-TEST 10 : Raisonnement Spatial — Rotation Mentale
# 8 items | 45 s | choix multiple (A-D)
#
# Notation des grilles 3×3 :  '#' = cellule remplie, '.' = cellule vide
# Règle de rotation 90° horaire : (i,j) → (j, 2−i)
# ─────────────────────────────────────────────
SOUS_TEST_10 = {
    "id": 10,
    "nom": "Raisonnement Spatial — Rotation Mentale",
    "description": (
        "Chaque item présente une figure dans une grille 3×3 ('#' = rempli, '.' = vide).\n"
        "Identifiez parmi les 4 propositions celle qui représente\n"
        "la MÊME figure pivotée de 90° dans le sens des aiguilles d'une montre.\n"
        "(Tapez A, B, C ou D.)"
    ),
    "temps": 60,
    "chronometre": True,   # Rotation mentale : délai nécessaire mais raisonnable
    "type": "choix_multiple",
    "max_score": 8,
    "items": [
        # ── Item 1  (réponse : A) ──────────────────────────────
        # Original: L inversée  ##. / #.. / #..
        # 90° CW  = ### / ..# / ...   ← A (correct)
        # 90° CCW = ... / #.. / ###   ← B
        # 180°    = ..# / ..# / .##   ← C
        # Miroir  = .## / ..# / ..#   ← D
        {
            "figure": (
                "  # # .\n"
                "  # . .\n"
                "  # . ."
            ),
            "question": "Laquelle représente cette figure pivotée de 90° dans le sens horaire ?",
            "choix": [
                "A)  # # #\n    . . #\n    . . .",
                "B)  . . .\n    # . .\n    # # #",
                "C)  . . #\n    . . #\n    . # #",
                "D)  . # #\n    . . #\n    . . #",
            ],
            "reponse": "A",
        },
        # ── Item 2  (réponse : B) ──────────────────────────────
        # Original: crochet en J   ##. / .#. / .##
        # 90° CCW = ##. / ##. / #..   ← A
        # 90° CW  = ..# / ### / #..   ← B (correct)
        # 180°    = ##. / .#. / .##   (= original → ne pas utiliser)
        # Miroir  = .## / .#. / ##.   ← C  (réflexion horizontale ≠ rotation)
        # distractor D = original
        {
            "figure": (
                "  # # .\n"
                "  . # .\n"
                "  . # #"
            ),
            "question": "Laquelle représente cette figure pivotée de 90° dans le sens horaire ?",
            "choix": [
                "A)  # # .\n    # # .\n    # . .",
                "B)  . . #\n    # # #\n    # . .",
                "C)  . # #\n    . # .\n    # # .",
                "D)  # # .\n    . # .\n    . # #",
            ],
            "reponse": "B",
        },
        # ── Item 3  (réponse : C) ──────────────────────────────
        # Original: T pointant à droite  #.. / ##. / #..
        # 90° CCW = ... / .#. / ###   ← A
        # 180°    = ..# / .## / ..#   ← B
        # 90° CW  = ### / .#. / ...   ← C (correct)
        # Original (distractor)       ← D
        {
            "figure": (
                "  # . .\n"
                "  # # .\n"
                "  # . ."
            ),
            "question": "Laquelle représente cette figure pivotée de 90° dans le sens horaire ?",
            "choix": [
                "A)  . . .\n    . # .\n    # # #",
                "B)  . . #\n    . # #\n    . . #",
                "C)  # # #\n    . # .\n    . . .",
                "D)  # . .\n    # # .\n    # . .",
            ],
            "reponse": "C",
        },
        # ── Item 4  (réponse : D) ──────────────────────────────
        # Original: P-shape  ##. / ##. / #..
        # 90° CCW = ... / ##. / ###   ← A
        # 180°    = ..# / .## / .##   ← B
        # 90° CCW (again) distractor  ← C (= 90° CW)
        # 90° CW  = ### / .## / ...   ← D (correct)
        {
            "figure": (
                "  # # .\n"
                "  # # .\n"
                "  # . ."
            ),
            "question": "Laquelle représente cette figure pivotée de 90° dans le sens horaire ?",
            "choix": [
                "A)  . . .\n    # # .\n    # # #",
                "B)  . . #\n    . # #\n    . # #",
                "C)  # . .\n    # . .\n    # # #",
                "D)  # # #\n    . # #\n    . . .",
            ],
            "reponse": "D",
        },
        # ── Item 5  (réponse : A) ──────────────────────────────
        # Original: U asymétrique   #.# / #.# / ##.
        # 90° CW  = ### / #.. / .##  ← A (correct)
        # 90° CCW = ##. / ..# / ###  ← B
        # 180°    = .## / #.# / #.#  ← C
        # Original (distractor)      ← D
        {
            "figure": (
                "  # . #\n"
                "  # . #\n"
                "  # # ."
            ),
            "question": "Laquelle représente cette figure pivotée de 90° dans le sens horaire ?",
            "choix": [
                "A)  # # #\n    # . .\n    . # #",
                "B)  # # .\n    . . #\n    # # #",
                "C)  . # #\n    # . #\n    # . #",
                "D)  # . #\n    # . #\n    # # .",
            ],
            "reponse": "A",
        },
        # ── Item 6  (réponse : B) ──────────────────────────────
        # Original: diagonale brisée  ##. / .## / ..#
        # 90° CCW = .## / ##. / #..   ← A
        # 90° CW  = ..# / .## / ##.   ← B (correct)
        # 180°    = #.. / ##. / .##   ← C
        # Original (distractor)       ← D
        {
            "figure": (
                "  # # .\n"
                "  . # #\n"
                "  . . #"
            ),
            "question": "Laquelle représente cette figure pivotée de 90° dans le sens horaire ?",
            "choix": [
                "A)  . # #\n    # # .\n    # . .",
                "B)  . . #\n    . # #\n    # # .",
                "C)  # . .\n    # # .\n    . # #",
                "D)  # # .\n    . # #\n    . . #",
            ],
            "reponse": "B",
        },
        # ── Item 7  (réponse : C) ──────────────────────────────
        # Original: Γ (Gamma)  ### / ..# / ..#
        # 90° CCW = ### / #.. / #..   ← A
        # 180°    = #.. / #.. / ###   ← B
        # 90° CW  = ..# / ..# / ###   ← C (correct)
        # Original (distractor)       ← D
        {
            "figure": (
                "  # # #\n"
                "  . . #\n"
                "  . . #"
            ),
            "question": "Laquelle représente cette figure pivotée de 90° dans le sens horaire ?",
            "choix": [
                "A)  # # #\n    # . .\n    # . .",
                "B)  # . .\n    # . .\n    # # #",
                "C)  . . #\n    . . #\n    # # #",
                "D)  # # #\n    . . #\n    . . #",
            ],
            "reponse": "C",
        },
        # ── Item 8  (réponse : D) ──────────────────────────────
        # Original: flèche/losange ouvert  .#. / ### / #.#
        # 90° CCW = .## / ##. / .##   ← A
        # 180°    = #.# / ### / .#.   ← B
        # 90° CCW (= A) → use distractor: original  ← C
        # 90° CW  = ##. / .## / ##.   ← D (correct)
        {
            "figure": (
                "  . # .\n"
                "  # # #\n"
                "  # . #"
            ),
            "question": "Laquelle représente cette figure pivotée de 90° dans le sens horaire ?",
            "choix": [
                "A)  . # #\n    # # .\n    . # #",
                "B)  # . #\n    # # #\n    . # .",
                "C)  . # .\n    # # #\n    # . #",
                "D)  # # .\n    . # #\n    # # .",
            ],
            "reponse": "D",
        },
    ],
}

# ─────────────────────────────────────────────
# Liste ordonnée de tous les sous-tests
# ─────────────────────────────────────────────
ALL_SUBTESTS = [
    SOUS_TEST_1,
    SOUS_TEST_2,
    SOUS_TEST_3,
    SOUS_TEST_4,
    SOUS_TEST_5,
    SOUS_TEST_6,
    SOUS_TEST_7,
    SOUS_TEST_8,
    SOUS_TEST_9,
    SOUS_TEST_10,
]

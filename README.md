# Simulateur d'Évaluation Cognitive

Simulation ludique et éducative d'une batterie de tests cognitifs inspirée des outils standardisés (WAIS-IV, Matrices de Raven). **Ce programme ne constitue pas un outil de diagnostic clinique.**

---

## Lancement

```bash
python main.py
```

**Prérequis :** Python 3.6+ sur Linux ou macOS (les minuteries utilisent `signal.alarm`).

---

## Structure des 10 sous-tests

| N° | Sous-test | Capacité mesurée | Temps/item |
|----|-----------|-----------------|------------|
| 1 | Raisonnement Matriciel | Intelligence fluide (Gf) | 60 s |
| 2 | Séquences Logiques Numériques | Gf — Raisonnement quantitatif | 45 s |
| 3 | Vocabulaire | Intelligence cristallisée (Gc) | 30 s |
| 4 | Similitudes | Gc — Raisonnement verbal abstrait | 30 s |
| 5 | Empan de Chiffres | Mémoire de travail (Gwm) | 15 s |
| 6 | Arithmétique Mentale | Gwm — Raisonnement quantitatif | 30-60 s |
| 7 | Connaissances Générales | Gc — Étendue des connaissances | 20 s |
| 8 | Compréhension Sociale | Raisonnement pratique | 45 s |
| 9 | Codage Symbolique | Vitesse de traitement (Gs) | 45-90 s |
| 10 | Rotation Mentale | Traitement visuospatial (Gv) | 45 s |

---

## Règles d'administration

- **Une question à la fois** — aucune présentation simultanée.
- **Chronomètre strict** — la réponse non fournie dans le délai est comptée comme un échec.
- **Aucun indice** — le programme ne révèle jamais si une réponse est correcte pendant le test.
- **Règle d'arrêt** — après 3 échecs consécutifs dans un même sous-test, on passe au suivant.
- **Notation silencieuse** — les scores ne sont affichés qu'à la fin.

---

## Rapport final

Le rapport comprend :

- Score brut par sous-test
- Scores regroupés par domaine cognitif (Gf, Gc, Gwm, Gs, Gv)
- Score global estimé sur une échelle indicative (μ = 100, σ = 15) avec intervalle de confiance
- Profil des forces et faiblesses relatives
- Commentaires qualitatifs sur les patterns observés

---

## Avertissement

> ⚠️ Cette évaluation est une **simulation ludique et éducative**. Elle ne remplace en aucun cas une évaluation neuropsychologique réalisée par un professionnel qualifié. Les scores générés sont des **estimations approximatives** qui ne constituent pas un QI cliniquement valide. Pour une évaluation officielle, consultez un neuropsychologue membre de votre ordre professionnel.

---

## Structure du projet

```
.
├── main.py         # Point d'entrée
├── questions.py    # Banque de questions (10 sous-tests)
├── engine.py       # Moteur d'évaluation (timer, scoring, flux)
├── report.py       # Génération du rapport final
└── README.md
```

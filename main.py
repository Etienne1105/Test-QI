#!/usr/bin/env python3
"""
main.py — Point d'entrée du Simulateur d'Évaluation Cognitive.

Utilisation :
    python main.py

Prérequis :
    Python 3.6+  (aucune dépendance externe)
    Système Unix/Linux/macOS  (signal.alarm requis pour les minuteries)
"""

import sys
import os
import argparse

# Vérification de la version Python
if sys.version_info < (3, 6):
    print("Erreur : Python 3.6 ou supérieur est requis.")
    sys.exit(1)

# Vérification de la plateforme (signal.alarm non disponible sur Windows)
if sys.platform.startswith("win"):
    print(
        "Avertissement : les minuteries par signal (signal.alarm) ne sont pas\n"
        "disponibles sur Windows. Les limites de temps ne seront pas appliquées.\n"
    )

from engine import MoteurEvaluation
from report import generer_rapport


def main():
    parser = argparse.ArgumentParser(description="Simulateur d'évaluation cognitive")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Mode démonstration : 1 question fictive par sous-test (sans spoiler)",
    )
    args = parser.parse_args()

    try:
        moteur = MoteurEvaluation(demo_mode=args.demo)
        moteur.lancer()
        generer_rapport(moteur.resultats, moteur.meta)
    except KeyboardInterrupt:
        print("\n\n  Évaluation interrompue par l'utilisateur.")
        sys.exit(0)


if __name__ == "__main__":
    main()

"""
report.py — Génération du rapport final d'évaluation cognitive.

Calcule les scores par domaine, estime un score global indicatif
et produit une analyse qualitative du profil.
"""

import os

# ──────────────────────────────────────────────
# Constantes
# ──────────────────────────────────────────────

LARGEUR = 72

DOMAINES = {
    "Gf — Intelligence fluide":            [1, 2],
    "Gc — Intelligence cristallisée":      [3, 4, 7],
    "Gwm — Mémoire de travail":            [5, 6],
    "Gs — Vitesse de traitement":          [9],
    "Gv — Traitement visuospatial":        [10],
    "Raisonnement pratique / social":      [8],
}

AVERTISSEMENT_FINAL = (
    "⚠  RAPPEL IMPORTANT\n"
    "\n"
    "Ce rapport est issu d'une SIMULATION ÉDUCATIVE, non d'une évaluation\n"
    "clinique standardisée. Le score estimé ne constitue pas un QI officiel.\n"
    "Les résultats peuvent être affectés par la fatigue, la compréhension\n"
    "des consignes et de nombreux autres facteurs contextuels.\n"
    "Pour une évaluation neuropsychologique officielle, consultez un\n"
    "professionnel agréé (neuropsychologue, psychologue clinicien)."
)


# ──────────────────────────────────────────────
# Utilitaires d'affichage
# ──────────────────────────────────────────────

def ligne(car: str = "─", n: int = LARGEUR) -> str:
    return car * n


def barre_progression(score: int, maximum: int, largeur: int = 30) -> str:
    """Barre de progression ASCII proportionnelle au score."""
    if maximum == 0:
        return "[" + "·" * largeur + "]  0 %"
    pct = score / maximum
    rempli = round(pct * largeur)
    vide = largeur - rempli
    return f"[{'█' * rempli}{'·' * vide}]  {pct * 100:.0f} %"


def niveau_verbal(pct: float) -> str:
    """Etiquette qualitative selon le pourcentage de réussite."""
    if pct >= 0.90:
        return "Très supérieur"
    elif pct >= 0.75:
        return "Supérieur"
    elif pct >= 0.60:
        return "Moyen supérieur"
    elif pct >= 0.45:
        return "Moyen"
    elif pct >= 0.30:
        return "Moyen inférieur"
    elif pct >= 0.15:
        return "Inférieur"
    else:
        return "Très inférieur"


# ──────────────────────────────────────────────
# Estimation du score global (échelle indicative)
# ──────────────────────────────────────────────

def estimer_score_global(resultats: dict) -> dict:
    """
    Calcule le pourcentage de réussite global, puis estime un score
    sur une échelle normalisée (μ = 100, σ = 15).

    La conversion est linéaire et purement indicative :
      pourcentage 0 %  → score estimé  55
      pourcentage 50 % → score estimé 100
      pourcentage 100% → score estimé 145
    """
    total_obtenu = sum(r["score"] for r in resultats.values())
    total_max = sum(r["max"] for r in resultats.values())

    if total_max == 0:
        return {"pct": 0, "score_estime": 100, "ic_bas": 88, "ic_haut": 112}

    pct = total_obtenu / total_max
    score_estime = round(55 + pct * 90)

    # Intervalle de confiance ±12 points (marge d'erreur de simulation)
    ic_bas = max(40, score_estime - 12)
    ic_haut = min(160, score_estime + 12)

    return {
        "pct": pct,
        "total_obtenu": total_obtenu,
        "total_max": total_max,
        "score_estime": score_estime,
        "ic_bas": ic_bas,
        "ic_haut": ic_haut,
    }


# ──────────────────────────────────────────────
# Commentaires qualitatifs
# ──────────────────────────────────────────────

def commentaires_qualitatifs(resultats: dict, scores_domaines: dict) -> list:
    """Génère des observations basées sur les patterns de scores."""
    commentaires = []

    # Profil des scores par domaine
    domaine_scores = {}
    for domaine, ids in DOMAINES.items():
        scores = [resultats[sid] for sid in ids if sid in resultats]
        if scores:
            pct = sum(s["score"] for s in scores) / sum(s["max"] for s in scores)
            domaine_scores[domaine] = pct

    if not domaine_scores:
        return ["Données insuffisantes pour générer des commentaires qualitatifs."]

    max_domaine = max(domaine_scores, key=domaine_scores.get)
    min_domaine = min(domaine_scores, key=domaine_scores.get)

    # Point fort
    commentaires.append(
        f"Point fort relatif : {max_domaine.split('—', 1)[-1].strip()} "
        f"({domaine_scores[max_domaine]*100:.0f} % de réussite)."
    )

    # Point faible
    if domaine_scores[min_domaine] < 0.5:
        commentaires.append(
            f"Point de vigilance : {min_domaine.split('—', 1)[-1].strip()} "
            f"({domaine_scores[min_domaine]*100:.0f} % de réussite). "
            "Cette dimension mérite une attention particulière."
        )

    # Temps de réponse
    temps_moyens = {
        sid: r["temps_moyen"]
        for sid, r in resultats.items()
        if r.get("temps_moyen", 0) > 0
    }
    if temps_moyens:
        sid_rapide = min(temps_moyens, key=temps_moyens.get)
        sid_lent = max(temps_moyens, key=temps_moyens.get)
        commentaires.append(
            f"Temps de réponse : plus rapide au sous-test {sid_rapide} "
            f"(moy. {temps_moyens[sid_rapide]:.1f} s), plus long au sous-test {sid_lent} "
            f"(moy. {temps_moyens[sid_lent]:.1f} s)."
        )

    # Profil verbal vs. non-verbal
    verbal_ids = [3, 4, 7, 8]
    non_verbal_ids = [1, 2, 10]
    v_scores = [resultats[i] for i in verbal_ids if i in resultats]
    nv_scores = [resultats[i] for i in non_verbal_ids if i in resultats]
    if v_scores and nv_scores:
        pct_v = sum(s["score"] for s in v_scores) / sum(s["max"] for s in v_scores)
        pct_nv = sum(s["score"] for s in nv_scores) / sum(s["max"] for s in nv_scores)
        diff = abs(pct_v - pct_nv)
        if diff > 0.20:
            if pct_v > pct_nv:
                commentaires.append(
                    f"Profil verbal > non-verbal (+{diff*100:.0f} pts). "
                    "L'intelligence cristallisée semble prédominer."
                )
            else:
                commentaires.append(
                    f"Profil non-verbal > verbal (+{diff*100:.0f} pts). "
                    "L'intelligence fluide et le raisonnement spatial semblent prédominer."
                )
        else:
            commentaires.append(
                "Profil verbal / non-verbal relativement équilibré."
            )

    # Mémoire de travail
    if 5 in resultats and 6 in resultats:
        pct_mem = (
            (resultats[5]["score"] + resultats[6]["score"])
            / (resultats[5]["max"] + resultats[6]["max"])
        )
        if pct_mem < 0.40:
            commentaires.append(
                "La mémoire de travail semble constituer un point de fragilité. "
                "Cela peut influencer les performances dans de nombreuses tâches cognitives."
            )
        elif pct_mem >= 0.75:
            commentaires.append(
                "La mémoire de travail apparaît comme une ressource solide."
            )

    return commentaires


# ──────────────────────────────────────────────
# Génération et affichage du rapport
# ──────────────────────────────────────────────

def generer_rapport(resultats: dict) -> None:
    """Affiche le rapport complet à l'écran."""
    os.system("clear || cls")

    # ─── En-tête ───────────────────────────────
    print()
    print("╔" + "═" * (LARGEUR - 2) + "╗")
    print("║" + "  RAPPORT D'ÉVALUATION COGNITIVE — RÉSULTATS FINAUX  ".center(LARGEUR - 2) + "║")
    print("╚" + "═" * (LARGEUR - 2) + "╝")
    print()

    # ─── Scores par sous-test ──────────────────
    print(ligne("─"))
    print("  SCORES PAR SOUS-TEST")
    print(ligne("─"))
    print()
    en_tete = f"  {'N°':<4}  {'Sous-test':<42}  {'Score':>8}  {'%':>6}"
    print(en_tete)
    print(f"  {'─'*4}  {'─'*42}  {'─'*8}  {'─'*6}")

    for sid in sorted(resultats.keys()):
        r = resultats[sid]
        pct = r["score"] / r["max"] * 100 if r["max"] else 0
        print(
            f"  {sid:<4}  {r['nom']:<42}  "
            f"{r['score']:>3}/{r['max']:<4}  {pct:>5.0f} %"
        )

    print()

    # ─── Scores par domaine ────────────────────
    print(ligne("─"))
    print("  SCORES PAR DOMAINE COGNITIF")
    print(ligne("─"))
    print()

    scores_domaines = {}
    for domaine, ids in DOMAINES.items():
        sous_resultats = [resultats[sid] for sid in ids if sid in resultats]
        if not sous_resultats:
            continue
        obtenu = sum(s["score"] for s in sous_resultats)
        maximum = sum(s["max"] for s in sous_resultats)
        pct = obtenu / maximum if maximum else 0
        scores_domaines[domaine] = pct

        label = domaine.ljust(45)
        barre = barre_progression(obtenu, maximum, 25)
        print(f"  {label}  {barre}")
        print(f"  {'':45}  Score : {obtenu}/{maximum} — {niveau_verbal(pct)}")
        print()

    # ─── Score global estimé ───────────────────
    print(ligne("─"))
    print("  SCORE GLOBAL ESTIMÉ (INDICATIF)")
    print(ligne("─"))
    print()

    global_data = estimer_score_global(resultats)
    pct_global = global_data["pct"]
    score_estime = global_data["score_estime"]
    ic_bas = global_data["ic_bas"]
    ic_haut = global_data["ic_haut"]
    total_obtenu = global_data.get("total_obtenu", 0)
    total_max = global_data.get("total_max", 0)

    print(f"  Score brut global  : {total_obtenu} / {total_max}  ({pct_global*100:.1f} %)")
    print()
    print(f"  Score estimé       : {score_estime}")
    print(f"  Intervalle de      : [{ic_bas} – {ic_haut}]")
    print(f"  confiance (±12 pts)")
    print()

    # Représentation visuelle de l'échelle
    echelle = list("40" + "·" * 10 + "55" + "·" * 12 + "70" + "·" * 12 +
                   "85" + "·" * 8 + "100" + "·" * 8 + "115" + "·" * 12 +
                   "130" + "·" * 10 + "145")
    print(f"  Niveau verbal : {niveau_verbal(pct_global)}")
    print()

    # ─── Profil forces / faiblesses ────────────
    if scores_domaines:
        print(ligne("─"))
        print("  PROFIL : FORCES ET FAIBLESSES RELATIVES")
        print(ligne("─"))
        print()
        tries = sorted(scores_domaines.items(), key=lambda x: x[1], reverse=True)

        print("  Forces relatives :")
        for domaine, pct in tries[:2]:
            print(f"    ▸ {domaine.split('—', 1)[-1].strip()} ({pct*100:.0f} %)")
        print()
        if len(tries) > 2:
            print("  Points de vigilance :")
            for domaine, pct in tries[-2:]:
                print(f"    ▸ {domaine.split('—', 1)[-1].strip()} ({pct*100:.0f} %)")
        print()

    # ─── Commentaires qualitatifs ──────────────
    print(ligne("─"))
    print("  COMMENTAIRES QUALITATIFS")
    print(ligne("─"))
    print()
    for obs in commentaires_qualitatifs(resultats, scores_domaines):
        # Retour à la ligne automatique à LARGEUR - 4 caractères
        mots = obs.split()
        ligne_courante = "  • "
        for mot in mots:
            if len(ligne_courante) + len(mot) + 1 > LARGEUR - 2:
                print(ligne_courante)
                ligne_courante = "    " + mot + " "
            else:
                ligne_courante += mot + " "
        if ligne_courante.strip():
            print(ligne_courante)
        print()

    # ─── Avertissement final ───────────────────
    print(ligne("═"))
    print()
    print(AVERTISSEMENT_FINAL)
    print()
    print(ligne("═"))
    print()

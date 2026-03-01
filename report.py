"""
report.py — Génération du rapport final d'évaluation cognitive.

Calcule les scores par domaine, estime un score global indicatif
et produit une analyse qualitative du profil.

Fondements scientifiques
─────────────────────────
• Modèle CHC (Cattell-Horn-Carroll) : Gf, Gc, Gwm, Gs, Gv
• Formule QI basée sur le z-score : IQ = 100 + z × 15  (μ=100, σ=15)
• Calibrage interne : performance moyenne attendue ≈ 58 %, σ ≈ 18 %
• Scores équilibrés par domaine (6 domaines à poids égal) pour éviter
  que Gc (50 items) ne domine sur Gs (3 items).
• Référence : Wechsler D. (2008). WAIS-IV Technical and Interpretive Manual.
              Carroll J.B. (1993). Human Cognitive Abilities.
"""

import os

# ──────────────────────────────────────────────
# Constantes
# ──────────────────────────────────────────────

LARGEUR = 72

# Paramètres de calibrage du modèle de scoring
# Basés sur la difficulté empirique des items de ce simulateur :
#   - Un adulte de capacité moyenne réussit environ 58 % des items
#   - L'écart-type inter-individuel est d'environ 18 %
MU_REF    = 0.58   # performance attendue pour QI = 100
SIGMA_REF = 0.18   # écart-type inter-individuel estimé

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
    Estime un score sur l'échelle normalisée (μ = 100, σ = 15).

    Méthode en deux étapes :
    1. Score équilibré par domaine : chaque domaine CHC (Gf, Gc, Gwm, Gs, Gv,
       Raisonnement social) contribue à égalité, indépendamment du nombre
       d'items — ce qui évite que Gc (50 items) écrase Gs (3 items).
    2. Conversion z-score → QI :
         z = (pct_équilibré − MU_REF) / SIGMA_REF
         QI_estimé = 100 + z × 15
       plafonné à [55 ; 145].

    Intervalle de confiance ±10 pts (erreur de mesure typique d'un test court).
    """
    total_obtenu = sum(r["score"] for r in resultats.values())
    total_max    = sum(r["max"]   for r in resultats.values())

    if total_max == 0:
        return {"pct": 0, "pct_brut": 0, "score_estime": 100,
                "ic_bas": 90, "ic_haut": 110,
                "total_obtenu": 0, "total_max": 0}

    # ── Étape 1 : moyenne équilibrée par domaine ──────────────────────────
    pcts_domaines = []
    for domain_ids in DOMAINES.values():
        scores = [resultats[sid] for sid in domain_ids if sid in resultats]
        if scores:
            pct_d = sum(s["score"] for s in scores) / sum(s["max"] for s in scores)
            pcts_domaines.append(pct_d)

    pct = sum(pcts_domaines) / len(pcts_domaines) if pcts_domaines else (total_obtenu / total_max)
    pct_brut = total_obtenu / total_max

    # ── Étape 2 : z-score → QI ───────────────────────────────────────────
    z = (pct - MU_REF) / SIGMA_REF
    score_estime = round(100 + z * 15)
    score_estime = max(55, min(145, score_estime))

    ic_bas  = max(40,  score_estime - 10)
    ic_haut = min(160, score_estime + 10)

    return {
        "pct":          pct,       # % équilibré (utilisé pour le QI)
        "pct_brut":     pct_brut,  # % brut (affiché en transparence)
        "total_obtenu": total_obtenu,
        "total_max":    total_max,
        "score_estime": score_estime,
        "ic_bas":       ic_bas,
        "ic_haut":      ic_haut,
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

def generer_rapport(resultats: dict, meta: dict = None) -> None:
    """
    Affiche le rapport complet à l'écran.

    Paramètres
    ----------
    resultats : dict  {id_sous_test → {"nom", "score", "max", "temps_moyen"}}
    meta      : dict  {"age": int, "debut": float, "fin": float}
    """
    if meta is None:
        meta = {}

    age   = meta.get("age")
    debut = meta.get("debut")
    fin   = meta.get("fin")
    duree = int(fin - debut) if (fin and debut) else None

    demo_mode = meta.get("demo_mode", False)

    os.system("clear || cls")

    # ─── En-tête ───────────────────────────────
    print()
    print("╔" + "═" * (LARGEUR - 2) + "╗")
    if demo_mode:
        print("║" + "  RAPPORT DE DÉMONSTRATION — RÉSULTATS NON VALIDES  ".center(LARGEUR - 2) + "║")
    else:
        print("║" + "  RAPPORT D'ÉVALUATION COGNITIVE — RÉSULTATS FINAUX  ".center(LARGEUR - 2) + "║")
    print("╚" + "═" * (LARGEUR - 2) + "╝")
    if demo_mode:
        print()
        print("  ⚠  SESSION D'ENTRAÎNEMENT : questions fictives, scores sans signification.")
    print()

    # ─── Informations de session ───────────────
    if age or duree:
        if age:
            print(f"  Âge déclaré        : {age} ans")
        if duree:
            m, s = divmod(duree, 60)
            print(f"  Durée totale       : {m} min {s:02d} s")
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

    global_data  = estimer_score_global(resultats)
    pct_equilibre = global_data["pct"]
    pct_brut      = global_data["pct_brut"]
    score_estime  = global_data["score_estime"]
    ic_bas        = global_data["ic_bas"]
    ic_haut       = global_data["ic_haut"]
    total_obtenu  = global_data.get("total_obtenu", 0)
    total_max     = global_data.get("total_max", 0)

    print(f"  Score brut         : {total_obtenu} / {total_max}  ({pct_brut*100:.1f} %)")
    print(f"  Score équilibré    : {pct_equilibre*100:.1f} %  (6 domaines à poids égal)")
    print()
    print(f"  Score estimé       : {score_estime}")
    print(f"  Intervalle         : [{ic_bas} – {ic_haut}]  (±10 pts, marge de mesure)")
    print()
    print(f"  Niveau descriptif  : {niveau_verbal(pct_equilibre)}")
    print()

    # Note sur l'âge et la vitesse de traitement
    if age and age >= 45:
        print(f"  Note : à {age} ans, la vitesse de traitement (Gs) décline naturellement")
        print(f"  (pic vers 25 ans). Ce simulateur ne corrige pas les normes par âge.")
        print(f"  Un neuropsychologue utiliserait des barèmes distincts par tranche d'âge.")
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

"""Contrôle l'arbre : sources, parents, photos, crédits. Rien à installer : python verifier_arbre.py [dossier]"""
import json
import pathlib
import re
import sys

R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
LIBRES = re.compile(r"^(CC BY(-SA)? \d|CC0|Public domain|FAL|Free Art|OGL|Copyrighted free use)", re.I)
CHAINE = r"""'(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*\""""
CHAMP = re.compile(rf"\s*(null|(?:[EF]\s*\+\s*)?(?:{CHAINE}))\s*(,|\]\s*[,\]]?\s*;?\s*$)")
fautes = []


def dire(qui, quoi):
    fautes.append(f"{qui} : {quoi}")


page = (R / "index.html").read_text(encoding="utf-8")
credits = (R / "CREDITS.md").read_text(encoding="utf-8")
photo = json.loads(re.search(r"^const PHOTO=(\{.*\});$", page, re.M).group(1))
rouges = re.findall(r"\['(\w+)'", re.search(r"^const A=(\[.*\]);$", page, re.M).group(1))

arbre = {}
for ligne in page.splitlines():
    if not re.match(r"\['\w+',", ligne):
        continue
    champs, i = [], 1
    while i < len(ligne) and (m := CHAMP.match(ligne, i)):
        brut = m.group(1)
        wiki = {"E": "https://en.wikipedia.org/wiki/", "F": "https://fr.wikipedia.org/wiki/"}.get(brut[0], "")
        champs.append(None if brut == "null" else wiki + brut[brut.index(brut[-1]) + 1:-1])
        i = m.end()
    if len(champs) != 7:
        dire(ligne[:40], f"{len(champs)} champs lus au lieu de 7")
        continue
    ident, parent, nom, date, texte, source, lien = champs
    if ident in arbre:
        dire(nom, f"identifiant « {ident} » déjà pris")
    arbre[ident] = (parent, nom, date, texte, source, lien)

racines = [i for i, n in arbre.items() if n[0] is None]
if len(racines) != 1:
    dire("arbre", f"une seule racine attendue, {len(racines)} trouvée(s)")

for ident, (parent, nom, date, texte, source, lien) in arbre.items():
    if parent is not None and parent not in arbre:
        dire(nom, f"parent « {parent} » introuvable")
        continue
    rang, p = 0, ident
    while arbre[p][0] in arbre and rang < 9:
        p, rang = arbre[p][0], rang + 1
    if rang > 5:
        dire(nom, "branche trop longue (5 étages au plus)")
    if lien not in ("d", "r"):
        dire(nom, "le lien doit être 'd' (dit par la source) ou 'r' (rapprochement)")
    if any("<" in (x or "") for x in (nom, date, texte)):
        dire(nom, "pas de code HTML dans une fiche")
    branche = parent in racines
    if not branche and not (source or "").startswith("https://"):
        dire(nom, "source manquante : une adresse https est demandée")
    if not branche and not texte:
        dire(nom, "texte manquant")
    if branche or ident in ("dirt", "techno"):
        continue
    image = R / "images" / "p" / f"{ident}.jpg"
    if not image.exists():
        dire(nom, f"image manquante : images/p/{ident}.jpg")
    elif image.stat().st_size > 300_000:
        dire(nom, "image trop lourde (300 Ko au plus)")
    if ident not in photo:
        dire(nom, "absente de PHOTO (auteur, licence, adresse)")
    elif len(photo[ident]) > 5 and photo[ident][5] == 2:
        if f"images/p/{ident}.jpg" not in credits:
            dire(nom, "schéma non cité dans CREDITS.md")
    else:
        auteur, licence, _, adresse = photo[ident][:4]
        if not auteur:
            dire(nom, "auteur de la photo manquant")
        if not LIBRES.match(licence):
            dire(nom, f"licence de photo non reconnue comme libre : « {licence} »")
        if not adresse.startswith("https://commons.wikimedia.org/"):
            dire(nom, "la photo doit venir de Wikimedia Commons")
        if not re.search(rf"^\| {re.escape(nom)}(?: \(.*?\)|, .*?)? \|", credits, re.M):
            dire(nom, "photo absente de CREDITS.md")

for r in rouges:
    if r not in arbre:
        dire("liens rouges", f"« {r} » introuvable")
for f in sorted((R / "images" / "p").glob("*")):
    if f.stem not in arbre:
        dire(f.name, "image sans fiche")

for f in fautes:
    print("-", f)
print(f"Arbre {'à corriger' if fautes else 'valide'} : {len(arbre)} pastilles, {len(rouges)} idées reprises, {len(fautes)} erreur(s)")
sys.exit(bool(fautes))

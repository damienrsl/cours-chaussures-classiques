# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from c1 import CH as A
from c2 import CH as B
from c3 import CH as C
D = {
 "titre": "Un soulier, ça se repose",
 "chapo": "Pourquoi une paire doit reposer, ce que cachent les montages, les cuirs, les semelles et les formes, comment les entretenir, et comment tenir trois paires toute l'année en achetant au Japon ou d'occasion. Prix de onze marques relevés le 30/11/2026.",
 "meta": "Cours · Chaussures, guides d'achat · 55 min",
 "hook": "Chez Weston, trois mocassins « 180 » coûtent 480 €, 820 € et 2 690 €. La différence commence sous le pied. Ce cours t'apprend à la lire, et à tenir une rotation de trois paires.",
 "img": "img/",
 "photo_une": {"src": "une.jpg", "cap": "Un mur de formes en bois à chaussures, de toutes tailles : chaque soulier classique se construit autour d'une forme. Photo : Wilfredor, CC0"},
 "chapitres": A + B + C,
 "credits_titre": "Sources : Loake, Horween, Crockett & Jones, Paraboot, J.M. Weston (Europe et Japon), Meermin, Regal Japon, Shoegazing, The Shoe Snob, Bespoke Unit, Gentleman's Gazette, Wikipédia (Goodyear welt, Blake stitch, cordovan, cuir, Vibram, Oxford, Derby, Chelsea boot, pointures, cirage), Que Choisir, DGCCRF, JNTO (détaxe), BCE (change) et Vinted (prix demandés). Faits, contradictions, incertains et liens : <a href=\"https://github.com/damienrsl/cours-chaussures-classiques/blob/main/recherche.md\">recherche.md</a>. <a href=\"https://damienrsl.github.io/cours-vetement/\">Tous les cours vêtement</a>. Photos Wikimedia Commons, libres de droits : les crédits sont sous chaque image.",
 "credits": []
}
out = pathlib.Path(__file__).parent.parent / "contenu.json"
out.write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8")
print("écrit", out, len(D["chapitres"]), "chapitres")

#!/usr/bin/env python3
"""Génère le site 3DLife dans ../site à partir de gabarits communs (en-tête, pied de page)."""
import os, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'site'
OUT.mkdir(exist_ok=True)

TEL, TEL_HREF = '06 51 43 73 76', 'tel:+33651437376'
LOGO = '<img src="logo.svg" alt="3DLife" width="118" height="40">'

NAV = [('impression-3d.html', 'Impression 3D'), ('modelisation-3d.html', 'Modélisation'),
       ('gravure-laser.html', 'Gravure laser'), ('realisations.html', 'Réalisations'), ('tarifs.html', 'Tarifs et FAQ')]

def head(title, desc, canon, extra=''):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://3dlife.fr/{canon}">
<meta name="theme-color" content="#1d2024">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:image" content="https://3dlife.fr/og-image.png">
<link rel="stylesheet" href="style.css?v=3">{extra}
</head>
<body>
'''

def header(current):
    cur = ' aria-current="page"'
    links = ''.join(f'<a href="{h}"{cur if h == current else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="top" id="top">
  <a class="logo" href="index.html">{LOGO}</a>
  <nav id="menu" aria-label="Navigation principale">{links}</nav>
  <a class="btn" href="devis.html">Demander un devis</a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Ouvrir le menu">☰</button>
</header>
'''

FOOTER = f'''<footer class="band">
  <div class="wrap foot">
    <div><p><img src="logo-complet.svg" alt="3DLife, impression 3D et gravure laser" width="190" height="80" style="display:block;height:auto;margin-bottom:10px"></p><p>Varennes-Jarcy (91480), Essonne</p></div>
    <div><p><strong>Contact</strong></p><p><a href="mailto:contact@3dlife.fr">contact@3dlife.fr</a></p><p><a href="{TEL_HREF}">{TEL}</a></p><p><a href="devis.html">Demander un devis</a></p></div>
    <div><p><strong>Suivre l'atelier</strong></p><p><a href="https://www.instagram.com/3dlife.fr/" rel="noopener">Instagram @3dlife.fr</a></p><p><a href="https://www.tiktok.com/@3dlife.fr" rel="noopener">TikTok @3dlife.fr</a></p></div>
    <div><p><strong>Informations</strong></p><p><a href="mentions-legales.html">Mentions légales</a></p><p><a href="cgv.html">Conditions générales de vente</a></p><p>© 2026 3DLife</p></div>
  </div>
</footer>
<script src="main.js?v=3"></script>
'''

def cta(title='Un projet en tête ?', text='Envoyez votre fichier ou décrivez votre idée, le devis est gratuit.'):
    return f'''<section class="band cta"><div class="wrap"><div><h2>{title}</h2><p>{text}</p></div><a class="btn" href="devis.html">Demander un devis</a></div></section>
'''

def pagehead(h1, lead, crumb):
    return f'''<section class="band pagehead"><div class="wrap">
  <p class="crumbs"><a href="index.html">Accueil</a> › {crumb}</p>
  <h1>{h1}</h1><p class="lead">{lead}</p>
</div></section>
'''

FAQ = [
  ('Quels fichiers puis-je envoyer ?', "Pour l'impression : STL, 3MF, OBJ ou STEP. Pour la gravure : SVG, PNG ou JPG. Sans fichier, une photo ou un croquis avec les dimensions suffit pour demander une modélisation."),
  ('Quelle taille maximale pour une pièce ?', "Jusqu'à 35 × 35 × 35 cm en une seule pièce. Au-delà, l'objet peut être découpé en plusieurs parties assemblées."),
  ('Quelles matières sont disponibles ?', "PLA pour la plupart des objets, PETG ou ASA pour les pièces plus résistantes ou exposées à l'extérieur, TPU pour les pièces souples. Le devis précise la matière conseillée pour votre usage."),
  ('Quel est le délai de fabrication ?', "Il dépend de la taille et du nombre de pièces. Le délai est indiqué dans le devis, avant que vous ne validiez."),
  ('Comment récupérer ma commande ?', "En retrait à Varennes-Jarcy sur rendez-vous, ou par envoi postal partout en France."),
  ('Mon fichier reste-t-il confidentiel ?', "Oui. Vos fichiers restent votre propriété et ne servent qu'à fabriquer votre commande."),
  ('Fabriquez-vous des jouets ?', "Non. Les figurines et objets décoratifs sont des objets de décoration destinés aux adultes, pas des jouets : ils peuvent contenir de petites pièces et ne doivent pas être laissés à la portée des enfants."),
  ('Pouvez-vous imprimer n\'importe quel objet ?', "L'atelier n'imprime pas d'objets qui reproduisent une marque ou un personnage protégé sans autorisation, ni d'objets dangereux."),
]
def faq(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

STEPS = '''<ol class="steps">
  <li><h3>Vous envoyez votre demande</h3><p>Fichier 3D, photo ou description, via le formulaire de devis.</p></li>
  <li><h3>Vous recevez un devis</h3><p>Prix, matière, couleurs et délai, détaillés avant toute fabrication.</p></li>
  <li><h3>Vous validez</h3><p>La fabrication démarre après votre accord et le règlement.</p></li>
  <li><h3>L'atelier fabrique</h3><p>Impression ou gravure, finition et contrôle de chaque pièce.</p></li>
  <li><h3>Vous récupérez la pièce</h3><p>En retrait à l'atelier ou par envoi postal.</p></li>
</ol>'''

PAGES = {}

# ---------- Accueil ----------
LD = '\n<script type="application/ld+json">{"@context":"https://schema.org","@type":"LocalBusiness","name":"3DLife","url":"https://3dlife.fr","email":"contact@3dlife.fr","telephone":"+33651437376","sameAs":["https://www.instagram.com/3dlife.fr/","https://www.tiktok.com/@3dlife.fr"],"address":{"@type":"PostalAddress","addressLocality":"Varennes-Jarcy","postalCode":"91480","addressCountry":"FR"},"description":"Impression 3D, modélisation 3D et gravure laser"}</script>'
PAGES['index.html'] = (head('3DLife – Impression 3D et gravure laser en Essonne',
  "Impression 3D de vos fichiers, modélisation sur mesure et gravure laser à Varennes-Jarcy (91). Envoyez votre fichier STL et recevez un devis personnalisé.", '', LD),
'''<section class="band stage home" id="accueil">
  <img class="piece-img" id="piece-img" src="photos/piece-3d.png" alt="" aria-hidden="true">
  <canvas id="piece" aria-hidden="true"></canvas>
  <div class="wrap">
    <h1>Impression 3D et gravure laser sur mesure</h1>
    <p class="lead">Atelier à Varennes-Jarcy, en Essonne. Envoyez votre fichier ou décrivez votre idée : vous recevez un devis personnalisé, sans engagement.</p>
    <div class="ctas"><a class="btn" href="devis.html">Envoyer mon fichier</a><a class="btn ghost" href="realisations.html">Voir les réalisations</a></div>
    <ul class="specs">
      <li><b>35 × 35 × 35 cm</b>volume d'impression</li>
      <li><b>Multicolore</b>plusieurs couleurs par pièce</li>
      <li><b>STL · 3MF · OBJ</b>et images pour la gravure</li>
    </ul>
  </div>
</section>
<section class="band"><div class="wrap">
  <h2>Trois façons de travailler avec l'atelier</h2>
  <p class="lead">Une pièce unique, une petite série, un cadeau personnalisé : chaque demande est étudiée et chiffrée selon votre projet.</p>
  <div class="teaser">
    <a href="impression-3d.html"><h3>Impression de vos fichiers</h3><p>Vous avez un modèle 3D : il est vérifié, puis imprimé dans la matière et la couleur choisies.</p><span>Impression 3D</span></a>
    <a href="modelisation-3d.html"><h3>Modélisation sur mesure</h3><p>Pas de fichier : une photo, un croquis ou la pièce cassée suffit pour la dessiner.</p><span>Modélisation 3D</span></a>
    <a href="gravure-laser.html"><h3>Gravure laser</h3><p>Prénom, logo ou photo gravés pour un cadeau, une plaque ou une entreprise.</p><span>Gravure laser</span></a>
  </div>
</div></section>
<section class="band" id="etapes"><div class="wrap"><h2>Comment ça marche</h2>''' + STEPS + '''</div></section>
<section class="band" id="realisations"><div class="wrap">
  <h2>Dernières réalisations</h2>
  <p class="lead">Des pièces fabriquées ici, photographiées telles qu'elles sortent de l'atelier.</p>
  <div class="vitrine" data-home></div>
  <p style="margin-top:26px"><a class="btn ghost" href="realisations.html">Toutes les réalisations</a></p>
</div></section>
''' + cta() + '''<script src="three.min.js?v=3"></script>
<script src="piece3d.js?v=3"></script>
''', 'index.html')

# ---------- Impression 3D ----------
PAGES['impression-3d.html'] = (head('Impression 3D de vos fichiers STL en Essonne – 3DLife',
  "Impression 3D à la demande à partir de vos fichiers STL, 3MF ou OBJ : PLA, PETG, ASA, TPU, multicolore, jusqu'à 35 cm. Atelier à Varennes-Jarcy (91).", 'impression-3d.html'),
pagehead("Impression 3D de vos fichiers", "Vous avez déjà un modèle 3D. L'atelier vérifie qu'il est imprimable, choisit avec vous la matière adaptée et fabrique la pièce.", 'Impression 3D') +
'''<section class="band"><div class="wrap split">
  <div>
    <h2>Pour quoi faire ?</h2>
    <p>Prototypes, pièces techniques, pièces de rechange introuvables, supports, boîtiers, figurines, maquettes ou objets de décoration : l'impression 3D fabrique une pièce unique aussi bien qu'une petite série.</p>
    <p>L'atelier fabrique aussi des pochoirs et gabarits pour les artisans, par exemple pour poser des motifs en moquette de pierre.</p>
    <p>Chaque fichier est contrôlé avant impression : épaisseurs, orientation, supports. Si un problème apparaît, vous êtes prévenu avant toute fabrication.</p>
    <p><a class="btn" href="devis.html#impression">Envoyer mon fichier</a></p>
  </div>
  <div class="panel"><dl>
    <div><dt>Volume maximal</dt><dd>35 × 35 × 35 cm, plus grand en plusieurs parties</dd></div>
    <div><dt>Couleurs</dt><dd>Une ou plusieurs couleurs par pièce</dd></div>
    <div><dt>Fichiers</dt><dd>STL, 3MF, OBJ, STEP</dd></div>
    <div><dt>Quantité</dt><dd>De l'exemplaire unique à la petite série</dd></div>
    <div><dt>Professionnels</dt><dd>Pochoirs, gabarits et supports pour artisans</dd></div>
    <div><dt>Récupération</dt><dd>Retrait à Varennes-Jarcy ou envoi postal</dd></div>
  </dl></div>
</div></section>
<section class="band" style="background:#191b1f"><div class="wrap">
  <h2>Les matières</h2>
  <p class="lead">Le devis indique la matière conseillée selon l'usage de votre pièce.</p>
  <table class="mats"><thead><tr><th>Matière</th><th>Points forts</th><th>Usages courants</th></tr></thead><tbody>
    <tr><td>PLA</td><td>Précis, large choix de couleurs, bel aspect</td><td>Objets déco, figurines, maquettes, prototypes</td></tr>
    <tr><td>PETG</td><td>Résistant aux chocs, un peu souple</td><td>Pièces fonctionnelles, supports, boîtiers</td></tr>
    <tr><td>ASA</td><td>Tient au soleil et aux intempéries</td><td>Pièces d'extérieur, automobile</td></tr>
    <tr><td>TPU</td><td>Souple, caoutchouteux</td><td>Joints, protections, pièces flexibles</td></tr>
  </tbody></table>
</div></section>
<section class="band"><div class="wrap"><h2>Questions sur l'impression</h2>''' + faq([FAQ[0], FAQ[1], FAQ[2], FAQ[6]]) + '</div></section>\n' + cta(), 'impression-3d.html')

# ---------- Modélisation ----------
PAGES['modelisation-3d.html'] = (head('Modélisation 3D sur mesure et reproduction de pièces – 3DLife',
  "Pas de fichier 3D ? Modélisation sur mesure à partir d'une photo, d'un croquis ou d'une pièce cassée, puis impression 3D. Atelier en Essonne.", 'modelisation-3d.html'),
pagehead("Modélisation 3D sur mesure", "Pas de fichier ? Une photo, un croquis ou la pièce cassée suffit. Le modèle est dessiné, validé avec vous, puis imprimé.", 'Modélisation') +
'''<section class="band"><div class="wrap split">
  <div>
    <h2>Ce que l'atelier peut dessiner</h2>
    <p>La reproduction d'une pièce cassée ou introuvable, l'adaptation d'un modèle existant à vos dimensions, ou la création d'un objet à partir de votre idée.</p>
    <p>Vous recevez un aperçu du modèle avant impression. Les modifications sont faites avec vous jusqu'à validation.</p>
    <p><a class="btn" href="devis.html#modelisation">Décrire mon projet</a></p>
  </div>
  <div class="panel"><dl>
    <div><dt>À fournir</dt><dd>Photos sous plusieurs angles, cotes principales ou croquis</dd></div>
    <div><dt>Pièce cassée</dt><dd>Vous pouvez la déposer à l'atelier pour la mesurer</dd></div>
    <div><dt>Validation</dt><dd>Aperçu du modèle avant impression</dd></div>
    <div><dt>Livré</dt><dd>La pièce imprimée, et le fichier sur demande</dd></div>
  </dl></div>
</div></section>
''' + cta('Une pièce à reproduire ?', 'Envoyez quelques photos et les dimensions, vous recevez un devis.'), 'modelisation-3d.html')

# ---------- Gravure ----------
PAGES['gravure-laser.html'] = (head('Gravure laser personnalisée en Essonne – 3DLife',
  "Gravure laser de prénoms, logos, dessins et photos pour cadeaux, plaques et objets d'entreprise. Atelier à Varennes-Jarcy (91).", 'gravure-laser.html'),
pagehead("Gravure laser personnalisée", "Prénom, logo, dessin ou photo gravés pour un cadeau, une plaque ou des objets aux couleurs de votre entreprise.", 'Gravure laser') +
'''<section class="band"><div class="wrap split">
  <div>
    <h2>Pour les particuliers et les entreprises</h2>
    <p>Cadeaux de naissance, de mariage ou de fête, plaques de porte ou de boîte aux lettres, sous-verres, porte-clés, objets gravés au logo d'une entreprise ou d'une association.</p>
    <p>Vous envoyez votre texte, votre logo ou votre image. L'atelier prépare le fichier de gravure et vous le montre avant de graver.</p>
    <p><a class="btn" href="devis.html#gravure">Demander une gravure</a></p>
  </div>
  <div class="panel"><dl>
    <div><dt>À fournir</dt><dd>Un texte, un logo (SVG de préférence) ou une image PNG/JPG</dd></div>
    <div><dt>Support</dt><dd>Fourni par l'atelier ou par vous</dd></div>
    <div><dt>Validation</dt><dd>Aperçu de la gravure avant réalisation</dd></div>
    <div><dt>Quantité</dt><dd>De la pièce unique à la série</dd></div>
  </dl></div>
</div></section>
''' + cta('Un cadeau à personnaliser ?', 'Dites-nous quoi graver et sur quel support.'), 'gravure-laser.html')

# ---------- Réalisations ----------
PAGES['realisations.html'] = (head('Réalisations et objets déco imprimés en 3D – 3DLife',
  "Pièces techniques, objets déco, figurines et gravures réalisés par l'atelier 3DLife en Essonne.", 'realisations.html'),
pagehead("Réalisations de l'atelier", "Des pièces fabriquées ici, classées par type de projet. Touchez une photo pour l'agrandir.", 'Réalisations') +
'''<section class="band" id="realisations"><div class="wrap">
  <div id="galeries"></div>
  <div class="shop">
    <div><h3>Objets déco prêts à commander</h3><p>Lampes, vases, figurines et objets gravés, imprimés à partir de modèles sous licence commerciale. Choisissez un modèle et vos couleurs, l'atelier s'occupe du reste.</p></div>
    <a class="btn" href="devis.html#catalogue">Commander un objet</a>
  </div>
</div></section>
''' + cta(), 'realisations.html')

# ---------- Tarifs ----------
PAGES['tarifs.html'] = (head('Tarifs impression 3D et gravure laser – 3DLife',
  "Comment est calculé le prix d'une impression 3D, d'une modélisation ou d'une gravure laser, et réponses aux questions fréquentes.", 'tarifs.html'),
pagehead("Tarifs et questions fréquentes", "Un prix sur devis, adapté à chaque projet, et les réponses aux questions qu'on nous pose le plus.", 'Tarifs et FAQ') +
'''<section class="band"><div class="wrap">
  <h2>Comment est calculé votre prix</h2>
  <p class="lead">Chaque projet est différent : le prix est établi sur devis, gratuit et sans engagement. Voici ce qui le fait varier.</p>
  <table class="price">
    <thead><tr><th>Prestation</th><th>Ce qui fait varier le prix</th></tr></thead>
    <tbody>
      <tr><td>Impression de votre fichier</td><td>Quantité de matière, temps d'impression, nombre de couleurs, finitions</td></tr>
      <tr><td>Modélisation 3D</td><td>Complexité de la pièce, précision demandée, nombre de modifications</td></tr>
      <tr><td>Pochoirs pour artisans</td><td>Dimensions, finesse du motif, nombre d'exemplaires</td></tr>
      <tr><td>Gravure laser</td><td>Surface gravée, support fourni ou non, quantité</td></tr>
      <tr><td>Envoi postal</td><td>Poids et taille du colis</td></tr>
    </tbody>
  </table>
  <p class="note">Le devis détaille le prix, la matière et le délai avant toute fabrication. TVA non applicable, article 293 B du CGI.</p>
  <p style="margin-top:22px"><a class="btn" href="devis.html">Demander mon devis gratuit</a></p>
</div></section>
<section class="band" id="faq" style="background:#191b1f"><div class="wrap"><h2>Questions fréquentes</h2>''' + faq(FAQ) + '</div></section>\n' + cta(), 'tarifs.html')

# ---------- Devis ----------
PAGES['devis.html'] = (head('Demander un devis d\'impression 3D ou de gravure – 3DLife',
  "Envoyez votre fichier STL, une photo ou votre idée et recevez un devis personnalisé pour une impression 3D, une modélisation ou une gravure laser.", 'devis.html'),
pagehead("Demander un devis", "Décrivez votre projet et joignez votre fichier si vous en avez un. Réponse par e-mail avec un devis détaillé.", 'Devis') +
f'''<section class="band" id="devis" style="padding-top:12px"><div class="wrap devis-grid">
  <form class="form" id="form" action="devis.php" method="post" enctype="multipart/form-data" novalidate>
    <div class="row">
      <div><label for="nom">Nom et prénom *</label><input id="nom" name="nom" autocomplete="name" required></div>
      <div><label for="email">E-mail *</label><input id="email" name="email" type="email" autocomplete="email" required></div>
    </div>
    <div class="row">
      <div><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" autocomplete="tel"></div>
      <div><label for="type">Votre demande *</label>
        <select id="type" name="type" required>
          <option value="impression">Imprimer mon fichier</option>
          <option value="modelisation">Modéliser une pièce</option>
          <option value="gravure">Gravure laser</option>
          <option value="catalogue">Commander un objet déco</option>
          <option value="autre">Autre</option>
        </select></div>
    </div>
    <div><label for="fichier">Fichier (facultatif)</label>
      <div class="drop" id="drop"><input id="fichier" name="fichier" type="file" accept=".stl,.3mf,.obj,.step,.stp,.svg,.png,.jpg,.jpeg,.pdf">
        <strong id="fname">Glissez votre fichier ici ou touchez pour le choisir</strong>
        <small>STL, 3MF, OBJ, STEP, SVG, PNG, JPG ou PDF, 20 Mo maximum</small></div></div>
    <div class="row">
      <div><label for="qte">Quantité</label><input id="qte" name="qte" type="number" min="1" value="1" inputmode="numeric"></div>
      <div><label for="couleur">Couleurs ou matière souhaitées</label><input id="couleur" name="couleur" placeholder="Ex. noir mat, PETG"></div>
    </div>
    <div><label for="message">Votre projet *</label><textarea id="message" name="message" required placeholder="Usage de la pièce, dimensions, délai souhaité…"></textarea></div>
    <div class="hp" aria-hidden="true"><label for="site">Ne pas remplir</label><input id="site" name="site" tabindex="-1" autocomplete="off"></div>
    <label class="check"><input type="checkbox" name="rgpd" id="rgpd" required> J'accepte que mes informations servent uniquement à répondre à ma demande (voir les <a href="mentions-legales.html">mentions légales</a>). *</label>
    <div class="msg" id="msg" role="status" aria-live="polite"></div>
    <div><button class="btn" type="submit" id="send">Envoyer ma demande</button></div>
  </form>
  <aside class="panel contact-side">
    <h3>Autres moyens de contact</h3>
    <p>E-mail</p><p><strong><a href="mailto:contact@3dlife.fr">contact@3dlife.fr</a></strong></p>
    <p style="margin-top:14px">Téléphone</p><p><strong><a href="{TEL_HREF}">{TEL}</a></strong></p>
    <p style="margin-top:14px">Atelier</p><p><strong>Varennes-Jarcy (91)</strong></p><p>Retrait des commandes sur rendez-vous.</p>
    <p style="margin-top:14px">Réseaux</p><p><a href="https://www.instagram.com/3dlife.fr/" rel="noopener">Instagram</a> · <a href="https://www.tiktok.com/@3dlife.fr" rel="noopener">TikTok</a></p>
  </aside>
</div></section>
''', 'devis.html')

# ---------- Pages légales ----------
LEGAL = f'''{pagehead("Mentions légales", "Informations sur l'éditeur du site, l'hébergeur et le traitement de vos données.", 'Mentions légales')}
<section class="band" style="padding-top:12px"><div class="wrap legal-text">
  <h2>Éditeur du site</h2>
  <p>3DLife, nom commercial de Mathieu Véron, entreprise individuelle (micro-entreprise)<br>
  Responsable de la publication : Mathieu Véron<br>
  Adresse : 4 sentier de la Provode, 91480 Varennes-Jarcy<br>
  SIRET : 938 534 518 00015<br>
  RCS Évry 938 534 518<br>
  Immatriculée au Registre national des entreprises (RNE), activité commerciale et artisanale<br>
  Code APE : 2229A<br>
  Téléphone : {TEL}<br>
  E-mail : contact@3dlife.fr<br>
  TVA non applicable, article 293 B du CGI.</p>
  <h2>Hébergeur</h2>
  <p>Hostinger International Ltd<br>61 Lordou Vironos Street, 6023 Larnaca, Chypre<br>https://www.hostinger.fr</p>
  <h2>Données personnelles</h2>
  <p>Les informations envoyées par le formulaire de devis (nom, e-mail, téléphone, description du projet et fichier joint) servent uniquement à répondre à votre demande et à établir un devis. Elles ne sont ni vendues ni transmises à des tiers.</p>
  <p>Elles sont conservées le temps nécessaire au traitement de la demande, puis 3 ans après le dernier contact pour le suivi commercial.</p>
  <p>Vous pouvez demander l'accès, la rectification ou la suppression de vos données en écrivant à contact@3dlife.fr. Vous pouvez aussi adresser une réclamation à la CNIL (www.cnil.fr).</p>
  <h2>Cookies</h2>
  <p>Ce site ne dépose aucun cookie de mesure d'audience ni de publicité.</p>
  <h2>Propriété intellectuelle</h2>
  <p>Les textes et photos de ce site appartiennent à 3DLife. Les fichiers envoyés par les clients restent leur propriété. Les objets du catalogue sont imprimés à partir de modèles utilisés sous licence commerciale.</p>
</div></section>
'''
PAGES['mentions-legales.html'] = (head('Mentions légales – 3DLife', "Mentions légales du site 3dlife.fr.", 'mentions-legales.html').replace('<body>', '<body>').replace('</head>', '<meta name="robots" content="noindex">\n</head>'), LEGAL, '')
PAGES['cgv.html'] = (head('Conditions générales de vente – 3DLife', "Conditions générales de vente de 3DLife.", 'cgv.html'),
  pagehead("Conditions générales de vente", "Conditions applicables aux commandes passées auprès de 3DLife.", 'CGV') +
  '<section class="band" style="padding-top:12px"><div class="wrap legal-text">' + (ROOT/'src'/'cgv_body.html').read_text(encoding='utf-8') + '</div></section>\n', '')

for name, (h, body, current) in PAGES.items():
    (OUT / name).write_text(h + header(current) + '<main>\n' + body + '</main>\n' + FOOTER + '</body>\n</html>\n', encoding='utf-8')
print('pages :', ', '.join(PAGES))

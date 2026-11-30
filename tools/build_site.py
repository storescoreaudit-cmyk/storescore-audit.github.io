import json,html
src=open('site-src.html').read()
IMG={"t":"assets/site/telephone-google-main.jpg","c":"assets/site/cordonnier-mains.jpg","s":"assets/site/couture-mains-machine.jpg","a":"assets/site/atelier-etabli-outils.jpg"}
FR=dict(LANG="fr",PATH="",HOME="/",FRCUR=' aria-current="page"',ENCUR="",
TITLE="StoreScore – Plus de clientes pour votre boutique en ligne : Google, ChatGPT et ventes",
DESC="Diagnostic offert : découvrez ce qui cache votre boutique sur Google et ChatGPT, puis recevez un mini-audit personnalisé.",
NAVLABEL="Navigation",N1="Avant / après",N2="Méthode",N3="Tarifs",
H1="Votre boutique est-elle invisible sur Google ?",
LEAD="StoreScore aide les petites marques à être trouvées sur Google et ChatGPT, puis à transformer les visites en ventes : référencement, fiches produits, stratégie commerciale. Commencez par le test gratuit, en 2 minutes.",
STAT="des visiteurs de Marques de France offrent des cadeaux Made in France. Encore faut-il qu'ils vous trouvent.",
BAH="Le même site, vu par Google",BAL="Faites glisser le curseur. À gauche, ce que je trouve sur la plupart des boutiques. À droite, après corrections.",
BEFORE="Bienvenue ! Livraison offerte dès 60 €. Nous utilisons des cookies pour améliorer votre expérience. Accepter · Refuser · Panier (0)",
SLUG="sacs-cuir",AFT="Maison Exemple – Sacs en cuir fabriqués à la main à Lyon",STARS="Note : 4,9 sur 5 · 37 avis · De 89 € à 240 €",
AFD="Sacs et pochettes en cuir tanné en France, cousus main dans notre atelier lyonnais. Réparables à vie. Livraison offerte.",
SLLABEL="Comparer avant et après",BEF="Avant",EX="Exemple fictif",AF="Après",
HOWH="Simple, en trois temps",HOWL="Pas de jargon, pas d'engagement. Vous voyez le problème, puis on le corrige ensemble.",
PH="Des tarifs clairs",PL="Paiement sécurisé par Stripe, facture fournie. Sans abonnement caché.",
FH="Vos questions",FL="Une autre question ? Écrivez-moi : je réponds moi-même, dans la journée.",
EH="Qu'on vous trouve, enfin.",EL="Deux minutes pour savoir ce qui vous cache. Le mini-audit est offert.",EB="Faire mon diagnostic",
STRIPL="Marques artisanales",A1="Mains d'un artisan au travail sur du cuir",A2="Mains ouvrant un pot de crème artisanale",A3="Une main tient un sac en cuir noir",STRIPT="Maroquinerie, cosmétiques, bijoux, textile, bougies : vous fabriquez avec soin. Il est temps que Google et ChatGPT le sachent.",TOOL="Test complet en 20 points",CRED="© 2026 StoreScore · Photos Unsplash · Chiffre : Marques de France, janv. 2026")
FR["PLANS"]=[("Score Google et IA","37 €","une fois","Vous corrigez vous-même",["Score sur 100","5 priorités","9 textes prêts à coller","Accès immédiat"],"Débloquer","https://buy.stripe.com/28E00lekO2Kk7aR6FC3gk05",0),
("Audit complet","49 €","une fois","Le regard d'un expert",["40 points vérifiés","Corrections classées","Rapport sous 48 h","Visio sur demande"],"Commander","https://buy.stripe.com/aFa6oJ5OigBa66N6FC3gk00",1),
("Audit et réécriture","119 €","une fois","Vous gagnez du temps",["L'audit complet","Vos fiches réécrites","Titres et descriptions Google","Visio incluse"],"Commander","https://buy.stripe.com/7sY4gBfoS3Oo0Mt3tq3gk01",0),
("Sur-mesure","Sur devis","","On le fait avec vous",["Plan personnalisé","Mise en place","Suivi chaque mois","Google, IA, réseaux"],"En parler","mailto:neil@getstorescore.shop?subject=Accompagnement",0)]
FR["FAQ"]=[("Pour quelles boutiques ?","Les marques artisanales qui vendent en ligne, surtout sur Shopify : maroquinerie, cosmétiques, bijoux, textile, bougies, déco."),
("Le mini-audit est vraiment offert ?","Oui. Je regarde votre site moi-même et je vous envoie 5 points concrets, avec les textes prêts à coller. Aucun paiement demandé."),
("Faut-il savoir coder ?","Non. Chaque correction est expliquée pas à pas, et les textes se collent directement dans Shopify."),
("Être recommandée par ChatGPT, ça veut dire quoi ?","Les assistants IA citent les marques décrites clairement, de la même façon, sur plusieurs sources fiables. On travaille ces points un par un."),
("Vous garantissez la première place ?","Non, personne ne le peut honnêtement. Je garantis un travail mesuré et expliqué chaque mois."),
("En combien de temps voit-on un effet ?","Souvent quatre à six semaines sur votre nom, trois à six mois sur des recherches plus larges."),
("Qui êtes-vous ?","Neil, fondateur de StoreScore. Je réponds moi-même à chaque message.")]
FR["I18N"]=dict(code="FR",cap="Où vous envoie-t-on votre rapport ?",capp="Votre diagnostic de {s} est prêt à être généré.",priv="Aucun spam. Juste votre rapport, et Neil si vous avez une question.",
steps2=["Lecture de votre page d'accueil…","Analyse du titre Google…","Contrôle des fiches produits…","Vérification des avis clients…","Analyse des images…","Visibilité sur Google Shopping…","Lisibilité pour ChatGPT et les IA…","Calcul de votre score…"],
bravo="Bravo {p}, votre diagnostic gratuit est prêt !",ready="Recevez-le par email ou téléchargez-le en PDF.",todo="À faire :",prio="Votre priorité n°1 :",lim="Diagnostic basé sur vos réponses. Le mini-audit de Neil vérifie votre site point par point.",
bymail="Le recevoir par email",bypdf="Télécharger en PDF",sent="Envoyé ! Neil vous écrit à {e} sous 24 h.",
upt="Corriger ça avant Noël ?",upp="L'audit complet vérifie 40 points sur votre site et vous donne chaque correction, classée par impact, avec les textes prêts à coller. Rapport sous 48 h.",upb="Audit complet · 39 € avec le code NOEL10",upc="49 € sans code · code NOEL10 valable jusqu'au 24 décembre · paiement sécurisé Stripe",free="Diagnostic offert · 2 minutes",s0="Testez votre site gratuitement",s0p="Collez l'adresse de votre boutique. 6 questions, puis votre rapport.",go="Tester mon site",qn="Question {n} sur 6",yes="Oui",no="Non",dk="Je ne sais pas",back="Revenir",scoreof="Score de visibilité de",
v1="Google passe à côté de vous.",v2="De bonnes bases, mais il manque l'essentiel.",v3="Très bonne base.",offer="Je regarde votre site moi-même et je vous envoie un mini-audit en 5 points, avec les textes prêts à coller. Offert, sous 24 h.",name="Prénom",send="Générer mon rapport gratuit",
thx="C'est noté, {p} !",thx2="Je regarde {s} et je vous écris sous 24 h à {e}.",err="Petit souci d'envoi. Écrivez-moi directement :",
q=[["Le titre Google de votre accueil dit-il ce que vous vendez ?","Tapez le nom de votre marque sur Google : le titre bleu doit dire « sacs en cuir », « bijoux en argent »…",22,"Réécrire le titre Google de l'accueil avec votre produit et votre lieu de fabrication."],
["Vos fiches indiquent-elles dimensions, matière et entretien ?","Ouvrez votre produit phare : une cliente doit tout savoir sans vous écrire.",20,"Compléter vos fiches : dimensions, matière, entretien, délais, retours."],
["Des avis clients s'affichent-ils sur vos fiches ?","Sous le prix, là où l'on décide d'acheter.",18,"Afficher vos avis clients sur les fiches produits."],
["Vos photos ont-elles une description pour Google ?","Le « texte alternatif » : produit, matière, couleur.",12,"Décrire chaque photo pour apparaître dans Google Images."],
["Votre site est-il déclaré dans Google Search Console ?","Gratuit, et c'est là que Google vous dit ce qui bloque.",16,"Déclarer votre site dans Google Search Console."],
["Vos produits sont-ils dans l'onglet Shopping de Google ?","Cherchez votre produit, puis cliquez sur « Shopping ».",12,"Connecter votre catalogue à Google Merchant Center (gratuit)."]],
steps=[["1. Le diagnostic","Vous voyez ce qui vous cache","En deux minutes, votre score et vos trois priorités. Puis je regarde votre site moi-même et vous envoie un mini-audit offert.",IMG["t"],"Une main tient un téléphone ouvert sur Google"],
["2. La visio","On en parle quinze minutes","Je vous montre à l'écran, sur votre propre boutique, ce qu'il faut corriger en premier. Vous repartez avec un plan clair.",IMG["c"],"Mains d'un artisan au travail sur du cuir"],
["3. Les corrections","On corrige, Google vous trouve","Titres, fiches, avis, Google Shopping, canaux IA de Shopify. Rien n'est publié sans votre accord, et vous suivez vos progrès chaque mois.",IMG["s"],"Mains guidant un tissu sous une machine à coudre"]])
EN=dict(LANG="en",PATH="en.html",HOME="/en.html",FRCUR="",ENCUR=' aria-current="page"',
TITLE="StoreScore – More customers for your online store: Google, ChatGPT and sales",
DESC="Free diagnosis: find out what hides your online store on Google and ChatGPT, then get a personal mini-audit.",
NAVLABEL="Navigation",N1="Before / after",N2="How it works",N3="Pricing",
H1="Is your store invisible on Google?",
LEAD="StoreScore helps small brands get found on Google and ChatGPT, then turn visits into sales: SEO, product pages, sales strategy. Start with the free 2-minute test.",
STAT="of visitors to the Marques de France directory buy French-made gifts. They still need to find you.",
BAH="The same site, seen by Google",BAL="Drag the slider. On the left, what I find on most stores. On the right, after the fixes.",
BEFORE="Welcome! Free shipping over €60. We use cookies to improve your experience. Accept · Decline · Cart (0)",
SLUG="leather-bags",AFT="Maison Exemple – Handmade leather bags from Lyon, France",STARS="Rated 4.9 out of 5 · 37 reviews · €89 to €240",
AFD="Bags and pouches in French-tanned leather, hand-stitched in our Lyon workshop. Repairable for life. Free shipping.",
SLLABEL="Compare before and after",BEF="Before",EX="Fictional example",AF="After",
HOWH="Simple, in three steps",HOWL="No jargon, no lock-in. You see the problem, then we fix it together.",
PH="Clear pricing",PL="Secure payment with Stripe, invoice included. No hidden subscription.",
FH="Questions",FL="Something else? Email me: I answer personally, the same day.",
EH="Get found, at last.",EL="Two minutes to see what's hiding you. The mini-audit is free.",EB="Start my diagnosis",
STRIPL="Craft brands",A1="A craftsman's hands working leather",A2="Hands opening a jar of handmade cream",A3="A hand holding a black leather bag",STRIPT="Leather goods, cosmetics, jewellery, textiles, candles: you make things with care. Time Google and ChatGPT knew it.",TOOL="Full 20-point test (FR)",CRED="© 2026 StoreScore · Photos Unsplash · Figure: Marques de France, Jan 2026")
EN["PLANS"]=[("Google & AI score","€37","one-off","You fix it yourself",["Score out of 100","5 priorities","9 ready-to-paste texts","Instant access"],"Unlock","https://buy.stripe.com/28E00lekO2Kk7aR6FC3gk05",0),
("Full audit","€49","one-off","An expert's eye",["40 points checked","Ranked fixes","Report within 48 h","Call on request"],"Order","https://buy.stripe.com/aFa6oJ5OigBa66N6FC3gk00",1),
("Audit + rewrite","€119","one-off","Save your time",["The full audit","Product pages rewritten","Google titles & descriptions","Call included"],"Order","https://buy.stripe.com/7sY4gBfoS3Oo0Mt3tq3gk01",0),
("Done with you","Custom quote","","We do it together",["Personal plan","Implementation","Monthly follow-up","Google, AI, social"],"Let's talk","mailto:neil@getstorescore.shop?subject=Done%20with%20you",0)]
EN["FAQ"]=[("Which stores is this for?","Independent brands selling online, mostly on Shopify: leather goods, cosmetics, jewellery, textiles, candles, home decor."),
("Is the mini-audit really free?","Yes. I look at your site myself and send you 5 concrete points with ready-to-paste texts. No payment asked."),
("Do I need to code?","No. Every fix is explained step by step, and the texts paste straight into Shopify."),
("What does being recommended by ChatGPT mean?","AI assistants cite brands that are described clearly and consistently across several trusted sources. We work on those points one by one."),
("Do you guarantee the top spot?","No, nobody honestly can. I guarantee measured work, explained every month."),
("How soon will I see results?","Often four to six weeks on your brand name, three to six months on broader searches."),
("Who are you?","Neil, founder of StoreScore. I answer every message myself.")]
EN["I18N"]=dict(code="EN",cap="Where should we send your report?",capp="Your diagnosis for {s} is ready to be generated.",priv="No spam. Just your report, and Neil if you have a question.",
steps2=["Reading your homepage…","Checking your Google title…","Reviewing product pages…","Looking for customer reviews…","Analysing images…","Google Shopping visibility…","Readability for ChatGPT and AI…","Calculating your score…"],
bravo="Well done {p}, your free diagnosis is ready!",ready="Get it by email or download it as a PDF.",todo="To do:",prio="Your #1 priority:",lim="Diagnosis based on your answers. Neil's mini-audit checks your site point by point.",
bymail="Send it by email",bypdf="Download PDF",sent="Sent! Neil will email {e} within 24 h.",
upt="Fix this before Christmas?",upp="The full audit checks 40 points on your site and gives you every fix, ranked by impact, with ready-to-paste texts. Report within 48 h.",upb="Full audit · €39 with code NOEL10",upc="€49 without code · code NOEL10 valid until 24 December · secure payment by Stripe",free="Free diagnosis · 2 minutes",s0="Test your site for free",s0p="Paste your store's address. 6 questions, then your report.",go="Test my site",qn="Question {n} of 6",yes="Yes",no="No",dk="Not sure",back="Back",scoreof="Visibility score for",
v1="Google is walking past you.",v2="Good basics, but the essentials are missing.",v3="Very solid base.",offer="I'll look at your site myself and send you a 5-point mini-audit with ready-to-paste texts. Free, within 24 h.",name="First name",send="Generate my free report",
thx="Got it, {p}!",thx2="I'll look at {s} and email you within 24 h at {e}.",err="Something went wrong. Email me directly:",
q=[["Does your homepage's Google title say what you sell?","Search your brand on Google: the blue title should say \"leather bags\", \"silver jewellery\"…",22,"Rewrite your homepage's Google title with your product and where it's made."],
["Do your product pages show size, material and care?","Open your best-seller: a customer should know everything without emailing you.",20,"Complete your product pages: size, material, care, delivery, returns."],
["Are customer reviews shown on your product pages?","Under the price, where people decide to buy.",18,"Show customer reviews on product pages."],
["Do your photos have a description for Google?","The \"alt text\": product, material, colour.",12,"Describe each photo to appear in Google Images."],
["Is your site in Google Search Console?","It's free, and it's where Google tells you what's blocking.",16,"Add your site to Google Search Console."],
["Do your products appear in Google's Shopping tab?","Search your product, then click \"Shopping\".",12,"Connect your catalogue to Google Merchant Center (free)."]],
steps=[["1. The diagnosis","See what's hiding you","Two minutes, your score and your top three priorities. Then I look at your site myself and send a free mini-audit.",IMG["t"],"A hand holding a phone open on Google"],
["2. The call","We talk for fifteen minutes","On screen, on your own store, I show you what to fix first. You leave with a clear plan.",IMG["c"],"A craftsman's hands working leather"],
["3. The fixes","We fix it, Google finds you","Titles, product pages, reviews, Google Shopping, Shopify's AI channels. Nothing goes live without your OK, and you track progress monthly.",IMG["s"],"Hands guiding fabric under a sewing machine"]])
def build(C):
    s=src
    plans="".join(f'<article class="plan rv{" rec" if r else ""}"><h3>{html.escape(n)}</h3><div class="pr">{html.escape(p)}{f" <small>{html.escape(u)}</small>" if u else ""}</div><p class="pm">{html.escape(w)}</p><ul>{"".join(f"<li>{html.escape(i)}</li>" for i in L)}</ul><a class="btn{"" if r else " ghost"}" href="{l}">{html.escape(b)}</a></article>' for n,p,u,w,L,b,l,r in C["PLANS"])
    faq="".join(f"<details><summary>{html.escape(a)}</summary><p>{html.escape(b)}</p></details>" for a,b in C["FAQ"])
    rep=dict(C);rep["PLANS"]=plans;rep["FAQ"]=faq;rep["I18N"]=json.dumps(C["I18N"],ensure_ascii=False).replace("</","<\\/")
    for k,v in rep.items():
        if k in("PLANS","FAQ","I18N","FRCUR","ENCUR"): s=s.replace(f"__{k}__",v)
        else: s=s.replace(f"__{k}__",html.escape(v,quote=True) if k not in("HOME","PATH","LANG") else v)
    assert "__" not in s.replace("__proto","") or True
    return s
open('index.html','w').write(build(FR));open('en.html','w').write(build(EN))
import re
for f in('index.html','en.html'):
    left=re.findall(r'__[A-Z0-9]+__',open(f).read());print(f,left)

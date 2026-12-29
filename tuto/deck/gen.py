import json,re
B=dict(pin='72e5c6eb48e3fc52e753b2d472e6e3a5',firma='017b5ec08ae635782356ccfe2a35d238',apertura='3b4c5b9fe09e9fe1c629898eef7d7ad1',allarme='d17320dd82dac1a66058d935db166adf',nuovo='9dffa37ed13dbcce3839324af51c7941',orario='cbb4fae6114132139e95bef139d4fbe6',rifiuta='168d963f9650a8e468a81689bcbdaa1b',consegna='7462d6935ea510caa2655273415e6d81',pausa='9a357c8067b4560181085d5e571baaea',art='b602455102b708c0dabe245962aa7492',sala_o='8e1237f19b247371a615267b18f3e07f',sala_f='3fc93ff6d1bb426d33d57c2c79ce66af',pren='30e7b2ee5e2abaa91c0081a6d64f5383',c1='0440419b47f43705b1830732bd829c43',c2='533d8f5519cd53f0db043d7a3d5f5024',c3='e6fc8a7f5b7746ae2e71848a217bfabf',c4='3c939919e97bc86694f2217ea78ec7d3',busta='814c341aa7b7cb00a4b4238c9d0e5ea7')
C=dict(pin=(0,392),firma=(0,392),apertura=(62,430),allarme=(0,440),nuovo=(62,500),orario=(318,362),rifiuta=(160,410),consegna=(62,450),pausa=(68,360),art=(0,450),sala_o=(222,478),sala_f=(222,478),pren=(62,420),c1=(62,464),c2=(62,460),c3=(62,392),c4=(62,430),busta=(62,400))
M=json.load(open('/tmp/tuto/marks.json'));M['sala_f']=[x[1:] for x in M['sala_f']]
# id, partie, titre, image, alt, étapes (texte, index du repère ou None), notes
S=[
('entrer','Au début du service','Entrer dans l’Office','pin','Page d’entrée de l’Office avec le PIN',[('Ouvrez le lien reçu et touchez <b>Installer l’app</b> : elle reste sur votre écran d’accueil.',0),('Écrivez le <b>PIN de l’équipe</b>. On vous le donne de vive voix : ne l’écrivez dans aucun message.',1),('Touchez <b>Entrer</b>.',2)]),
('signer','Au début du service','Signer avec son nom','firma','Page de signature avec les personnes en service',[('Vous avez pointé avec le <b>QR de présence YouFive</b> ? Votre nom arrive tout seul, ou il suffit de le toucher.',0),('Sinon, écrivez <b>prénom et nom</b>, puis touchez Signer.',1)]),
('fond','Au début du service','Compter le fond de caisse','apertura','Page d’ouverture de la caisse avec le nombre de billets',[('Allez dans <b>Service</b>, puis <b>Caisse</b>. Écrivez <b>combien de billets</b> vous avez, pas la somme. Les pièces : le total en euros.',0),('Le total se calcule tout seul.',1),('Touchez <b>Enregistrer</b>.',2)]),
('sonne','Une commande arrive','Ça sonne : on ouvre','allarme','Bandeau rouge annonçant une nouvelle commande',[('Le téléphone sonne et une bande rouge apparaît, quelle que soit la page. Touchez <b>Ouvrir</b>.',0),('Ça continue de sonner tant que personne n’a répondu.',None)]),
('lire','Une commande arrive','Lire, puis répondre','nuovo','Une commande avec heure, livraison, paiement et boutons',[('L’heure, livraison ou à emporter, espèces ou carte.',0),('<b>Accepter</b> : le client est prévenu.',1),('<b>Autre horaire</b> : c’est possible, mais plus tard.',2),('<b>Refuser</b> : seulement si c’est impossible.',3)]),
('heure','Une commande arrive','Proposer une autre heure','orario','Choix d’une autre heure pour la commande',[('Un seul geste : ajoutez 10, 15, 20 minutes ou plus.',0),('Ou choisissez une heure dans la ligne du dessous.',1),('Touchez <b>Proposer</b>. Le client répond, et vous voyez sa réponse ici.',2)]),
('refuser','Une commande arrive','Refuser demande deux gestes','rifiuta','Bouton rouge « Touchez encore pour confirmer »',[('Touchez Refuser : le bouton devient rouge. Touchez-le <b>une deuxième fois</b> pour confirmer.',0),('Vous avez touché par erreur ? Attendez, il redevient gris.',None)]),
('avancer','Une commande arrive','Faire avancer la commande','consegna','Commande en préparation avec le bouton « En livraison »',[('À chaque étape, <b>un seul grand bouton</b> : En préparation, En livraison, puis Livrée. À emporter : Prête, puis Retirée.',0),('Le client suit chaque étape sur son téléphone. Touchez au bon moment, pas tout à la fin.',None)]),
('pause','Quand ça chauffe','Mettre les commandes en pause','pausa','Choix de la durée de la pause',[('Service, <b>Pause et horaires</b>, puis Pause commandes. Choisissez la durée.',0),('Trop de travail pour les livreurs seulement ? Utilisez <b>Pause livraisons</b> : l’emporter reste ouvert.',None)]),
('article','Quand ça chauffe','Un produit manque','art','Liste des articles avec le bouton Arrêter',[('Service, <b>Articles</b> : touchez <b>Arrêter</b> à côté du produit.',0),('Choisissez jusqu’à quand. « Jusqu’à demain » : il revient tout seul à la prochaine ouverture.',1)]),
('salle','La salle','Une commande à table','sala_o','Plan de la salle avec la table 3 qui commande',[('Une table <b>rouge</b> a une commande à accepter. Touchez-la.',0),('<b>Accepter</b> envoie la commande en préparation.',1),('<b>Afficher le QR</b> : le client le scanne sur votre écran.',2)]),
('payer','La salle','Encaisser et fermer la table','sala_f','Table 4 : choix entre espèces et carte',[('Une table <b>violette</b> demande l’addition. Touchez-la, puis <b>Fermer la table</b>.',None),('Choisissez <b>Espèces</b> ou <b>Carte</b> selon ce que vous avez vraiment reçu : ce choix sert le soir, pour la caisse.',2)]),
('resa','Les réservations','Répondre à une réservation','pren','Une demande de réservation à confirmer',[('<b>Confirmer</b> ou <b>Refuser</b> : le client reçoit la réponse.',0),('Complet à cette heure ? Proposez <b>Autre heure</b>.',1),('Quelqu’un réserve par téléphone : <b>Nouvelle</b>, et vous l’inscrivez vous-même.',2)]),
('billets','La fin de la soirée · 1 sur 5','Compter les billets','c1','Clôture : nombre de billets par valeur',[('Service, <b>Caisse</b>. Comptez <b>tout le tiroir</b>, fond compris, et écrivez le nombre de billets.',0),('Vérifiez le total avec ce que vous avez en main.',1)]),
('terminal','La fin de la soirée · 2 sur 5','Le terminal et les paies','c2','Clôture : total du terminal et personnes payées',[('Copiez le <b>total du terminal</b> de cartes, sur son ticket de fin de journée.',0),('Quelqu’un s’est payé dans le tiroir ? Écrivez <b>son nom et le montant</b>.',1)]),
('caisse','La fin de la soirée · 3 sur 5','La caisse enregistreuse','c3','Clôture : montants lus sur la caisse enregistreuse',[('Maintenant seulement, regardez la caisse enregistreuse et copiez les <b>espèces</b>.',0),('Puis la <b>carte</b>.',1),('Ici, l’Office montre ce que le site et la salle ont déjà vendu.',2)]),
('resultat','La fin de la soirée · 4 sur 5','Vert, c’est juste. Rouge, on explique','c4','Résultat : il manque 12 euros en espèces',[('L’Office compare tout seul. Une ligne rouge vous dit combien il manque ou combien il y a en trop.',0),('Écrivez la raison, simplement : « eau achetée 12 € ».',1),('Touchez <b>Enregistrer</b>.',2)]),
('enveloppe','La fin de la soirée · 5 sur 5','L’enveloppe et son code','busta','Code de l’enveloppe à écrire en majuscules',[('Écrivez ce <b>code en majuscules</b> sur l’enveloppe.',0),('Mettez dedans la somme indiquée. Le fond reste dans le tiroir. Fermez l’enveloppe et mettez-la dans le coffre.',1),('Le compte est déjà parti chez le titulaire.',2)]),
]
def slide(s):
  id,k,t,im,alt,st=s;y0,h=C[im];W=888;q=W/390;G=round(h*q);H=G+24;top=1920-72-H;dots='';rows='';n=0
  for i,(x,m) in enumerate(st):
    rows+=f'<div class="row"><p class="num">{i+1}</p><p class="txt">{x}</p></div>\n'
    if m is not None and M[im][m]:
      l,tp=M[im][m][:2];dots+=f'<div class="dot" style="left:{max(-30,round(l*q)+12-50)}px;top:{max(-18,round((tp-y0)*q)+12-44)}px"><p>{i+1}</p></div>\n'
  return f'''<section id="{id}">
<p class="kick">{k}</p>
<h2>{t}</h2>
<div class="steps">
{rows}</div>
<div class="phone" style="top:{top}px;height:{H}px">
<img src="/_blob/{B[im]}" alt="{alt}" width="{W}" height="{G}">
{dots}</div>
</section>
'''
for s in S:open(f'project/slides/{s[0]}.html','w').write(slide(s).replace(' ?','&nbsp;?').replace(' :','&nbsp;:').replace('« ','«&nbsp;').replace(' »','&nbsp;»').replace(' €','&nbsp;€'))
R=['Ouvrez chaque commande <b>dès que ça sonne</b>.','Vous êtes en retard ? <b>Autre horaire</b>, jamais le silence.','Changez l’étape <b>au moment où elle se passe</b>.','Un doute sur l’argent ? <b>Écrivez-le</b>, ne corrigez pas les chiffres.','Le PIN de l’équipe <b>reste dans l’équipe</b>.']
open('project/slides/regles.html','w').write('<section id="regles" class="red">\n<h2 style="font-size:120px">Les cinq réflexes</h2>\n<div style="margin-top:80px;display:flex;flex-direction:column">\n'+''.join(f'<div class="rule"><p class="big">{i+1}</p><p class="say">{x}</p></div>\n' for i,x in enumerate(R))+'</div>\n</section>\n')

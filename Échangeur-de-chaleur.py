Eexercice : Échangeur-de-chaleur⁠
1- Objectifs de l'exercice :
 Calculer le flux thermique échangé entre les deux fluides.
 Déterminer la différence de température logarithmique moyenne (DTLM / \Delta T_{ml}).
 Calculer la surface d'échange thermique nécessaire.
 Réaliser un programme Python en utilisant la programmation orientée objet (POO) pour effectuer ces calculs et afficher les résultats.
2- Formules utilisées :

Flux thermique échangé :
Φ = ṁc · c{p,c} · (T{c,e} - T{c,s})

• Différence de température logarithmique moyenne (pour contre-courant) :

ΔT1 = T{c,e} - T{f,s},   ΔT2 = T{c,s}

ΔT{ml} = (ΔT1 - ΔT2) / ln(ΔT1 / ΔT2)

• Surface d'échange :

S = Φ / (U · ΔT{ml})
3- Résultats obtenus : 
 ṁc = 0.5 kg/s ،
T{c,e} = 360 K ، c{p,c} = 4180 J/(kg · K) ،
T{f,s} = 310 K ، T{f,e} = 290 K ، T{c,s} = 320 K ،
 U = 800 W/(m^2 · K)
• Flux thermique (Φ) : 83600 W (83.6 kW)
• Différence de température logarithmique moyenne (ΔT_{ml}) : 38.01 K
• Surface d'échange (S) : 2.75 m^2

# Feuille de route

Validée par Mathieu le 2026-11-21 (cahier des charges « Outdoor Brief — Cahier des charges »).

## Fait
- **0.4.1** : module commun admin_phone 1.3.0 (marqueur de convention, `rich_target` retiré), vérificateur de manifest commun, aucune erreur journalisée quand Open-Meteo est en panne.
- **0.4.0** : créneau de pêche à pied, surcote estimée (capteur local ou Open-Meteo), Open-Meteo Marine sur un écran distinct, désactivé par défaut.
- **0.3.5** : tableau de bord dédié `/outdoor-brief` (rapport en temps réel, cible par défaut du toucher), carte `outdoor-brief-report-card`.
- **0.3.4** : texte court quand l'image est jointe, destinataires supplémentaires sur tout canal notify, ligne d'état ajustée à la largeur de l'image.
- **0.3.3** : module commun admin_phone 1.2.0 (Outdoor Brief reconnu comme intégration sœur).
- **0.3.2** : l'action de test n'envoie plus en double les ports regroupés.
- **0.3.1** : image envoyée aussi quand le téléphone admin est une entité notify ; notification regroupée pour plusieurs ports ; ouverture d'un tableau de bord au toucher.
- **0.3.0** : image du résumé, notifications (résumé quotidien, grande marée J-2), montre (complète ou avis), événements, action de test.
- **0.2.2** : l'éditeur de la carte ne propose plus que les résumés du jour ; message d'erreur lisible.
- **0.2.1** : hauteur de la carte libre dans les sections, message clair si le capteur choisi n'est pas un résumé du jour.
- **0.2.0** : carte Lovelace `outdoor-brief-card` (ligne d'état, tableau matin / après-midi, prochaine grande marée et plus fort coefficient du mois, éditeur visuel).
- **0.1.0** : profil littoral, lecture de Marées France, marnage, douzièmes, prochaine grande marée, capteur résumé du jour, téléphone admin.

## Prévu
1. **0.5** : calcul lunaire local (Python pur), profil potager (gel, pluie, lune), déclinaison et longitude écliptique exposées.
2. **0.6** : courbe de marée dans la carte, lignes météo et lune dans le tableau, contrat développeurs publié.
3. **1.0** : contrat gelé, publication HACS et Marketplace.

## Pistes
- **Port secondaire** (décalage horaire et facteur de hauteur) : seulement sur demande, Marées France couvrant déjà les petits ports.
- **Hub SDR** (note 03 du carnet) : brancher le panneau `/outdoor-brief` sur le panneau latéral unifié, seulement après le feu vert de Mathieu.

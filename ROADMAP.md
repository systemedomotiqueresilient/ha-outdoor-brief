# Feuille de route

Validée par Mathieu le 2026-11-21 (cahier des charges « Outdoor Brief — Cahier des charges »).

## Fait
- **0.4.3** : plus de rechargement automatique du tableau de bord (bandeau avec bouton), correction préventive pendant la revue du catalogue.
- **0.4.2** : conformité Marketplace (HA 2026.3 minimum, plus de strings.json, README en deux publics, Marées France injoignable journalisée en INFO).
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

> **Gel (règle commune SDR du 2026-11-30)** : aucune nouvelle fonction tant qu'Outdoor Brief n'est pas au catalogue hacs/default. Les demandes d'entrée se font une à la fois (Package Keeper, puis Sentinel Report, sont devant).

1. **0.5** : calcul lunaire local (Python pur), profil potager (gel, pluie, lune), déclinaison et longitude écliptique exposées.
   - Catégorie `garden_plants` ajoutée au manifest avec ce profil (décision de Mathieu du 2026-12-04).
   - **Éphéméride** (demande de Mathieu du 2026-11-29), commune aux deux profils : lever et coucher du soleil, aube et crépuscule, durée du jour et écart avec la veille ; phase et illumination de la Lune, lever et coucher de la Lune. Tout est calculé sur place : le soleil par astral (fourni par HA, déjà utilisé pour la pêche à pied de jour), la Lune par notre calcul en Python pur (astral 2.2, celui de HA, ne donne que la phase). Les intégrations natives Soleil et Lune ne sont donc pas nécessaires.
2. **0.6** : courbe de marée dans la carte, lignes météo et lune dans le tableau, contrat développeurs publié.
3. **1.0** : contrat gelé, publication HACS et Marketplace.

## Pistes
- **Port secondaire** (décalage horaire et facteur de hauteur) : seulement sur demande, Marées France couvrant déjà les petits ports.
- **Compléments facultatifs** (repérés dans la liste d'Hestia-FB le 2026-11-29, à lire par l'appareil et le registre, une ligne dans le rapport seulement s'ils sont installés) :
  - littoral : **Météo-France** (native), vigilance « vagues-submersion », qui rendrait le jour remarquable ; **Blitzortung**, éclairs à proximité (distance, direction), donnés comme un fait ;
  - potager : **Vigieau**, restrictions d'eau de la commune ; **Météo-France** pour la pluie et le gel, avant tout service en ligne ;
  - les deux profils : **Saison** (intégration native de HA, domaine season, calculée sur place, type astronomique ou météorologique au choix de l'utilisateur), proposée par Mathieu le 2026-12-05 : saison du jour dans l'éphéméride et dans le résumé, réutilisable par les automatisations saisonnières (chauffage, climatisation) et par le potager. Outdoor Brief donne la saison comme un fait ; il ne dit pas quoi planter (règle « données factuelles »).
  - plus tard peut-être : **pollens** (Atmo France, Kleenex / Scottex), une ligne « pollens du jour ».
  Ils prendront place dans la section « Compléments » proposée pour le Hub SDR.
- **Blueprints importables** (après l'entrée au catalogue) : par exemple « grande marée dans 2 jours » ou « créneau de pêche à pied de jour », publiés sur GitHub et proposés par un bouton d'import (règle SDR du 2026-12-11 : jamais copiés par l'intégration).
- **Nouvelles actions de Marées France 1.5.3** (relevées le 2026-12-11) : `get_water_levels` (hauteurs d'eau observées : surcote réelle, observé moins prédit, plus juste que l'estimation par la pression), `get_water_temp` (température de l'eau sans Open-Meteo), `get_harbor_min_depth`. À étudier dans le code de Marées France à cette version.
- **Qualité des données** : heure et fraîcheur de chaque bloc du résumé (ajout au contrat, schema_version inchangé).
- **Hub SDR** (note 03 du carnet) : brancher le panneau `/outdoor-brief` sur le panneau latéral unifié, seulement après le feu vert de Mathieu.

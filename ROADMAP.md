# Feuille de route

Historique des versions : [CHANGELOG.md](CHANGELOG.md).

## Prévu

- **0.5.0** : profil potager et éphéméride.
  - Éphéméride, commune aux deux profils (demande de Mathieu du 2026-11-29) : lever et coucher du soleil, aube et crépuscule, durée du jour et écart avec la veille ; phase et illumination de la Lune, lever et coucher de la Lune. Tout est calculé sur place : le soleil par astral (fourni par HA, déjà utilisé pour la pêche à pied de jour), la Lune par notre calcul en Python pur (astral 2.2, celui de HA, ne donne que la phase). Les intégrations natives Soleil et Lune ne sont donc pas nécessaires.
  - Profil potager : gel, pluie, lune ; déclinaison et longitude écliptique de la Lune exposées.
  - Catégorie `garden_plants` ajoutée au manifest avec ce profil (décision de Mathieu du 2026-12-04).
- **0.6.0** : courbe de marée dans la carte, lignes météo et lune dans le tableau, contrat développeurs publié.
- **1.0.0** : contrat public gelé.

## Idées

- **Port secondaire** (décalage horaire et facteur de hauteur) : seulement sur demande, Marées France couvrant déjà les petits ports.
- **Compléments facultatifs** (repérés dans la liste d'Hestia-FB le 2026-11-29), lus par l'appareil et le registre, avec une ligne dans le rapport seulement s'ils sont installés :
  - littoral : **Météo-France** (native), vigilance « vagues-submersion », qui rendrait le jour remarquable ; **Blitzortung**, éclairs à proximité (distance, direction), donnés comme un fait ;
  - potager : **Vigieau**, restrictions d'eau de la commune ; **Météo-France** pour la pluie et le gel, avant tout service en ligne ;
  - les deux profils : **Saison** (intégration native, domaine `season`), proposée par Mathieu le 2026-12-05 : saison du jour dans l'éphéméride et le résumé, utile aux automatisations saisonnières et au potager, donnée comme un fait ;
  - plus tard peut-être : **pollens** (Atmo France, Kleenex / Scottex), une ligne « pollens du jour ».
  Ils prendront place dans la section « Compléments » proposée pour le Hub SDR.
- **Blueprints importables** : par exemple « grande marée dans 2 jours » ou « créneau de pêche à pied de jour », publiés sur GitHub et proposés par un bouton d'import (règle SDR du 2026-12-11 : jamais copiés par l'intégration).
- **Nouvelles actions de Marées France 1.5.3** (relevées le 2026-12-11) : `get_water_levels` (hauteurs d'eau observées : surcote réelle, observé moins prédit, plus juste que l'estimation par la pression), `get_water_temp` (température de l'eau sans Open-Meteo), `get_harbor_min_depth`.
- **Qualité des données** : heure et fraîcheur de chaque bloc du résumé (ajout au contrat, `schema_version` inchangé).
- **Hub SDR** : brancher le panneau `/outdoor-brief` sur le panneau latéral unifié, seulement après le feu vert de Mathieu.
- **Open-Meteo** : coordonnées arrondies à 3 décimales (environ 100 m) au lieu de 4.
- **Barème de qualité, niveau or** : diagnostics, exemples et dépannage dans la documentation, reconfiguration, réparations.
- **Clé `country` de hacs.json** : à décider seulement si Outdoor Brief reste uniquement littoral (liste France et outre-mer selon les ports de Marées France) ; inutile avec le profil potager (question de Mathieu du 2026-12-23, rien de décidé).

## Écarté

- **Calendrier de jardinage lunaire** (lune montante ou descendante, jours racines, feuilles, fleurs, fruits) : conventions différentes d'un almanach à l'autre ; Outdoor Brief n'expose que des grandeurs astronomiques (cahier des charges du 2026-11-21).
- **Interroger le SHOM directement** : les marées viennent toujours de Marées France.

## Jalons

- 2026-11-21 : feuille de route validée par Mathieu (cahier des charges « Outdoor Brief — Cahier des charges »).
- 2026-12-04 : plancher Home Assistant 2026.3.
- 2026-12-13 : demande d'entrée au catalogue (hacs/default, PR #16297).
- 2026-12-28 : entrée au catalogue du Marketplace (PR #16297 fusionnée par frenck), fin du gel.
- Sortie de HA 2027.4 : plancher 2026.11, section HACS retirée du README.

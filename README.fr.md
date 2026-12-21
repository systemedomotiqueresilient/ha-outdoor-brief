# Outdoor Brief

[English](README.md) · **Français**

Le **résumé du jour pour ce qui se passe dehors**, dans Home Assistant. La version 0.2 couvre le littoral : les marées du jour, le marnage, le douzième de marée en cours et la prochaine grande marée, rassemblés dans un capteur de résumé affichés par une carte Lovelace et envoyés chaque matin sur votre téléphone, avec l'image du résumé, et si vous le souhaitez sur une montre connectée.

> **Statut : 0.4.2, début de développement.** Le profil potager (0.5) est dans la [feuille de route](ROADMAP.md).

## D'où viennent les données

Outdoor Brief **ne récupère pas les marées sur Internet**. Il les lit dans l'intégration [Marées France](https://github.com/KipK/marees_france) (données du SHOM), à installer d'abord, au moyen de ses actions `marees_france.get_tides_data` et `marees_france.get_coefficients_data`. Tout le reste est calculé localement.

Une seule exception, **facultative et désactivée par défaut** : les conditions de mer (vagues, houle, température de l'eau) viennent d'[Open-Meteo](https://open-meteo.com) (gratuit, sans compte, données CC BY 4.0), activé sur un écran de configuration à part. Désactivé, Outdoor Brief ne fait aucune requête sur Internet.

<!-- ha-marketplace:exclude-start -->
## Installation

Demande Home Assistant **2026.3** ou plus récent, et l'intégration **Marées France** avec au moins un port.

[![Ouvrir dans le Marketplace / HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=systemedomotiqueresilient&repository=ha-outdoor-brief&category=integration)

### Marketplace (Home Assistant 2026.11 et plus)

1. Paramètres → Marketplace → rechercher **Outdoor Brief**. Tant qu'elle n'est pas au catalogue : **Ajouter grâce à un lien** (en haut à droite) → `https://github.com/systemedomotiqueresilient/ha-outdoor-brief` → Ajouter.
2. Ouvrir le dépôt → **Installer**. La mise en place de l'intégration s'ouvre aussitôt.

### HACS (Home Assistant 2026.3 à 2026.10)

1. HACS → ⋮ → Dépôts personnalisés → `https://github.com/systemedomotiqueresilient/ha-outdoor-brief`, catégorie *Intégration*.
2. Installer **Outdoor Brief**, puis redémarrer Home Assistant.
<!-- ha-marketplace:exclude-end -->

## Mise en place

Ajoutez l'intégration **Outdoor Brief** : choisissez le profil, puis le port de Marées France, puis les réglages, les notifications et, si vous le voulez, les conditions de mer. Une entrée par port.

## Entités (0.1)

| Entité | État | Attributs principaux |
|---|---|---|
| Résumé du jour | date du jour | `schema_version`, `port`, `tides` (4 marées : type, heure, hauteur, coefficient), `coefficients`, `tidal_range`, `tide_twelfth`, `next_tide`, `next_spring_tide`, `month_max` |
| Marnage | mètres, demi-marée en cours | |
| Douzième de marée | 1 à 6 | `trend`, `range_share`, `started_at`, `ends_at`, `duration_minutes` |
| Prochaine grande marée | date | `coefficient`, `threshold`, `upcoming` |
| Téléphone admin | cible de notification | `notify_service` (convention commune SDR) |
| Image du résumé | PNG (entité image) | pièce jointe des notifications |

### Ajouts de la 0.4

| Entité | Créée | État | Attributs principaux |
|---|---|---|---|
| Prochain créneau de pêche à pied | toujours | début du créneau | `end`, `low_tide`, `height`, `coefficient`, `daylight`, `threshold`, `upcoming` |
| Surcote estimée | si un capteur de pression est choisi ou Open-Meteo activé | cm (+ surcote, − décote) | `pressure_hpa`, `reference_hpa`, `source` |
| Hauteur et période des vagues, direction des vagues, hauteur, période et direction de la houle, température de l'eau | si Open-Meteo est activé | m, s, °, °C | |

- **Pêche à pied** : un créneau va de **2 h avant à 1 h après** une basse mer dont le coefficient atteint le seuil choisi (70 par défaut). Marées France ne donne le coefficient que sur les pleines mers : la basse mer prend le plus fort des pleines mers voisines. Par défaut, seuls les créneaux dont la basse mer tombe de jour sont gardés. Ce sont des repères horaires, pas un conseil de sécurité.
- **Surcote** : estimation de l'effet de baromètre inverse, environ 1 cm d'eau par hPa sous 1013,25 hPa (décote au-dessus). Le vent n'est pas compté. La pression vient d'un capteur local (ou d'une entité météo) choisi dans les réglages, sinon d'Open-Meteo s'il est activé.
- **Mer** : choisissez un point juste au large ; les modèles de vagues ne couvrent pas l'intérieur des terres. Relu toutes les heures. Un échec d'Open-Meteo ne touche que les entités de mer.
- Le résumé du jour gagne trois blocs : `fishing`, `marine`, `surge` (`null` quand la donnée n'est pas choisie). La carte, le tableau de bord et l'image les affichent sous le tableau de chaque port.

Le marnage et le douzième sont recalculés toutes les 5 minutes ; Marées France est relue toutes les heures. Le **seuil des grandes marées** (100 par défaut) se règle dans les options : décembre 2026, par exemple, culmine à 99.

## Carte Lovelace

La carte `outdoor-brief-card` est livrée avec l'intégration et se charge toute seule. Ajoutez-la depuis *Ajouter une carte* (recherchez « Outdoor Brief »), ou en YAML :

```yaml
type: custom:outdoor-brief-card
entity: sensor.outdoor_brief_mon_port_resume_du_jour  # votre capteur « Résumé du jour »
compact: false
```

Elle affiche le sens de la marée et le douzième en cours, un tableau matin / après-midi des pleines et basses mers avec leurs coefficients, la prochaine grande marée et le plus fort coefficient du mois. `compact: true` ne garde que le tableau et la prochaine grande marée. Après une mise à jour, rechargez la page une fois si la carte affiche encore l'ancienne version.

## Tableau de bord dédié

Le panneau **Outdoor Brief** (`/outdoor-brief`, barre latérale) affiche en temps réel le rapport de la notification : mêmes ports, même ordre, même contenu. C'est lui que la notification ouvre au toucher, sauf si vous indiquez un autre chemin. La carte `custom:outdoor-brief-report-card` montre le même rapport dans vos propres tableaux de bord.

## Notifications

À régler dans l'écran *Notifications* (aussi dans les options) :

- **Résumé du jour** : chaque jour, seulement les jours remarquables (coefficient du jour au seuil des grandes marées, ou grande marée dans les 2 jours), ou jamais ; à l'heure choisie (07:00 par défaut). Envoyé au **téléphone admin** (convention commune SDR), avec l'image du résumé quand la cible est un service `notify.mobile_app_*`.
- **Alerte de grande marée**, 2 jours avant, avec les heures des pleines mers du jour.
- **Montre connectée** (facultative, indépendante du téléphone) : *notification complète* (même texte, sans image, envoyée même sans téléphone) ou *court avis* envoyé seulement si la notification du téléphone est bien partie. Avec une **Apple Watch**, les notifications de l'iPhone s'y affichent déjà : laissez la montre désactivée. Avec **Wear OS**, choisissez le service notify propre à la montre.
- **Événements** `outdoor_brief_daily_summary` et `outdoor_brief_spring_tide_upcoming`, émis même si les notifications sont coupées, pour vos propres automatisations.
- **Plusieurs ports** : notification propre à chaque port, ou une seule notification regroupée (une ligne par port, tableaux empilés dans l'image), envoyée selon les réglages du plus ancien port regroupé.
- **Texte court ou détaillé** : court par défaut quand l'image est jointe (elle porte le détail) ; une cible sans image reçoit toujours le texte détaillé.
- **Destinataires supplémentaires** : d'autres téléphones ou canaux (Telegram, Signal, ntfy, Gotify, e-mail…). Les téléphones Companion reçoivent l'image ; les autres canaux, le titre et le texte détaillé.
- **Ouvrir au toucher** : chemin d'un tableau de bord ; vide, le tableau de bord Outdoor Brief.
- **Téléphone admin en entité notify** (`notify.iphone_…`) : Outdoor Brief envoie au service `notify.mobile_app_…` du même appareil, seul capable de joindre l'image.
- **Test** : l'action `outdoor_brief.send_summary` envoie le résumé tout de suite.

Une entrée créée avant la 0.3 n'envoie rien tant que vous n'avez pas choisi de fréquence dans ses options.

## À propos du profil potager

Cette intégration fournit uniquement des données astronomiques et météorologiques mesurables. Les calendriers lunaires de jardinage (lune montante/descendante, jours racines, feuilles, fleurs, fruits) reposent sur des conventions qui diffèrent selon les almanachs. Ils ne sont pas inclus, pour ne pas imposer l'une d'elles.

## Pour les développeurs

Outdoor Brief est fait pour qu'on construise dessus, par exemple un calendrier de jardinage lunaire.

- **Contrat stable** : l'`unique_id` de chaque entité (`<entry_id>_<clé>`) et les attributs listés plus haut. Le résumé porte un champ `schema_version`.
- **Versionnage** : sémantique. Un attribut n'est renommé ou supprimé qu'en version majeure, après au moins une version où il est signalé obsolète.
- **Événements** (0.3) : `outdoor_brief_daily_summary` (contenu du résumé et `entry_id`) et `outdoor_brief_spring_tide_upcoming` (`date`, `coefficient`, `days_before`).
- **À venir** : la déclinaison et la longitude écliptique de la Lune (0.5), matière première de tout almanach de jardinage.

Une intégration de calendrier de jardinage lunaire peut se construire au-dessus de celle-ci : ouvrez une issue pour qu'on la référence ici.

## Suppression

1. Paramètres → Appareils et services → Outdoor Brief : supprimer chaque entrée (une par port). Ses entités, son image et les notifications du résumé partent avec elle ; rien ne reste dans vos fichiers de configuration, Outdoor Brief n'en écrit jamais.
2. Pour désinstaller les fichiers : Paramètres → Marketplace (ou HACS avant 2026.11) → Outdoor Brief → Désinstaller, puis redémarrer Home Assistant si c'est demandé.
3. La carte Outdoor Brief, si vous l'avez ajoutée à un tableau de bord, se retire de ce tableau de bord à la main.

## Contribuer

Les issues sont bienvenues. Les pull requests seulement après l'accord explicite du mainteneur dans une issue : voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT. Données de marée : SHOM, via Marées France. La police Roboto de `fonts/` est sous licence SIL Open Font License 1.1 (`fonts/OFL.txt`).

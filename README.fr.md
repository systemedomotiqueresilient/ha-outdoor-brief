# Outdoor Brief

*Le résumé du jour pour ce qui se passe dehors, dans Home Assistant : marées, coefficients, pêche à pied et état de la mer.*

🇬🇧 [English](README.md) · 🇫🇷 **Français**

<!-- ha-marketplace:exclude-start -->
[![Validate](https://github.com/systemedomotiqueresilient/ha-outdoor-brief/actions/workflows/validate.yml/badge.svg)](https://github.com/systemedomotiqueresilient/ha-outdoor-brief/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/systemedomotiqueresilient/ha-outdoor-brief)](https://github.com/systemedomotiqueresilient/ha-outdoor-brief/releases)
<!-- ha-marketplace:exclude-end -->

**Le résumé du jour pour ce qui se passe dehors, dans Home Assistant.**

Outdoor Brief rassemble les marées du jour, les coefficients, le marnage, le douzième de marée en cours et la prochaine grande marée dans un seul résumé, affiché par une carte Lovelace et un tableau de bord en temps réel, et envoyé chaque matin sur votre téléphone avec une image du résumé. Il lit les marées dans l'intégration Marées France et calcule tout le reste sur place ; il ne va jamais chercher les marées sur Internet.

- Profil littoral aujourd'hui ; profil potager et éphéméride du soleil et de la lune prévus.
- Créneaux de pêche à pied et surcote estimée, donnés comme des repères et des faits, pas comme des conseils.
- État de la mer par Open-Meteo seulement si vous l'activez : sinon, aucune requête sur Internet.

**Statut :** au catalogue du Marketplace de Home Assistant.

📖 **Page de l'intégration** : <https://www.systemedomotiqueresilient.fr/integrations/outdoor-brief/>

<!-- ha-marketplace:exclude-start -->
## Installation

Demande Home Assistant **2026.3** ou plus récent, et l'intégration [Marées France](https://github.com/KipK/marees_france) avec au moins un port.

### Marketplace (Home Assistant 2026.11+)

*Paramètres → Marketplace* → chercher **Outdoor Brief** → Installer.

### HACS (Home Assistant avant 2026.11)

[![Ouvrir dans HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=systemedomotiqueresilient&repository=ha-outdoor-brief&category=integration)

### Manuelle

Copier `custom_components/outdoor_brief/` dans `/config/custom_components/` et redémarrer Home Assistant.
<!-- ha-marketplace:exclude-end -->

## Configuration

*Paramètres → Appareils et services → Ajouter une intégration → Outdoor Brief*. Une entrée par port. Cinq écrans, tous repris ensuite dans les options :

- **Profil** : littoral (le seul pour l'instant).
- **Port** : choisi parmi les ports de Marées France.
- **Réglages** :
  - seuil des grandes marées (par défaut : 100 ; décembre 2026, par exemple, culmine à 99) ;
  - téléphone admin (prérempli depuis une autre intégration SDR) ;
  - seuil de la pêche à pied (par défaut : coefficient 70) et créneaux de jour seulement (par défaut : oui) ;
  - capteur de pression ou entité météo pour la surcote (facultatif).
- **Notifications** : fréquence (chaque jour, jours remarquables seulement, jamais), heure (par défaut : 7 h), montre, regroupement de plusieurs ports, texte court ou détaillé, destinataires supplémentaires, tableau de bord ouvert au toucher.
- **État de la mer** (Open-Meteo) : désactivé par défaut ; un point juste au large.

## Utilisation

### Carte Lovelace

La carte `outdoor-brief-card` est livrée avec l'intégration et se charge toute seule. Ajoutez-la depuis *Ajouter une carte* (chercher « Outdoor Brief »), ou en YAML :

```yaml
type: custom:outdoor-brief-card
entity: sensor.outdoor_brief_mon_port_resume_du_jour  # votre capteur « Résumé du jour »
compact: false
```

Elle montre le sens de la marée et le douzième, un tableau matin et après-midi des pleines et basses mers avec leurs coefficients, la prochaine grande marée et le plus fort coefficient du mois. `compact: true` ne garde que le tableau et la prochaine grande marée.

### Tableau de bord dédié

Le panneau **Outdoor Brief** (`/outdoor-brief`, barre latérale) reprend en temps réel le rapport de la notification : mêmes ports, même ordre, même contenu. Toucher la notification l'ouvre, sauf si vous indiquez un autre chemin. La carte `custom:outdoor-brief-report-card` affiche le même rapport dans vos propres tableaux de bord. Après une mise à jour, un bandeau propose un bouton **Recharger la page** ; la page ne se recharge jamais toute seule.

### Notifications

- **Résumé du jour** : chaque jour, seulement les jours remarquables (coefficient du jour au seuil des grandes marées, ou grande marée dans 2 jours), ou jamais. Envoyé au téléphone admin, avec l'image du résumé quand la cible est un service `notify.mobile_app_*`.
- **Alerte de grande marée**, 2 jours avant, avec les heures de pleine mer de ce jour-là.
- **Montre** (facultative, indépendante du téléphone) : notification complète (même texte, sans image, envoyée même sans téléphone) ou court avis envoyé seulement si le téléphone a reçu la sienne. Avec une Apple Watch, les notifications de l'iPhone s'affichent déjà sur la montre : laissez désactivé. Avec Wear OS, choisissez le service notify propre à la montre.
- **Plusieurs ports** : une notification par port, ou une seule notification commune (une ligne par port, tableaux empilés dans l'image), envoyée avec les réglages du plus ancien port regroupé.
- **Texte court ou détaillé** : court par défaut quand l'image est jointe ; un destinataire sans image reçoit toujours le texte détaillé.
- **Destinataires supplémentaires** : d'autres téléphones ou canaux (Telegram, Signal, ntfy, Gotify, e-mail…). Les téléphones de l'application reçoivent l'image ; les autres canaux, le titre et le texte détaillé.
- **Ouverture au toucher** : un chemin de tableau de bord ; vide, le tableau de bord Outdoor Brief.

### Action

`outdoor_brief.send_summary` envoie le résumé tout de suite, pour une entrée (`config_entry_id`) ou pour toutes, et renvoie le texte envoyé. Elle lève une erreur si l'entrée choisie n'est pas chargée.

### Événements

`outdoor_brief_daily_summary` (le contenu du résumé plus `entry_id`) et `outdoor_brief_spring_tide_upcoming` (`date`, `coefficient`, `days_before`) sont émis même quand les notifications sont désactivées, pour vos propres automatisations.

## Entités

Un appareil de service par port, avec :

- **Résumé du jour** (état : la date du jour) : `schema_version`, `port`, `tides` (type, heure, hauteur, coefficient), `coefficients`, `tidal_range`, `tide_twelfth`, `next_tide`, `next_spring_tide`, `month_max`, et les blocs `fishing`, `marine` et `surge` (`null` quand la donnée n'est pas choisie).
- **Marnage** (mètres, demi-marée en cours).
- **Douzième de marée** (1 à 6) : `trend`, `range_share`, `started_at`, `ends_at`, `duration_minutes`.
- **Prochaine grande marée** (date) : `coefficient`, `threshold`, `upcoming`.
- **Prochain créneau de pêche à pied** (heure de début) : `end`, `low_tide`, `height`, `coefficient`, `daylight`, `threshold`, `upcoming`. Un créneau va de 2 h avant à 1 h après une basse mer dont le coefficient atteint le seuil ; une basse mer prend le plus fort coefficient des pleines mers voisines.
- **Surcote estimée** (cm, + surcote, - décote), seulement avec une source de pression : `pressure_hpa`, `reference_hpa`, `source`. Baromètre inverse : environ 1 cm d'eau par hPa sous 1013,25 hPa.
- **Hauteur, période et direction des vagues et de la houle, température de l'eau**, seulement si Open-Meteo est activé.
- **Téléphone admin** (diagnostic) : la cible notify, `notify_service` (convention commune SDR).
- **Image du résumé** : le PNG joint aux notifications.

## D'où viennent les données

- **Marées** : l'intégration Marées France (données du SHOM), par ses actions `marees_france.get_tides_data` et `marees_france.get_coefficients_data`.
- **État de la mer et pression**, facultatifs : [Open-Meteo](https://open-meteo.com) (gratuit, sans compte, données CC BY 4.0).
- **Jour et nuit** : calculés sur place à partir de la position de Home Assistant.

## Mise à jour des données

Marées France est relue toutes les heures ; le marnage et le douzième sont recalculés toutes les 5 minutes ; Open-Meteo est relu toutes les heures. La surcote suit le capteur de pression choisi dès qu'il change.

## Limites connues

- Les marées sont les marées prédites du SHOM, pour les ports couverts par Marées France. Outdoor Brief ne prédit rien lui-même.
- La surcote est une estimation par la seule pression : le vent et la houle peuvent beaucoup changer le niveau réel.
- Les modèles de vagues ne couvrent pas l'intérieur des terres : choisissez un point en mer.
- Les notifications passent par l'application Home Assistant du téléphone, donc par les serveurs de notification d'Apple ou de Google.
- Si Marées France est indisponible, les entités de marée deviennent indisponibles ; si Open-Meteo l'est, seules les entités de mer le deviennent.

## À propos du profil potager

Outdoor Brief ne fournit que des données astronomiques et météorologiques mesurables. Les calendriers de jardinage lunaire (lune montante ou descendante, jours racines, feuilles, fleurs et fruits) reposent sur des conventions qui diffèrent d'un almanach à l'autre ; ils ne sont pas inclus, pour n'en imposer aucune.

## Pour les développeurs

Outdoor Brief est fait pour servir de base, par exemple à un calendrier de jardinage lunaire.

- **Contrat stable** : le `unique_id` de chaque entité (`<entry_id>_<clé>`) et les attributs ci-dessus. Le résumé porte un champ `schema_version`.
- **Versions** : versionnage sémantique. Un attribut n'est renommé ou supprimé qu'en version majeure, après au moins une version où il est signalé obsolète.

Un calendrier de jardinage lunaire construit sur Outdoor Brief peut être cité ici : ouvrez une issue.

## Téléphone admin

Outdoor Brief envoie ses notifications au téléphone de l'administrateur, un réglage commun aux intégrations SDR : il est prérempli depuis une autre intégration SDR qui le connaît déjà, et se change dans les options. Un téléphone choisi comme entité notify (`notify.iphone_…`) reçoit par le service `notify.mobile_app_…` de l'appareil, le seul qui transmet l'image.

## Suppression

1. *Paramètres → Appareils et services → Outdoor Brief → ⋮ → Supprimer*, pour chaque entrée (une par port).
2. Désinstaller : *Paramètres → Marketplace → Outdoor Brief → ⋮ → Désinstaller* (ou HACS avant 2026.11).
3. Rien ne reste : supprimer une entrée efface aussi sa mémoire des envois dans `.storage`, et Outdoor Brief n'écrit jamais dans vos fichiers de configuration. Seules les cartes Outdoor Brief ajoutées à vos propres tableaux de bord se retirent à la main.

## Développement

```bash
pip install -r requirements_test.txt
pytest --cov
ruff check custom_components/ tests/
python tools/iqs_check.py custom_components/outdoor_brief
```

## Contribuer

Les issues sont bienvenues. Les pull requests seulement après l'accord explicite du mainteneur dans une issue : voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT — voir [LICENSE](LICENSE). Données de marée : SHOM, par Marées France. La police Roboto du dossier `fonts/` est sous licence SIL Open Font License 1.1 (`fonts/OFL.txt`).

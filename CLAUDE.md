# Outdoor Brief : consignes pour les agents

Intégration Home Assistant (domaine `outdoor_brief`). Le résumé du jour pour ce qui se passe dehors : marées (0.1), puis carte, notifications visuelles, météo marine, lune et potager. Référence fonctionnelle : le cahier des charges « Outdoor Brief — Cahier des charges » (doc Claude de Mathieu) et `ROADMAP.md`.

## Règles
- **Leçons de la revue du catalogue (note 00, 2026-12-18)** : jamais de chemin ajouté à `allowlist_external_dirs` ; jamais de données internes d'une autre intégration (son `hass.data`, ses signaux) : seulement ses actions, événements et entités publics (Marées France : ses actions) ; **jamais de `window.location.reload()` sans clic** (un test le vérifie : un seul appel, dans le bouton du bandeau) ; imports depuis `homeassistant.components.<x>` limités à son `__all__` dans la dernière version de HA (vérifié sur 2026.12.2 le 2026-12-18).
- **Identité Git (note 00)** : auteur et committer `systemedomotiqueresilient <317274367+systemedomotiqueresilient@users.noreply.github.com>` ; jamais l'adresse noreply sans l'id ni une adresse personnelle ; `Co-Authored-By: Claude` accepté. Bundles avec HEAD, contrôlés par `git bundle verify` et `git bundle list-heads`.
- **Documents** : CHANGELOG au format Keep a Changelog 1.1.0 (phrase d'en-tête commune, rubriques Ajouté, Modifié, Obsolète, Supprimé, Corrigé, Sécurité). README.md (anglais) et README.fr.md au modèle ha-sdr templates 1.0.0 : mêmes titres dans le même ordre, changés dans le même commit, pas de numéro de version dans les titres, listes plutôt que tableaux, ligne Statut. ROADMAP au modèle (Prévu, Idées, Écarté, Jalons ; pas de « Fait »). CONTRIBUTING.md commun copié tel quel (templates 1.1.0).
- **Règles communes SDR (note 00 du carnet), à relire avant tout travail** : Outdoor Brief est au catalogue depuis le 2026-12-28 (hacs/default #16297) : plus de gel ; toujours s'aligner sur les règles de HA (plancher commun 2026.3, puis 2026.11 à la sortie de HA 2027.4, puis 2026.12 à la sortie de HA 2027.11) ; pas de bricolage (ni DOM de HA, ni API interne, ni patch).
- **Blueprints (décision de Mathieu du 2026-12-11)** : distribués par lien d'import natif de HA (my.home-assistant.io blueprint_import), jamais copiés ni écrits par l'intégration ; aucune fonction ne dépend d'un blueprint. Plus largement, Outdoor Brief n'écrit aucun YAML de l'utilisateur.
- **Traductions** : pas de `strings.json` (guide du Marketplace) ; `translations/en.json` complet est la référence, `fr.json` a les mêmes clés (test).
- **Barème de qualité (norme SDR)** : niveau argent, `quality_scale.yaml` vérifié par `tools/iqs_check.py` (copié tel quel de ha-sdr, 1.1.0, empreinte testée) ; couverture ≥ 95 % (`.coveragerc`, admin_phone exclu) ; `PARALLEL_UPDATES` dans chaque plateforme ; panne d'une source journalisée une fois, retour une fois.
- **Store par entrée** : toujours supprimé dans `async_remove_entry` (remarque de frenck, 2026-12-28) ; un test le vérifie.
- **Source injoignable** : `UpdateFailedUnreachable` (HA 2026.12) avec repli sur `UpdateFailed` tant que le plancher est sous 2026.12 ; un cas passager n'est jamais un WARNING (consigne Bug Beacon, vue Santé de HA 2026.12).
- **README** : Installation (Marketplace puis HACS) et boutons entre `<!-- ha-marketplace:exclude-start -->` et `<!-- ha-marketplace:exclude-end -->` ; lien My `hacs_repository`.
- **Données factuelles uniquement.** Pas de calendrier de jardinage lunaire (lune montante/descendante, jours racines/feuilles/fleurs/fruits) : on expose les grandeurs astronomiques, un tiers interprète.
- **Les marées viennent de Marées France**, par `marees_france.get_tides_data` et `get_coefficients_data`, **toujours avec `device_id`** : sans lui, l'action répond pour un port par défaut. On n'interroge jamais le SHOM directement.
- **Open-Meteo (0.4)** : écran de configuration distinct (étape `marine`), désactivé par défaut ; désactivé = aucune requête, aucune entité houle. `MarineCoordinator` séparé (`coordinator.marine`), rafraîchi par `async_refresh` (jamais `first_refresh`) : un échec ne bloque pas les marées. Tests avec `aioclient_mock`.
- **Pêche à pied (0.4)** : calcul pur dans `fishing.py` (2 h avant, 1 h après la basse mer ; coefficient = plus fort des pleines mers voisines). Soleil par `helpers.sun.get_astral_event_date` (astral, fourni par HA). Les tests placent HA à 47.0, -3.0 (point générique au large).
- **Surcote (0.4)** : effet de baromètre inverse seulement (1 cm/hPa sous 1013,25). Pression : capteur local d'abord, sinon Open-Meteo. Roboto n'a ni « ≥ » ni « − » : écrire « ou plus » et « - ».
- **On passe par l'appareil et le registre**, jamais par un `entity_id` de Marées France (renommable).
- **Les entités ne sont créées que pour le profil et les données choisis.** Une source absente rend indisponibles seulement les entités qui en dépendent.
- **Contrat public** : `unique_id` et attributs du résumé (`schema_version`). Un attribut n'est renommé ou supprimé qu'en version majeure, après une version où il est signalé obsolète.
- **Carte** : JavaScript sans dépendance ni étape de build ; l'innerHTML ne reçoit que le gabarit fixe, les données passent par textContent (un test le vérifie).
- **Aucune nouvelle dépendance Python.** Le calcul lunaire sera écrit en Python pur. L'image utilise Pillow, dépendance de HA core (confirmé : `Pillow==12.0.0` dans les requirements de HA 2026.2). Police Roboto (OFL) livrée dans `fonts/`, réduite aux caractères latins : la police par défaut de Pillow n'a pas d'accents, et Roboto n'a ni « ᵉ » ni flèches (écrire « 4e »).
- **Notifications** : téléphone = cible admin (entry.data) via `async_notify_admin` ; montre = option séparée (off / full / notice), « notice » seulement si le téléphone a reçu. Entrée sans option de fréquence = « never » (pas de surprise après mise à jour). Anti-doublon dans un `Store` par entrée. Événements toujours émis.
- **Tests de minuterie** : `async_fire_time_changed(hass, dt_util.utcnow(), fire_all=True)` puis `async_block_till_done(wait_background_tasks=True)`, sinon les envois lancés par l'heure ne sont pas attendus.
- **Jamais de méthode `_context` sur une entité** : elle écrase `Entity._context`.
- **Aucune donnée personnelle dans le dépôt public** (ni coordonnées GPS réelles, ni identifiants d'appareil). Commits avec l'adresse GitHub noreply.
- **Mathieu pousse lui-même les commits** (à partir d'un patch ou d'un bundle).
- **Hub SDR** (note 03) : ne rien intégrer avant le feu vert de Mathieu pour Outdoor Brief.

## Formats Marées France (relevés le 2026-11-21)
- Marées : `{date: [[type, "HH:MM", hauteur, coefficient], …]}`, type `tide.high` / `tide.low` / `tide.none` ; heure locale sans fuseau ; nombres en texte ; `---` = absent.
- Coefficients : `{date: [c1, c2]}` sur un an, parfois un seul par jour.
- Entités : heures en UTC, `maree_actuelle` en anglais (`falling` / `rising`). Voir l'annexe du cahier des charges.
- `tests/fixtures/` contient un relevé réel (Port-Louis, 20 au 27 novembre 2026, coefficients sur un an).

## Module commun `admin_phone.py`
- **Référence** : dépôt privé `systemedomotiqueresilient/ha-sdr`. Copié **tel quel**, jamais modifié ici. Le test `test_module_copy_and_versions` vérifie son SHA-256.
- **Convention** : capteur diagnostic `<entry_id>_admin_notify_target`, valeur dans `entry.data["admin_notify_target"]`, envoi par `async_notify_admin`.
- **Version copiée** : 1.3.0 (ha-sdr bdbe0ec, SHA-256 38f74609…8ddf8). Le capteur renvoie `admin_sensor_attributes(cible)` (marqueur `admin_phone_convention`, l'entier 1). L'envoi enrichi vers une entité notify de l'app mobile est fait par `async_notify_admin` avec `data` : aucun contournement local.
- **Manifest** : modèle commun de ha-sdr ; `tools/check_manifest.py` (74310a8) est lancé par un test.
- **Journal (consigne Bug Beacon)** : tout WARNING ou plus du logger `custom_components.outdoor_brief` devient une réparation chez l'utilisateur. Réserver WARNING aux vrais bogues ; une panne d'Open-Meteo ou un cas attendu se journalise en INFO ou DEBUG (un test le vérifie).
- **Synchronisation entre agents** : carnet Evernote « HA Intégrations – Synchro IA » (00 : protocole, 01 : spécification, 02 : journal, à compléter à la fin ; 15 : fiche Outdoor Brief).

## Versions
La version doit être identique dans `manifest.json`, `const.py` (`VERSION`), `VERSION` et `CARD_VERSION` en tête de `frontend/outdoor-brief-card.js`. Un test le vérifie. Tenir à jour `CHANGELOG.md` et `ROADMAP.md`.

## Vérifications
```bash
python3 -m pytest -q --cov          # couverture ≥ 95 % (.coveragerc)
ruff check custom_components/ tests/
python3 tools/iqs_check.py custom_components/outdoor_brief
node --check custom_components/outdoor_brief/frontend/outdoor-brief-card.js
cd ../ha-core && python3 -m script.hassfest --action validate --integration-path ../ha-outdoor-brief/custom_components/outdoor_brief
```

## Liste de fin de version obligatoire (note 00, règle de Mathieu du 2026-12-14)
Une version n'est terminée que lorsque tout ceci est fait dans le même tour de travail que le code (à cocher dans l'entrée de la note 02) :
1. CHANGELOG et versions cohérents partout (manifest, const, VERSION, CARD_VERSION).
2. Fiche du site : src/content/integrations/outdoor-brief.md dans le dépôt systemedomotiqueresilient/sdr-site (version, miseAJour, texte changé, ligne du journal des versions ; listes, pas de tableau). Ne toucher à aucune autre fiche. Plus de fiche Notion ni de fichier MD remis à Mathieu (décision du 2026-12-19).
3. Ligne Outdoor Brief de SUIVI.md dans systemedomotiqueresilient/sdr-suivi-integrations, seulement cette ligne, commit « Outdoor Brief : <changement> », git pull --rebase avant.
4. Entrée dans la note 02 : version, commit, points 2 et 3 faits ou impossibles (accès en écriture refusé : le dire et demander à Mathieu).
5. Bundle avec HEAD et identité Git conforme.
Un changement de statut sans nouvelle version (PR ouverte, étiquetée, fusionnée, refusée, nouvelle exigence de HA) déclenche les points 2 à 4.

## PR au catalogue en revue (note 00, leçons 7 et suivantes)
- Après une demande de changements, la PR passe en brouillon : faire cliquer « Ready for review » par Mathieu.
- Après chaque demande de changements et chaque fusion d'une autre PR SDR, faire vérifier par Mathieu sur la page de la PR : pas en brouillon, pas de conflit dans « Merge info », contrôles au vert. GitHub ne notifie pas les conflits.
- « This branch is out-of-date with the base branch » est sans conséquence : ne pas cliquer « Update branch », ne pas fusionner master dans la branche (hacs-bot le déconseille) sauf demande d'un mainteneur.
- Conflit : rebase dans le clone du fork de hacs/default (jamais dans ce dépôt), git diff upstream/master...HEAD = 1 fichier, 1 ligne, push --force-with-lease, sans commentaire.
- Un commit de documentation seule (sans code, manifest ni release) peut partir sur main pendant la revue.

## Plus tard
- Garde de tests « aucun accès disque sur la boucle » d'Entity Brief, si un accès disque apparaît.
- Outdoor Brief n'embarque pas hub_sdr : rien à recopier tant qu'il n'est pas une brique du Hub.
- Barème de qualité niveau or : voir la ROADMAP (Idées).

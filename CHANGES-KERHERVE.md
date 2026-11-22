# Orange Maison Protégée — version Kerherve (2.2.13.2)

Basée sur [Identity-labs/ha-maison-protegee2](https://github.com/Identity-labs/ha-maison-protegee2) v2.2.13 (licence d'origine conservée).
Même domaine `maison_protegee` : les entités existantes sont conservées.

## Corrections
- **Réauthentification (2.2.13.2)** : quand Orange refuse le mot de passe, Home Assistant propose désormais « Reconnecter » et ne demande que le nouveau mot de passe (l'original renvoyait vers l'ajout d'un compte, qui s'arrêtait sur « Déjà configuré »). Une panne réseau au démarrage fait réessayer l'intégration au lieu de la laisser en échec.
- **Coordinateurs (2.2.13.2)** : l'entrée de configuration leur est passée explicitement (obligatoire dans les versions récentes de Home Assistant).
- **Traduction anglaise (2.2.13.2)** : ajout de `translations/en.json`.
- **Alarme déclenchée** : tout statut de la passerelle autre que `active` / `inactive` passe le panneau en `triggered` (l'original ne connaissait qu'armée / désarmée).
- **Type d'événement** : « Alarme désactivée » était classé `arm` (le mot « activ » était testé avant « désactiv »). Nouveaux types : `intrusion`, `fire`, `arm`, `disarm`, `unknown`.
- **Options enfin prises en compte** : l'original enregistrait les options (groupes d'entités, nouveau mot de passe) sans jamais les relire, et ne rechargeait pas l'intégration.

## Ajouts
- Réglage des intervalles d'interrogation dans les options : état de l'alarme (15–600 s), journal (20–900 s), équipements (60–3600 s).
- Événement `maison_protegee_event` : nouveau champ `raw_type` (texte brut d'Orange).

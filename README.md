Projet – Traitement et Visualisation des Données Clients


Fait par HABRAN Karl et CUNY Felix

----------------
Objectif

Ce projet a pour objectif de concevoir un pipeline complet de traitement de données permettant l’anonymisation (RGPD), le nettoyage, la transformation et la visualisation de données clients issues d’un contexte e-commerce.

Le pipeline est automatisé via Apache NiFi, le traitement est réalisé en Python, et la visualisation finale est effectuée avec Power BI.

-------------------------
Contenu du dépôt



------ pipeline.py
Script Python réalisant :

la pseudonymisation des données sensibles (RGPD),

le nettoyage des données,

la transformation et l’enrichissement des données,

la génération d’une sortie CSV compatible Power BI.
Le script fonctionne via STDIN / STDOUT et n’écrit aucun fichier local.

------ NiFi_Flow.json
Export du pipeline Apache NiFi intégrant le script Python via le processor ExecuteStreamCommand.

------ Capture pipeline.jpg
Capture d’écran du pipeline NiFi finalisé.

------ Bilan de performance & Profil clients.pbix
Tableau de bord Power BI permettant d’analyser les ventes et les comportements clients.


----------------------------------------------------------------------------------------
Pipeline de traitement

Lecture du fichier de données brut via Apache NiFi

Exécution du script Python pour :

pseudonymisation des données sensibles,

suppression des informations personnelles inutiles,

correction des valeurs manquantes,

harmonisation des formats (dates, numériques),

création de nouvelles colonnes analytiques

Export des données nettoyées au format CSV

Import et visualisation dans Power BI

----------------------------------------------------------------------------------------

Conformité RGPD

Les données personnelles sont traitées conformément au RGPD :

Les identifiants directs (nom, email, etc.) sont pseudonymisés par hachage irréversible.

Les données trop sensibles sont supprimées.

Une clé pseudonyme unique permet l’analyse sans identification directe des individus.



----------------------------------------------------------------------------------------

Technologies utilisées

Python (pandas)

Apache NiFi

Power BI

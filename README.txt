SIMULATEUR LLM — mise à jour v16

À appliquer au dépôt techno-melh-xyz/simulateur-llm (index.html version 15).

1. Téléchargez le ZIP de votre dépôt GitHub (Code > Download ZIP), puis décompressez-le.
2. Décompressez cette archive dans le dossier où se trouvent index.html et worker.js.
3. Dans ce dossier, ouvrez PowerShell, puis exécutez :
   py -3 mettre_a_jour.py index.html
   (ou python mettre_a_jour.py index.html)
   Python 3 est nécessaire. Le script crée une sauvegarde index.html.v15.bak.
4. Remplacez uniquement index.html dans votre dépôt GitHub par le fichier mis à jour.
   Ne publiez ni la sauvegarde ni les fichiers de l'outil de mise à jour.
   worker.js reste inchangé. Aucun jeton API n'est inclus.
5. Attendez la publication GitHub Pages et actualisez la page.

OpenRouter : sélectionnez le mode distant OpenRouter, entrez votre clé personnelle,
actualisez le catalogue et choisissez un modèle. Le filtre logprobs + top_logprobs
est déclaratif et ne garantit pas le résultat d'une génération. La clé reste dans
la page ouverte et n'est pas enregistrée dans le navigateur. Réservé aux démonstrations
enseignant. Aucun appel automatique de génération ni de deuxième génération en cas d'échec.
Les modèles sont proposés en conversation uniquement sur OpenRouter.

Hugging Face : choisissez le modèle puis l'hébergeur disponible pour le mode choisi.
Les modèles Llama et Qwen Base ont été ajoutés comme candidats à tester ; leur présence
sur le Hub ne garantit pas un hébergement distant. En mode Base, details et top_n_tokens
sont demandés. En mode Instruct, logprobs et top_logprobs sont demandés. La demande reste
possible en mode glouton. Si le fournisseur refuse ces paramètres, désactivez l'option
probabilités et relancez manuellement (nouvelle requête éventuellement facturée).

Featherless : demande maintenue en mode Base et Instruct, même à température 0.
La probabilité du token choisi est affichée même sans liste d'alternatives. En l'absence
de données, aucun pourcentage n'est inventé. Les limites de l'API demeurent.

Contrôles : syntaxe de l'extension JavaScript et de l'utilitaire Python vérifiée.
Le dépôt a été consulté via le web, mais le téléchargement brut vers l'environnement de
travail a échoué. L'application de la mise à jour au fichier complet et les générations
réelles restent à tester. Si un motif du code a changé, l'outil s'arrête avant toute
écriture et signale le motif incompatible. Aucun commit n'a été envoyé au dépôt.

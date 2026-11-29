LABORATOIRE DES MODÈLES DE LANGAGE — VERSION 17

Installation (GitHub Pages)
1. Extraire l'archive complète.
2. Déposer index.html, app.js, worker.js et README.txt à la racine du dépôt
   techno-melh-xyz/simulateur-llm, sur sa branche de publication.
3. Valider les modifications et actualiser le site après le déploiement.
Aucune compilation ni script Python nécessaire. Cette version part de l'archive
V16 complète ; elle conserve les mécanismes de génération existants.

Catalogue général
- 16 configurations initiales : 3 WebGPU, 5 Hugging Face, 8 Featherless AI.
- Choisir directement dans le catalogue général ; le fournisseur est sélectionné
  automatiquement. Le tableau comparatif reprend les mêmes champs pour tous.
- Choisir OpenRouter dans « Mode d'exécution », actualiser le catalogue si besoin,
  rechercher un modèle, puis cliquer sur « Ajouter au catalogue général ».
- Le filtre logprobs ne filtre que le catalogue à importer, pas les modèles
  déjà sélectionnés. Un modèle est importé une seule fois par identifiant.
- Les modèles importés restent dans localStorage sur le navigateur et l'origine
  courants. Aucun enregistrement sur GitHub, aucun partage entre ordinateurs.
  Les clés API ne font pas partie du catalogue. Les règles de stockage des clés
  de la V16 restent inchangées (Featherless : mémorisation facultative non chiffrée).
- Pour retirer un modèle importé, ouvrir sa fiche et choisir « Retirer du
  catalogue général ». Les modèles initiaux ne sont pas retirés.

Fiches techniques
- Architecture, ouverture, paramètres, couches, licence, vocabulaire, année,
  organisation, langue, pays, stockage théorique et mémoire estimée.
- OpenRouter : tarifs déclarés, contexte et capacités déclarées sont importés et
  rafraîchis à l'actualisation du catalogue. Une correspondance exacte avec un
  modèle connu permet de réutiliser sa fiche. Les autres champs peuvent être
  complétés via le bouton de recherche du dépôt Hugging Face officiel (si son
  identifiant est connu), puis vérifiés et enregistrés. Ne pas confondre la date
  d'ajout à un catalogue ou la création d'un dépôt avec la publication du modèle.
- Ouverture : poids accessibles ne signifie pas automatiquement open source.
  La licence et la disponibilité des informations d'entraînement doivent être
  vérifiées. Aucun classement automatique en open source à partir de la licence.
- Champs non confirmés : « Non communiqué ». Les valeurs saisies manuellement
  pour les modèles importés sont enregistrées dans ce navigateur.

Stockage et mémoire
- Estimation décimale en Go : N paramètres × précision (bits) / 8 / 10^9.
- Précision commune sélectionnable : 4, 8, 16 ou 32 bits. Ce réglage ne modifie
  ni la quantification réelle du serveur ni celle choisie par WebGPU.
- Si les dimensions KV sont connues : cache KV 16 bits pour une séquence de
  2048 tokens maximum (1024 pour GPT-2). Sinon, poids seuls, sous hypothèse
  de résidence intégrale en mémoire. Pas de garantie de compatibilité matérielle.
- Hors activations, buffers, métadonnées de quantification, allocations du moteur.
  Pour les MoE, stockage des poids totaux, pas uniquement des experts actifs.
  Le déchargement CPU/disque peut changer la mémoire GPU requise.
- Après chargement local, affichage du volume des fichiers contrôlés par le worker
  et de la quantification effectivement choisie (limite de téléchargement 1 Go).

Sources de référence
https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties
https://huggingface.co/openai-community/gpt2
https://huggingface.co/meta-llama/Llama-3.1-8B
https://huggingface.co/Qwen/Qwen2.5-7B
https://huggingface.co/Qwen/Qwen2.5-0.5B
https://huggingface.co/google/gemma-3-4b-it
https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
https://huggingface.co/docs/transformers/main/llm_optims
https://opensource.org/ai/open-source-ai-definition
Les caractéristiques héritées de V16 et celles des dérivés restent à vérifier
auprès de leurs auteurs respectifs. DeepSeek : nombre de paramètres affiché
selon les tenseurs du dépôt HF ; le backbone annoncé est de 552 milliards.

Tests V17 : syntaxe app.js et worker.js ; Chromium par injection directe de
l'interface et des scripts, avec fetch et localStorage simulés. Vérification des
16 configurations, calcul de taille, import OpenRouter, absence de doublons,
génération et coût simulés, enrichissement HF, persistance simulée et suppression.
Navigation réelle bloquée par l'environnement de test ; déploiement GitHub,
APIs authentifiées, persistance réelle, OAuth et GPU réel restent à tester.

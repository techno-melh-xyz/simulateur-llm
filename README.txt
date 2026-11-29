LABORATOIRE DES MODÈLES DE LANGAGE — VERSION 16

Déploiement GitHub Pages
1. Extraire cette archive.
2. Dans le dépôt techno-melh-xyz/simulateur-llm (branche main), remplacer
   index.html et worker.js, et ajouter app.js au même niveau.
3. Valider les trois fichiers. Actualiser le site après le déploiement Pages.
   Aucun script Python ni compilation n'est nécessaire.

Cette version est une reconstitution à partir du code consultable du dépôt v15,
avec les améliorations v16 intégrées dans app.js. Elle ne constitue pas une copie
binaire du dépôt original (téléchargement direct indisponible).

Fonctionnalités : WebGPU (3 modèles, limite de téléchargement 1 Go), Hugging Face
(5 modèles dont deux Base à tester), Featherless (8 modèles), OpenRouter
(catalogue dynamique, filtre logprobs et top_logprobs). OAuth Hugging Face est
configuré pour le site GitHub Pages d'origine ; une clé API temporaire est aussi
possible. Featherless conserve l'option de mémorisation locale non chiffrée.
Ne pas partager les clés ou utiliser une clé commune dans une classe.
Les probabilités API et les coûts ne sont affichés que si retournés par l'API.
Les tarifs OpenRouter par modèle sont obtenus dans son catalogue. Un tarif absent
ou un coût non communiqué n'est jamais assimilé à zéro.

Dépendances distantes : Transformers.js 3.7.2, HF Inference v4, fichiers ONNX et
API des fournisseurs. HTTPS et accès Internet nécessaires. Compatibilité des
modèles et logprobs dépendante des fournisseurs. Aucune clé réelle fournie.

Vérifications : syntaxe JavaScript des deux scripts ; essai Chromium par injection
locale avec réponses API simulées (sélection des fournisseurs, catalogue OpenRouter,
logprobs à température 0, coût et probabilités). Navigation réelle et appels
API authentifiés non testés ; exécution WebGPU réelle non testée.

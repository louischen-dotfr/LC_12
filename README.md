# CheckItAI - Extraction de données multimodales

## Objectif

Le projet collecte des publications textuelles et multimodales afin d'étudier la désinformation. Les articles sans image restent inclus pour l'analyse du texte ; les publications avec image sont analysées en complément selon l'authenticité, le contexte et la cohérence texte-image.

Une publication peut être trompeuse même si son texte est correct : l'image peut être manipulée, générée par IA ou sortie de son contexte.

## Architecture du projet

```text
src/
├── main.py
├── config.py
├── models.py
├── collectors/
│   ├── newsapi_collector.py
│   ├── rss_collector.py
│   └── website_collector.py
└── utils/
    ├── logging_config.py
    ├── normalization.py
    ├── validation.py
    ├── downloader.py
    └── storage.py
```

### Rôle des modules

- `collectors/` : collecte des données depuis chaque source ;
- `utils/normalization.py` : conversion vers un schéma commun ;
- `utils/validation.py` : vérification du texte, de l'URL et de l'image ;
- `utils/downloader.py` : téléchargement et validation des images ;
- `utils/storage.py` : sauvegarde en JSONL, CSV ou Parquet ;
- `utils/logging_config.py` : configuration des logs ;
- `config.py` : paramètres et variables d'environnement ;
- `main.py` : orchestration complète du pipeline.

## Types de publications

Le pipeline conserve deux types d'entrées :

```text
modality = text_only   # texte sans image exploitable
modality = text_image  # texte et image associés
```

Les champs visuels prennent la valeur `null` ou `not_applicable` pour une publication `text_only`.

## Annotations prévues

```text
text_label: real | fake | unknown
image_label: authentic | manipulated | ai_generated | not_applicable | unknown
context_label: relevant | out_of_context | not_applicable | unknown
text_image_relation: coherent | incoherent | not_applicable | unknown
global_label: reliable | misleading_multimodal | fake | unknown
```

## Sources et méthodes

- NewsAPI ou NewsData.io : API REST avec `requests` ;
- Euronews : flux MRSS officiels avec `feedparser` ;
- site autorisant le scraping : `BeautifulSoup` ou `Scrapy`.

Les canaux officiels sont privilégiés. Le scraping n'est utilisé qu'après vérification de `robots.txt`, des conditions d'utilisation et des limites de fréquence.

Les sources RSS et les sites sont centralisés dans `config/sources.toml`. Le fichier `config/sources.example.toml` fournit la structure attendue. Il faut remplacer les URLs d'exemple par des flux et sites réellement autorisés avant l'exécution.

Les flux actuellement configurés sont Euronews Monde, Business, Santé et BBC News. Wikinews France est déclaré comme site HTML autorisé, mais ses URLs d'articles doivent être ajoutées après vérification de la licence de chaque image. FakeNewsNet est également déclaré dans `dataset_sources` comme source de données annotées pour l'entraînement et l'évaluation. Il ne sera pas collecté à chaque exécution du pipeline RSS : il devra être chargé par un module de dataset séparé. NewsData.io est une alternative possible à NewsAPI pour comparer les résultats d'API.

Les sites de fact-checking sont documentés dans `fact_check_sources`, mais désactivés pour le scraping automatisé tant qu'une autorisation ou une méthode d'accès officielle n'est pas disponible. AFP Factuel interdit notamment l'extraction automatisée sans autorisation écrite ; les contenus du Monde, de PolitiFact et de Snopes sont également soumis à des restrictions de reproduction.

```toml
[[rss_feeds]]
name = "nom_du_media"
url = "https://media.fr/flux.rss"
language = "fr"
authorized = true
```

Un flux dont `authorized` vaut `false` est ignoré par le pipeline. Les clés API restent dans `.env` et ne sont pas placées dans le fichier des sources.

## Données de sortie

Les publications normalisées sont enregistrées dans `data/raw/` au format JSONL. Les images valides sont stockées dans `data/images/` et les logs dans `data/logs/`.

Exemple de publication :

```json
{
  "id": "newsapi_001",
  "source": "newsapi",
  "title": "Titre de l'article",
  "text": "Résumé ou contenu disponible",
  "image_url": null,
  "local_image_path": null,
  "article_url": "https://example.com/article",
  "published_at": "2026-12-27T10:00:00Z",
  "domain": "example.com",
  "language": "fr",
  "modality": "text_only",
  "label": null,
  "label_source": null,
  "extraction_method": "api"
}
```

## Logging

Le pipeline écrit les logs dans `data/logs/extraction.log` et les affiche également dans le terminal. Les événements suivis sont notamment :

- début et fin du pipeline ;
- appel de chaque source et code HTTP ;
- nombre de publications récupérées ;
- nombre d'articles `text_only` et `text_image` ;
- publications rejetées et raisons du rejet ;
- erreurs réseau et erreurs de téléchargement d'images.

Les clés API et le contenu complet des publications ne sont jamais écrits dans les logs.

## Configuration et exécution

Les secrets sont placés dans `.env` et ne doivent pas être versionnés :

```text
NEWS_API_KEY=votre_cle
NEWS_QUERY=actualité
NEWS_LANGUAGE=fr
REQUEST_TIMEOUT=15
```

Lancement du pipeline :

```bash
python src/main.py
```

Le pipeline doit pouvoir s'exécuter sans intervention manuelle, gérer les erreurs et conserver les articles textuels même lorsqu'aucune image n'est disponible.

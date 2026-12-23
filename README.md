## Objectif multimodal

Le projet collecte des publications textuelles et multimodales afin d’étudier la désinformation sous plusieurs angles. Les articles sans image restent inclus pour l’analyse du texte ; les publications avec image sont analysées en complément selon l’authenticité, le contexte et la cohérence texte-image.

Une publication peut donc être trompeuse même si son texte est correct : l’image peut être manipulée, générée par IA ou sortie de son contexte. Les valeurs d’annotation prévues sont notamment :

```text
text_label: real | fake | unknown
image_label: authentic | manipulated | ai_generated | not_applicable | unknown
context_label: relevant | out_of_context | not_applicable | unknown
text_image_relation: coherent | incoherent | not_applicable | unknown
global_label: reliable | misleading_multimodal | fake | unknown
modality: text_only | text_image
```

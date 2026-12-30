# Guide

Cloud Security Cosmographer sert son interface sur le port 8103. Démarrer avec **python app.py**. Arrêter avec Ctrl+C.

Lancer les tests avec **python -m unittest -v**. Le point d’entrée est **app.py**. Les projets dynamiques utilisent **base.py** pour le transport HTTP et le rendu HTML. La variable **PORT** permet de choisir le port avant le lancement.

## Conteneur facultatif

Construire avec **docker compose build** et démarrer avec **docker compose up**. L’adresse publiée est 127.0.0.1:8103. La construction nécessite l’image de base Python. Recette préparée pour validation ultérieure.

## Contrôles de démonstration

| ID | Ressource | Configuration signalée |
|---|---|---|
| IAM-01 | Politique | Action générique |
| IAM-02 | Politique | Ressource générique |
| IAM-03 | Utilisateur IAM | MFA désactivée |
| IAM-04 | Rôle IAM | Relation de confiance ouverte |
| NET-01 | Security Group | Règle SSH ouverte à Internet |
| NET-02 | Security Group | Règle RDP ouverte à Internet |
| EC2-01 | Instance EC2 | Adresse IP publique |
| EC2-02 | Instance EC2 | IMDSv1 autorisé |
| S3-01 | Bucket S3 | Blocage des accès publics incomplet |
| S3-02 | Bucket S3 | Versionnage désactivé |

Les booléens expriment des décisions déjà normalisées, à partir de fixtures synthétiques.
Un futur collecteur peut fournir les mêmes tuples typés à la fonction audit, avant
d’ajouter une gestion explicite des états inconnus. Le contrôle EC2-01 requiert
une interprétation en contexte pour un service volontairement public.

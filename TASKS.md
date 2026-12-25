# Répartition du travail

Projet DevOps en binôme : une API To-Do List en Python (FastAPI).

Règle : une issue, une branche et une pull request par tâche.
L'autre personne relit la pull request avant la fusion.

## Personne 1 (Fatma-Hassine)

| Ordre | Tâche | Dépend de |
|---|---|---|
| 1 | Base du projet : ajouter et afficher les tâches, tests | - |
| 2 | Dockerfile | Tâche 1 |
| 3 | Métriques Prometheus sur `/metrics` | Tâche 1 |
| 4 | GitHub Actions : flake8, build et tests | Tâche 2 |
| 5 | Scan SAST et Gitleaks | Tâche 4 |
| 6 | Tableau de bord Grafana | Docker Compose (personne 2) |
| 7 | Kubernetes : `deployment.yaml` avec rolling update | `/health` (personne 2) |

## Personne 2

| Ordre | Tâche | Dépend de |
|---|---|---|
| 1 | Modifier et supprimer les tâches, `/health`, tests | Base (personne 1) |
| 2 | Logs JSON et traces OpenTelemetry | Base (personne 1) |
| 3 | Docker Compose et image sur Docker Hub | Dockerfile (personne 1) |
| 4 | Scan DAST de l'API en marche | Tâche 1 |
| 5 | Kubernetes : `service.yaml` et `configmap.yaml` | Test complet après `deployment.yaml` |
| 6 | GitHub Actions : publication et déploiement sur Kind | CI et `deployment.yaml` (personne 1) |

## À deux

README, architecture, leçons apprises et présentation.
Dans le rapport, chacun rédige les parties qu'il a faites.

## Conventions

- Branche courte : `feat/1-add-list-tasks` (type, numéro d'issue, sujet).
- Commit à l'impératif, 50 caractères maximum : `feat: add task creation (#1)`.
- Le code de l'API (`app/`) reste sous 150 lignes au total.
- Relecture bienveillante, avec un niveau : `Nit`, `Optional` ou `FYI`.

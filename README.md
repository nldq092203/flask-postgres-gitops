# Flask + Postgres (GitOps)

Repo minimal pour l'Exercice 14 :
- `app/` : application Flask (image Docker)
- `k8s/` : manifests Kubernetes (Postgres + Flask + Ingress)
- `argo-app-definition.yaml` : Application Argo CD
- `.github/workflows/dockerhub-build-push.yml` : build & push DockerHub

## Variables à adapter
- Image DockerHub dans `k8s/flask-app.yaml` : `DOCKERHUB_USERNAME/flask-app:latest`
- Repo Git dans `argo-app-definition.yaml` : `https://github.com/<USER>/<REPO>.git`


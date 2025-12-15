# Counter FastAPI

L'objectif est de créer une application permettant d'incrémenter et décrémenter un compteur stocké en base de données.

## Publication de l’image Docker

Publication de l'image Docker de l'application sur Docker Hub :

```bash
docker build -t jermgn/counter-fastapi:latest .
docker push jermgn/counter-fastapi:latest
```
> L'image publique est compilée pour ARM (Mac) uniquement.
> Pour builder l'image pour differentes architecture utiliser la commande :

```
docker buildx build --platform linux/amd64,linux/arm -t jermgn/counter-fastapi:latest .
```
## Scan avec Scout

Analyse de mon image avec Docker Scout et génération du rapport :

```bash
docker scout cves \
  --format markdown \
  --output scout-report.md.html \
  counter-fastapi-api:latest
```

## Build

Construction des images Docker + PostgreSQL :

```bash
docker compose build
```

## Run

Lancement de l’application et de la base de données :

```bash
docker compose up
```

L'application est disponible ici : http://localhost:8000

## Comments

- L’application permet d’incrémenter et décrémenter un compteur stocké en base de données
- Les données sont persistées grâce à l’utilisation d’un volume Docker pour PostgreSQL
- Utilisation d'un build multi-stage dans le Dockerfile
- Le scan de sécurité avec Docker Scout n’a révélé aucune vulnérabilité critique
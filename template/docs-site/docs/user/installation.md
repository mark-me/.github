---
icon: lucide/download
---

# Installation

You need [Docker](https://docs.docker.com/get-started/get-docker/).

```bash
docker run -d --name my-app -p 127.0.0.1:5000:5000 ghcr.io/mark-me/my-app:latest
```

Then open <http://localhost:5000>. Only the computer it runs on can reach it; put a proxy with HTTPS before it to open it to others.

[docker-compose.yml](https://github.com/mark-me/my-app/blob/main/docker/docker-compose.yml) is an example for Docker Compose, with the container shielded further.

## Settings

| Variable | What it does | Default |
| -------- | ------------ | ------- |
| `MY_APP_PORT` | The port, when you run the app without Docker | `5000` |

## Updating

```bash
docker pull ghcr.io/mark-me/my-app:latest
docker rm -f my-app
```

Then run it again as above. The [changelog](https://mark-me.github.io/my-app/project/changelog/) says what is new.

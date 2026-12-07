# Team-work-devops-project

## Run with Docker

You need [Docker](https://docs.docker.com/get-docker/) installed.

Build the image from the project folder:

```bash
docker build -t findit-needit .
```

Run the container:

```bash
docker run --rm -p 8000:8000 findit-needit
```

Then open <http://localhost:8000> in your browser. The container applies the
migrations when it starts. Press `Ctrl+C` to stop it.

The SQLite database lives inside the container, so accounts and data are lost
when the container is removed. To create an admin account, run this in another
terminal while the container is running:

```bash
docker exec -it $(docker ps -q --filter ancestor=findit-needit) python manage.py createsuperuser
```

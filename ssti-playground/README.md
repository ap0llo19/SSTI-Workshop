# SSTI Playground

A hands-on demonstration of Server-Side Template Injection (SSTI) in Python using Flask and Jinja2, created for the **Breaking Python Templates: From Injection to Exploitation** workshop.

> [!WARNING]
> This application is intentionally vulnerable. Run it only in a local, isolated learning environment. Do not expose it to the internet or other untrusted users. Docker is recommended over running the vulnerable application directly on your host.

## Getting started

Open a terminal in the `ssti-playground` directory (the directory containing `app.py` and `Dockerfile`). Choose one of the following setup methods.

## Option 1: Run with Docker (recommended)

### Prerequisites

- Docker installed and running (Docker Engine or Docker Desktop)

### Automated setup (Linux/macOS)

Make the provided setup script executable:

```bash
chmod +x setup.sh
```

Run the setup script:

```bash
./setup.sh
```

The script builds the Docker image and starts the container in the background. It also replaces any existing container with the name `ssti-playground`, allowing you to rebuild the application after making changes.

Open your browser and visit [http://127.0.0.1:1338](http://127.0.0.1:1338).

### Manual setup

Build the Docker image:

```bash
docker build -t ssti-playground .
```

Start the container:

```bash
docker run -d --name ssti-playground -p 127.0.0.1:1338:1338 ssti-playground
```

Open your browser and visit [http://127.0.0.1:1338](http://127.0.0.1:1338).

The port is published on localhost only. No Docker Compose is required.

### Manage the container

View the application logs:

```bash
docker logs -f ssti-playground
```

Stop the container:

```bash
docker stop ssti-playground
```

Start it again:

```bash
docker start ssti-playground
```

Stop and remove the container when you no longer need it:

```bash
docker rm -f ssti-playground
```

## Option 2: Run with Python and a virtual environment

### Prerequisites

- Python 3.12 (recommended, matching the Docker image)
- pip and the Python `venv` module

### Linux / macOS

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows (PowerShell)

Create and activate a virtual environment:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, you can install the dependencies and start the application using the virtual environment directly instead:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

### Install dependencies and start the application

If you activated the virtual environment, run:

```bash
python -m pip install -r requirements.txt
python app.py
```

Open your browser and visit [http://127.0.0.1:1338](http://127.0.0.1:1338).

Press `Ctrl+C` to stop the application. To leave an activated virtual environment, run:

```bash
deactivate
```

If Docker is already using port 1338, stop the container before starting the Python version.

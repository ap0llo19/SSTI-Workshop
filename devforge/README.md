# DevForge

A self-paced Server-Side Template Injection (SSTI) challenge created for the **Breaking Python Templates: From Injection to Exploitation** workshop. Apply the knowledge gained during the workshop to a developer portal and work towards retrieving the challenge flag.

> [!WARNING]
> This application is intentionally vulnerable. Run it only in a local, isolated learning environment. Do not expose it to the internet or other untrusted users. Docker is recommended over running the vulnerable application directly on your host.

## Getting started

Open a terminal in the `devforge` directory (the directory containing `app.py` and `Dockerfile`). Choose one of the following setup methods.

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

The script builds the Docker image and starts the container in the background. It also replaces any existing container with the name `devforge`, allowing you to rebuild the application after making changes.

Open your browser and visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

### Manual setup

Build the Docker image:

```bash
docker build -t devforge .
```

Start the container:

```bash
docker run -d --name devforge -p 127.0.0.1:5000:5000 devforge
```

Open your browser and visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

The port is published on localhost only. No Docker Compose is required.

### Manage the container

View the application logs:

```bash
docker logs -f devforge
```

Stop the container:

```bash
docker stop devforge
```

Start it again:

```bash
docker start devforge
```

Stop and remove the container when you no longer need it:

```bash
docker rm -f devforge
```

> [!NOTE]
> DevForge stores registered accounts and banner changes in memory. Restarting the application resets it to its initial state.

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
.\.venv\Scripts\python.exe -m flask --app app run --host 127.0.0.1 --port 5000
```

### Install dependencies and start the application

If you activated the virtual environment, run:

```bash
python -m pip install -r requirements.txt
python -m flask --app app run --host 127.0.0.1 --port 5000
```

The Flask CLI explicitly binds the application to localhost without changing `app.py`.

Open your browser and visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

Press `Ctrl+C` to stop the application. To leave an activated virtual environment, run:

```bash
deactivate
```

If Docker is already using port 5000, stop the container before starting the Python version.

> [!NOTE]
> In the Docker environment, the flag is placed at `/flag.txt`. When running with a virtual environment, the provided `flag.txt` remains in the `devforge` directory. Do not copy it to the root of your host filesystem.

\# Python Flask App — Local Setup, Git \& Docker Guide



A simple Python Flask web application demonstrating local testing, Git version control, Docker image creation, containerization, and `docker exec` container inspection on Windows (PowerShell).



\---



\## Project Structure



```text

pythondockersimple/

├── app.py

├── requirementsflask.txt

├── Dockerfile

└── README.md

```



\---



\## 1. Create Project Folder and Files (PowerShell)



\*\*Step 1.1: Create and navigate into the project directory:\*\*

```powershell

mkdir pythondockersimple

cd pythondockersimple

```



\*\*Step 1.2: Create `app.py` (Flask Application Code):\*\*

```powershell

@"

import socket

from flask import Flask



app = Flask(\_\_name\_\_)



@app.route("/")

def home():

&#x20;   hostname = socket.gethostname()

&#x20;   return f"Hello! This Python application is running inside container, Implemented by FAISAL: {hostname}\\n"



if \_\_name\_\_ == "\_\_main\_\_":

&#x20;   # 0.0.0.0 makes the server accessible outside the container

&#x20;   app.run(host="0.0.0.0", port=5000)

"@ | Out-File -FilePath app.py -Encoding utf8

```



\*\*Step 1.3: Create `requirementsflask.txt` (Dependencies):\*\*

```powershell

"Flask==3.1.0" | Out-File -FilePath requirementsflask.txt -Encoding ascii

```



\*\*Step 1.4: Create `Dockerfile` (No file extension):\*\*

```powershell

@"

FROM python:3.9-slim

WORKDIR /app

COPY requirementsflask.txt .

RUN pip install --no-cache-dir -r requirementsflask.txt

COPY app.py .

EXPOSE 5000

CMD \["python", "app.py"]

"@ | Out-File -FilePath Dockerfile -Encoding ascii

```



\*\*Step 1.5: Verify files in the directory:\*\*

```powershell

ls

```



\---



\## 2. Test the Python Application Locally



\*\*Step 2.1: Install Flask dependency:\*\*

```powershell

py -m pip install -r requirementsflask.txt

```



\*\*Step 2.2: Run the Flask server locally:\*\*

```powershell

py app.py

```



\*\*Step 2.3: Verify in Browser:\*\*

\* Open `http://127.0.0.1:5000` or `http://localhost:5000` in your browser.

\* Output displays your Windows hostname (`DESKTOP-BHLFCG1`).

\* Press `Ctrl + C` in PowerShell to stop the local server when finished.



\---



\## 3. Push Project to GitHub (Git Commands)



\*\*Step 3.1: Initialize Git repository and stage all files:\*\*

```powershell

git init

git add .

git status

```



\*\*Step 3.2: Commit the staged files:\*\*

```powershell

git commit -m "PythonSimpleFlaskApp"

```



\*\*Step 3.3: Rename branch to `main`, link GitHub repository, and push:\*\*

```powershell

git branch -M main

git remote add origin https://github.com

git push -u origin main

```



\*\*Step 3.4: Pushing future updates (after updating `README.md` or code):\*\*

```powershell

git add .

git commit -m "Update README.md"

git push

```



\---



\## 4. Build Docker Image and Run Container



\*\*Step 4.1: Build the Docker image (ensure Docker Desktop is running):\*\*

```powershell

docker build -t pythonsimple-faisal:1.1 .

```



\*\*Step 4.2: Verify the image was created:\*\*

```powershell

docker images

```



\*\*Step 4.3: Run the image as a background container:\*\*

> \*\*Important:\*\* Always place `-p 8080:5000` \*\*before\*\* the image name so Docker maps host port `8080` to container port `5000` (where Flask listens). Placing `-p` after the image name passes it as a container command instead of a port option.



```powershell

docker run -d --name pythonc1 -p 8080:5000 pythonsimple-faisal:1.1

```



\*\*Step 4.4: Verify in Browser:\*\*

\* Open `http://localhost:8080` in your browser.

\* The hostname displayed will now match your Docker container ID (e.g., `ed1c642c4903`).



\---



\## 5. Inspect Inside the Running Container (`docker exec`)



Enter an interactive Bash shell inside the running container:

```powershell

docker exec -it pythonc1 /bin/bash

```



Useful commands to run inside the container (`root@<container-id>:/app#`):

```bash

ls -la              # List files inside /app

pwd                 # Confirm current working directory (/app)

cat app.py          # View application source code

hostname            # Print the container ID

env                 # View container environment variables

pip list            # List installed Python packages (Flask 3.1.0)

python --version    # Check Python version (Python 3.9.25)

df -h               # Check container disk usage

exit                # Exit container shell without stopping the container

```



\---



\## 6. Useful Container Management \& Cleanup Commands



```powershell

\# View running containers

docker ps



\# View all containers (including stopped)

docker ps -a



\# View container logs

docker logs pythonc1



\# Stop the running container

docker stop pythonc1



\# Remove the stopped container

docker rm pythonc1



\# Remove the Docker image (optional)

docker rmi pythonsimple-faisal:1.1

```




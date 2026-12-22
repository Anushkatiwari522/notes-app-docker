A small notes app. real learning is how a 3-tier application can be packaged and run with Docker and Docker Compose.

Project Structure

notes-app-docker/
├── docker-compose.yml     # starts and connects all 3 containers
├── .env.example           # example settings (copy to .env)
├── backend/
│   ├── Dockerfile         # how to build the backend image
│   ├── app.py             # the Flask API
│   └── requirements.txt   # Python libraries
└── client/
    ├── Dockerfile         # builds React, then serves it with NGINX
    ├── nginx.conf         # serves the site and forwards /api to the backend
    ├── package.json
    ├── vite.config.js
    ├── index.html
    └── src/               # React code (App.jsx, main.jsx, styles.css)
		
Commands I used :

docker --version

docker compose version

git --version

mkdir -p ~/notes-app/backend ~/notes-app/client/src

cd ~/notes-app

cat > backend/app.py <<'EOF' ... EOF        # same pattern for every file 

find . -type f -not -path "./client/node_modules/*" | sort


docker compose config

docker compose up -d --build

docker compose ps

docker inspect --format '{{.Name}} {{.State.Health.Status}}' notes-db notes-backend notes-frontend

curl http://localhost:8080/api/health


docker network ls | grep notes ; docker volume ls | grep notes     # network and volume

docker port notes-db ; ss -tln | grep 3306                         # database is private

docker compose exec backend env | grep DB_                         # environment variables

docker compose logs --tail=30 backend                              # logs

docker exec notes-backend sh -c 'kill 1'                           # restart policy

docker inspect --format 'RestartCount={{.RestartCount}}' notes-backend

*******health check failure and recovery persistence test is still left ******

USE OF AI :

*Broke the assignment into steps and proposed the architecture

*Creating the 3-tier application and explaining each file so that I can create docker file and build network

*gave .env file, requirement file etc.

*Troubleshooting where error occured

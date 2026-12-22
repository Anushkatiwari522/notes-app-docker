# Stage 1: build the React app
FROM node:20-alpine AS build
WORKDIR /client
COPY package.json ./
RUN npm install
COPY . .
RUN npm run build

# Stage 2: serve the static files with NGINX
FROM nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /client/dist /usr/share/nginx/html
EXPOSE 80
HEALTHCHECK --interval=15s --timeout=3s --retries=3 \
  CMD wget -qO- http://127.0.0.1/ >/dev/null || exit 1

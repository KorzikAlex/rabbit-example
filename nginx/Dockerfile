FROM nginx:1.30.0-alpine3.23-slim as prod

WORKDIR /app

COPY ../nginx/nginx.conf /etc/nginx/nginx.conf

COPY . .

EXPOSE 80

RUN ["nginx", "-g", "daemon off;"]

FROM alpine AS build
WORKDIR /app
RUN apk add nodejs npm
COPY . . /app/
EXPOSE 3000
RUN npm i
RUN npm run build
ENTRYPOINT [ "npm", "run", "start" ]

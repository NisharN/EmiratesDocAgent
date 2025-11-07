FROM node:18-alpine

WORKDIR /app

COPY package.json yarn.lock* ./

RUN yarn install --frozen-lockfile || npm install

COPY . /app

CMD ["yarn", "start"]


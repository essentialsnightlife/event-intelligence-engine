FROM node:20-alpine

WORKDIR /workspace/apps/web

COPY package*.json ./
RUN npm install

CMD ["npm", "run", "dev", "--", "--hostname", "0.0.0.0", "--port", "3000"]

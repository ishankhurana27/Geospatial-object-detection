FROM node:20.19.0

# Set working directory
WORKDIR /usr/src/app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the frontend code
COPY . .

# Build React app
RUN npm run build

# Expose frontend port
EXPOSE 3000

# Run app with host flag for Docker
CMD ["npm", "run", "dev", "--", "--host"]

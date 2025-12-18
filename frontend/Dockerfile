# =========================
# Frontend Dockerfile
# =========================

# ---- Build stage ----
FROM node:20-alpine AS builder

WORKDIR /app

# Copy package files
COPY frontend/package.json frontend/package-lock.json* ./

# Install dependencies
RUN npm install

# Copy source code
COPY frontend ./

# Build Next.js app
RUN npm run build


# ---- Production stage ----
FROM node:20-alpine

WORKDIR /app

ENV NODE_ENV=production

# Copy build output
COPY --from=builder /app ./

# Expose Next.js port
EXPOSE 3000

# Start Next.js
CMD ["npm", "start"]

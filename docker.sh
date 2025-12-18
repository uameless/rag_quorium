#!/bin/bash

set -e

COMPOSE_FILE="docker-compose.yml"
PROJECT_NAME="rag-qa-chatbot"

function build() {
  echo "🔨 Building Docker images..."
  docker compose -f $COMPOSE_FILE -p $PROJECT_NAME build
}

function up() {
  echo "🚀 Starting services..."
  docker compose -f $COMPOSE_FILE -p $PROJECT_NAME up -d
}

function down() {
  echo "🛑 Stopping services..."
  docker compose -f $COMPOSE_FILE -p $PROJECT_NAME down
}

function logs() {
  echo "📜 Showing logs..."
  docker compose -f $COMPOSE_FILE -p $PROJECT_NAME logs -f
}

function ingest() {
  echo "📥 Running ingestion..."
  docker compose -f $COMPOSE_FILE -p $PROJECT_NAME run --rm backend \
    python backend/ingest.py
}

case "$1" in
  build)
    build
    ;;
  up)
    up
    ;;
  down)
    down
    ;;
  logs)
    logs
    ;;
  ingest)
    ingest
    ;;
  *)
    echo "Usage: ./docker.sh {build|up|down|logs|ingest}"
    exit 1
    ;;
esac

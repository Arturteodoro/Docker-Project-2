#!/bin/bash
SERVER_URL="http://server:8080"

while true; do
  echo "Enviando requisição para $SERVER_URL..."
  curl -s $SERVER_URL
  sleep 5
done
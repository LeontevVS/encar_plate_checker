#!/bin/sh

CERT_DIR=/certs
DOMAIN=194.87.250.115

mkdir -p $CERT_DIR

if [ ! -f "$CERT_DIR/fullchain.pem" ]; then
  echo "Generating self-signed cert..."

  openssl req -x509 -nodes -days 365 \
    -newkey rsa:2048 \
    -keyout $CERT_DIR/privkey.pem \
    -out $CERT_DIR/fullchain.pem \
    -subj "/CN=$DOMAIN"
else
  echo "Certificate already exists"
fi

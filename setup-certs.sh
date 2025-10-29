#!/bin/sh

echo "Generating certificates"

bits=2048
days=10950
server=nginx-mtls
client=client

path="certs/"

mkdir -p "$path"

# Remove old files
rm -f "$path/*"

subject="//windows=fix/C=SE/ST=Stockholm/L=Nacka/O=Nackademin/CN="

# Generate CA key
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:"$bits" -out "${path}ca-key.pem"

# Sign the CA key
openssl req -new -x509 -days "$days" -subj "${subject}${server}" -key "${path}ca-key.pem" -out "${path}ca-cert.pem"

# Generate a key for the client
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:"$bits" -out "${path}client-key.pem"

# Generate a signing request for the client
openssl req -new -key "${path}client-key.pem" -out "${path}client.csr" -subj "${subject}${client}@${server}"

# Sign the client signing request with the CA to create the client certificate
openssl x509 -req -in "${path}client.csr" -CA "${path}ca-cert.pem" -CAkey "${path}ca-key.pem" -out "${path}client-cert.pem" -days "$days" -CAcreateserial -CAserial "${path}ca.srl"
rm -f "${path}client.csr"

# Server certificates
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:"$bits" -out "${path}server-key.pem"
openssl req -new -key "${path}server-key.pem" -out "${path}server.csr" -subj "${subject}${server}"
openssl x509 -req -in "${path}server.csr" -CA "${path}ca-cert.pem" -CAkey "${path}ca-key.pem" -out "${path}server-cert.pem" -days "$days" -CAserial "${path}ca.srl"
rm -f "${path}server.csr"

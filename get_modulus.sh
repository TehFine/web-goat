#!/bin/bash

privateKey=$1
privateKey=$(echo "$privateKey" | tr -d '[:space:]')

echo "-----BEGIN PRIVATE KEY-----" > private.key
echo "$privateKey" | sed -e "s/.\{64\}/&\n/g" >> private.key
echo "-----END PRIVATE KEY-----" >> private.key

echo
cat private.key
echo

mod=$(openssl rsa -in private.key -noout -modulus | cut -d'=' -f2)
echo "Modulus: $mod"

echo
echo "Starting Java Signature Process..."
echo

javac get_signature.java
java -Dkey="$privateKey" -Dmod="$mod" get_signature
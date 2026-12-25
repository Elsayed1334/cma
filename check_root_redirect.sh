#!/bin/bash
D=cma.itqan-ifrs.com
sleep 100
echo "--- http root after cache"
for IP in 185.199.108.153 185.199.110.153; do
  printf '%s: ' "$IP"
  curl -s -m 20 -o /dev/null -w 'http=%{http_code} redir=%{redirect_url}\n' --resolve "$D":80:$IP "http://$D/"
done
echo "--- https root + cert"
curl -s -m 20 -o /dev/null -w 'https=%{http_code}\n' --resolve "$D":443:185.199.108.153 "https://$D/"
echo | timeout 15 openssl s_client -connect 185.199.108.153:443 -servername "$D" 2>/dev/null | openssl x509 -noout -subject -issuer 2>/dev/null

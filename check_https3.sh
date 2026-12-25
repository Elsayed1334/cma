#!/bin/bash
D=cma.itqan-ifrs.com
sleep 30
for IP in 185.199.108.153 185.199.109.153 185.199.110.153 185.199.111.153; do
  printf 'root via %s: ' "$IP"
  curl -s -m 25 -o /dev/null -w 'https=%{http_code} ' --resolve "$D":443:$IP "https://$D/"
  curl -s -m 20 -o /dev/null -w 'http=%{http_code} redir=%{redirect_url}\n' --resolve "$D":80:$IP "http://$D/"
done
echo "--- verbose root"
curl -sS -m 25 -o /dev/null -w 'code=%{http_code}\n' --resolve "$D":443:185.199.108.153 "https://$D/" 2>&1 | tail -3

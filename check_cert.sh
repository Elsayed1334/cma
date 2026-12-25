#!/bin/bash
sleep 20
echo "--- cert for cma.itqan-ifrs.com"
echo | timeout 15 openssl s_client -connect 185.199.108.153:443 -servername cma.itqan-ifrs.com 2>/dev/null | openssl x509 -noout -subject -issuer -dates 2>/dev/null
echo "--- curl https without -k"
curl -s -m 25 -o /dev/null -w 'https=%{http_code}\n' --resolve cma.itqan-ifrs.com:443:185.199.108.153 https://cma.itqan-ifrs.com/
echo "--- curl http"
curl -s -m 20 -o /dev/null -w 'http=%{http_code} redirect=%{redirect_url}\n' --resolve cma.itqan-ifrs.com:80:185.199.108.153 http://cma.itqan-ifrs.com/

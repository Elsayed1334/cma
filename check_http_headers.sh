#!/bin/bash
T=$(cat /home/sandbox/.vault/github-pat-39b78a/password)
D=cma.itqan-ifrs.com
curl -s -H "Authorization: Bearer $T" https://api.github.com/repos/Elsayed1334/cma/pages | jq '{status,enforced:.https_enforced,cert:.https_certificate.state,cname}'
echo "--- http headers"
curl -s -I -m 20 --resolve "$D":80:185.199.108.153 "http://$D/" | head -12
echo "--- http headers p1-01"
curl -s -I -m 20 --resolve "$D":80:185.199.108.153 "http://$D/p1-01.html" | head -8

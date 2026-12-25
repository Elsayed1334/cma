#!/bin/bash
T=$(cat /home/sandbox/.vault/github-pat-39b78a/password)
API=https://api.github.com/repos/Elsayed1334/cma/pages
echo "--- unset cname"
curl -s -o /dev/null -w '%{http_code}\n' -X PUT -H "Authorization: Bearer $T" -H "Accept: application/vnd.github+json" "$API" -d '{"cname":null}'
sleep 6
echo "--- set cname"
curl -s -o /dev/null -w '%{http_code}\n' -X PUT -H "Authorization: Bearer $T" -H "Accept: application/vnd.github+json" "$API" -d '{"cname":"cma.itqan-ifrs.com"}'
sleep 10
curl -s -H "Authorization: Bearer $T" "$API" | jq '{status,cname,enforced:.https_enforced,cert:.https_certificate.state}'
echo "--- repo CNAME file"
curl -s -H "Authorization: Bearer $T" https://api.github.com/repos/Elsayed1334/cma/contents/CNAME | jq -r '.content // "missing"' | base64 -d 2>/dev/null || echo "missing"

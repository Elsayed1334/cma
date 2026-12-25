#!/bin/bash
T=$(cat /home/sandbox/.vault/github-pat-39b78a/password)
API=https://api.github.com/repos/Elsayed1334/cma/pages
echo "--- enforce https"
curl -s -o /dev/null -w '%{http_code}\n' -X PUT -H "Authorization: Bearer $T" -H "Accept: application/vnd.github+json" "$API" -d '{"https_enforced":true}'
sleep 5
curl -s -H "Authorization: Bearer $T" "$API" | jq '{status,cname,enforced:.https_enforced,cert:.https_certificate.state}'
echo "--- builds"
curl -s -H "Authorization: Bearer $T" "$API/builds?per_page=3" | jq -r '.[] | "\(.status) \(.error.message // "-") \(.updated_at)"'
echo "--- http redirect"
curl -s -m 20 -o /dev/null -w 'http=%{http_code} -> %{redirect_url}\n' --resolve cma.itqan-ifrs.com:80:185.199.108.153 http://cma.itqan-ifrs.com/
echo "--- https pages"
for p in "" index.html part1.html part2.html p1-01.html p2-01.html plan.html exams.html sitemap.xml; do
  printf '%-14s ' "${p:-/}"
  curl -s -m 20 -o /dev/null -w '%{http_code}\n' --resolve cma.itqan-firs.com:443:185.199.108.153 "https://cma.itqan-firs.com/$p"
done

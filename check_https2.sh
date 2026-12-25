#!/bin/bash
D=cma.itqan-ifrs.com
IP=185.199.108.153
echo "--- http redirect"
curl -s -m 20 -o /dev/null -w 'http=%{http_code} -> %{redirect_url}\n' --resolve "$D":80:$IP "http://$D/"
echo "--- https pages (no -k, real verification)"
for p in "" index.html part1.html part2.html p1-01.html p1-22.html p2-01.html plan.html exams.html sitemap.xml robots.txt pdfs/p1-01.pdf pdfs/p2-01.pdf; do
  printf '%-16s ' "${p:-/}"
  curl -s -m 25 -o /dev/null -w '%{http_code}\n' --resolve "$D":443:$IP "https://$D/$p"
done
echo "--- footer check"
curl -s -m 20 --resolve "$D":443:$IP "https://$D/p1-01.html" | grep -o 'href="https://[^"]*"' | sort -u

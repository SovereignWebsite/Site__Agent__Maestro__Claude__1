#!/bin/bash
# usage: extract.sh owner/repo  -> writes rows/<owner__repo>.tsv : sha \t iso \t author \t agent \t session \t nfiles \t files(|-joined)
full=$1; R=$(dirname $0); d=$R/repos/${full//\//__}; o=$R/rows/${full//\//__}.tsv
if [ ! -d $d ]; then git clone -q --bare --filter=blob:none https://github.com/$full $d 2>/dev/null || { echo "ERR $full" >> $R/errors.txt; exit 0; }; fi
git -C $d log --all --since=2026-10-13T00:00:00Z --format='%x1e%H%x1f%cI%x1f%an%x1f%(trailers:key=Agent,valueonly,separator=;)%x1f%(trailers:key=Claude-Session,valueonly,separator=;)%x1f' --name-only 2>/dev/null | python3 -c "
import sys
data=sys.stdin.read().split('\x1e')[1:]
for r in data:
    p=r.split('\x1f')
    if len(p)<6: continue
    files=[f for f in p[5].split('\n') if f.strip()]
    print('\t'.join([p[0],p[1],p[2].replace('\t',' '),p[3].strip().split(';')[0].strip(),p[4].strip().split(';')[0].strip(),str(len(files)),'|'.join(files)]))
" > $o

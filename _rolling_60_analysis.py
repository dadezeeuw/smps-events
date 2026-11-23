import re, collections, datetime
lines=open('scraper-task-log.txt','r',encoding='utf-8',errors='replace').splitlines()
cut=datetime.datetime(2026,9,24); end=datetime.datetime(2026,11,24)
cur=None; runs=set(); failures=collections.Counter(); failed_dates=collections.defaultdict(set)
for line in lines:
    m=re.match(r'^Run started:\s+(\w{3}\s+\d{2}/\d{2}/\d{4})',line)
    if m:
        cur=datetime.datetime.strptime(m.group(1),'%a %m/%d/%Y')
        if cut <= cur < end: runs.add(cur)
        continue
    if cur is None or not cut <= cur < end: continue
    for pat in (r'Failed to load (.+?)(?=: Page\.goto| after 3 attempts)', r'failed for (.+?)(?=: Page\.goto)'):
        m=re.search(pat,line)
        if m:
            chap=m.group(1).strip()
            failures[chap]+=1; failed_dates[chap].add(cur)
            break
print('RUNS',len(runs))
print('FAILURES',sum(failures.values()))
for chap,n in failures.most_common():
    print(f'{chap}\t{n}\t{len(failed_dates[chap])}')

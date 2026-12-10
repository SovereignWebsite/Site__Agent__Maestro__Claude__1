import os, re, json, collections, datetime, sys, glob
S = os.path.dirname(os.path.abspath(__file__))  # rows/ from extract.sh; one repository (F-0028, named after a person outside the team) is left out of listings
rows = {}
for f in glob.glob(S + '/rows/*.tsv'):
    repo = os.path.basename(f)[:-4].replace('__', '/', 1)
    rs = []
    for line in open(f):
        p = line.rstrip('\n').split('\t')
        if len(p) < 7: continue
        rs.append(dict(sha=p[0], t=datetime.datetime.fromisoformat(p[1]).astimezone(datetime.timezone.utc), author=p[2], agent=p[3], session=p[4], nfiles=int(p[5]), files=p[6].split('|') if p[6] else []))
    rows[repo] = rs
G = {
 'CRM tool and CRM cells': r'(Site__Tool__CRM|AgileCell__Tool__CRM|Site__Agent__CRM|Site__Agent__Decisions-CRM|AgileCell__CRM__)',
 'Films and video clips (video cells, studio, productions)': r'(AgileCell__Video__|AgileCell__Studio__|Site__Agent__Productions|Site__Agent__Studio$|Site__Agent__Studio-Manager|Site__Agent__Head-of-Production|PrompTugal__Media__Videos|PrompTugal__Agent__Videos|Site__Platform__Higgsfield|Site__Agent__Higgsfield|Site__Platform__ElevenLabs|Site__Agent__ElevenLabs|Site__Platform__Suno|Site__Agent__Suno)',
 'PrompTugal.news (all PrompTugal repositories)': r'^PrompTugal/',
 'Storm Charles site': r'PrompTugal__News__Storm-Charles',
 'Lisbon Tech Fringe': r'(PrompTugal__News__Fringe|PrompTugal__Agent__Fringe)',
 'Book: One Human, Nine Agents, Nineteen Hours (riskmandate.ai) and book cell': r'(^Risk-Mandate/|AgileCell__Marketing__Book)',
 'graphs.sgit.ai': r'SGit-AI__Website__Graphs$',
 'Book: The Ultimate Insider (SGit-AI book site)': r'SGit-AI__Website__Book__The-Ultimate-Insider$',
 'web-summit.sgit.ai': r'SGit-AI/SGit-AI__Website__Web-Summit$',
 'PrompTugal.news Web Summit edition (main news site)': r'PrompTugal__News__Website__WebSumit-Edition$',
 'Agile cells (all AgileCell repositories)': r'/AgileCell__',
 'Factory deliveries (SovereignWeb-Site)': r'^SovereignWeb-Site/',
 'iOS and Android apps': r'(__App__iOS|__App__Android|AgileCell__App__SGit-iOS|Site__Agent__Dev-iOS)',
 'SG/Send app': r'the-cyber-boardroom/SGraph-AI__App__Send$',
 'Newsroom (newsroom.sgit.ai)': r'SGit-AI__Website__Newsroom$',
 'Governance: maestros, decisions, JML, licences, infra': r'(Site__Agent__Maestro|Site__Agent__Decisions$|Site__Agent__JML|Site__Agent__Licence-to-Operate|Site__Licences-To-Operate|Site__Agent__Infra|SovereignWebsite__IaC|Site__Agent__ABP|Site__Agent__Accountant|Site__Agent__Security)',
 'Whole estate (all 519 public repositories read)': r'.',
}
def key(c): return c['agent'] or ('session:' + c['session'] if c['session'] else 'author:' + c['author'])
def summ(name, pat):
    repos = [r for r in rows if re.search(pat, r)]
    allc = [(r, c) for r in repos for c in rows[r]]
    isbot = lambda c: c['author'] == 'GitHub Actions' or c['author'].endswith('[bot]')
    bots = sum(1 for r, c in allc if isbot(c)); human = sum(1 for r, c in allc if c['author'] == 'Dinis Cruz')
    cs = [(r, c) for r, c in allc if not isbot(c) and c['author'] != 'Dinis Cruz']
    if not cs: return {'deliverable': name, 'repositories': repos, 'commits': 0}
    hour = collections.defaultdict(set); day = collections.defaultdict(set); shour = collections.defaultdict(set)
    files = set(); agents = collections.Counter(); sess = set(); accounts = collections.Counter()
    for r, c in cs:
        hour[c['t'].strftime('%Y-%m-%dT%H')].add(key(c)); day[c['t'].strftime('%Y-%m-%d')].add(key(c))
        files.update(r + ':' + f for f in c['files'])
        if c['agent']:
            agents[c['agent']] += 1
            m = re.match(r'^(cl-\d+|[a-z])\.', c['agent']); accounts[m.group(1) if m else 'other'] += 1
        if c['session']: sess.add(c['session']); shour[c['t'].strftime('%Y-%m-%dT%H')].add(c['session'])
    ts = sorted(c['t'] for r, c in cs)
    ph = max(hour.items(), key=lambda kv: len(kv[1])); pd = max(day.items(), key=lambda kv: len(kv[1]))
    active = [r for r in repos if rows[r]]
    return {'deliverable': name, 'repositories_matched': len(repos), 'repositories_with_commits': len(active),
      'commits': len(cs), 'ci_bot_commits_excluded': bots, 'dinis_commits_excluded': human, 'commits_with_agent_trailer': sum(1 for r, c in cs if c['agent']),
      'first_utc': ts[0].strftime('%Y-%m-%dT%H:%MZ'), 'last_utc': ts[-1].strftime('%Y-%m-%dT%H:%MZ'),
      'distinct_agents_named': len(agents), 'distinct_sessions_named': len(sess), 'agent_name_prefixes': dict(accounts.most_common()),
      'top_agents': agents.most_common(6), 'files_touched': len(files),
      'active_hours': len(hour), 'hours_with_2plus_committers': sum(1 for v in hour.values() if len(v) >= 2),
      'peak_committers_in_one_hour': len(ph[1]), 'peak_hour_utc': ph[0] + ':00Z',
      'peak_sessions_in_one_hour': max((len(x) for x in shour.values()), default=0), 'peak_sessions_hour_utc': (max(shour.items(), key=lambda kv: len(kv[1]))[0] + ':00Z') if shour else None,
      'peak_committers_in_one_day': len(pd[1]), 'peak_day_utc': pd[0],
      'top_repositories': sorted(((r, len(rows[r])) for r in active if 'F-0028' not in r), key=lambda x: -x[1])[:6]}
out = [summ(n, p) for n, p in G.items()]
json.dump(out, open(S + '/agg.json', 'w'), indent=1, default=str)
for o in out: print(json.dumps({k: o.get(k) for k in ('deliverable','repositories_with_commits','commits','ci_bot_commits_excluded','dinis_commits_excluded','commits_with_agent_trailer','first_utc','last_utc','distinct_agents_named','distinct_sessions_named','files_touched','peak_committers_in_one_hour','peak_hour_utc','peak_committers_in_one_day','hours_with_2plus_committers','active_hours','agent_name_prefixes')}))

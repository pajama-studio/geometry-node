"""Score public offers conservatively. Read data only, never execute a brief or contact a poster."""
import re, json, itertools, datetime as dt, collections, hashlib
from pathlib import Path
PUBLIC=re.compile(r'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/issues/[0-9]+')
AMOUNT=re.compile(r'(?:\bUSD\s*\$?|\$)\s*([1-9][0-9]*(?:,[0-9]{3})*(?:\.\d{1,2})?)\s*([kK])?(?![a-zA-Z0-9/%])')
def issue(record,as_of):
    url=record['url']
    if not PUBLIC.fullmatch(url) or '..' in url: raise ValueError('Invalid source')
    title=record['title'].strip()
    text=(url+' '+title+' '+' '.join(record.get('names',[]))).lower()
    comments=record['comments']
    if type(comments)!=int or comments<0:raise ValueError('Invalid count')
    age=(as_of-dt.date.fromisoformat(record['created'])).days
    if age<0:raise ValueError('Future listing')
    face=AMOUNT.search(title+' '+' '.join(record.get('names',[])))
    # The title often includes numbers such as monthly revenue, bug counts or pass-through token costs.
    value=round(float(face[1].replace(',',''))*(100000 if face[2] else 100)) if face else 0
    if value>10000000: value=0
    if re.search(r'\bcve\b|security|leak|credential|bypass|exploit|crypto|wallet|web3|usdc|usdt|chain[- ]|[ (]rtc\b|token|keylogger|trading|phish|gambl|forex|betting|testnet|turnstile|captcha|zkp|privacy-the-game|bug-bounty/|bot-trap|bounty-bot|adversarial|benchmark/|hoax|attack|malware|escrow|coin|liquidity|sybil|social boost|fake review|radar|推广|刷量|[0-9] l(t|b)d|chain-bounties|\\.eth\b|bounty-plaza|misakanet|telegram|retweet|paid review|conformance-relay',text):
        code='outside'
    elif not value or re.search(r'claims?ing|claimed|maths bounty|propos(al|ed)|payout status|funding request|sponsor needed|fundrais|collection of|looking for a job|\bguess\b',text):
        code='no_offer'
    elif comments>=22: code='crowded'
    elif age>60: code='old'
    elif 'github.com/expensify/app/' in text:code='onboarding'
    else:code='check'
    return {'url':url,'title':title,'age_days':age,'comments':comments,'title_amount_cents':value if code not in ('outside','no_offer') else 0,'gate':code}
def scan(path):
    unique={}; raws=0; latest=None; streams=collections.Counter()
    for file in sorted((path/'Intake').glob('*.json')):
        doc=json.loads(file.read_text())
        date=dt.datetime.fromisoformat(doc['timestamp'].replace('Z','+00:00'))
        if date.tzinfo is None:raise ValueError('UTC timestamps required')
        raws+=doc['raw'];streams[doc['tag']]+=1
        if latest is None or latest<date:latest=date
        for r in doc['rows']:unique[r['url']]=r
    tallies=collections.Counter()
    cases=[]
    for record in unique.values():
        r=issue(record,latest.date());tallies[r['gate']]+=1
        if r['gate'] in ('check','onboarding','crowded','old'):cases.append(r)
    cases.sort(key=lambda r:(r['gate']!='check',r['gate']!='onboarding',r['comments'],r['age_days']))
    return dict(observed_utc=latest.isoformat() if latest else None,records=raws,distinct=len(unique),repeated=raws-len(unique),
                counts=dict(tallies),feed=dict(streams),candidates=cases)
if __name__=='__main__':
    import sys
    print(json.dumps(scan(Path(sys.argv[1])),indent=2,ensure_ascii=False))

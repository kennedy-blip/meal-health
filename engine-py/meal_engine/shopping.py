import unicodedata
from .rational import rational,add,subtract,compare
from .units import readable

def normalize_name(value): return ' '.join(unicodedata.normalize('NFC',str(value)).lower().strip().split())
def consolidate(needs,pantry=(),aliases=None):
    aliases={normalize_name(a):normalize_name(b) for a,b in (aliases or {}).items()}; groups={}; review=[]
    for need in needs:
        name=normalize_name(need['name']); name=aliases.get(name,name); key=name+'|'+need['dimension']
        if need.get('amount') is None: review.append({**need,'name':name,'needsReview':True}); continue
        if key not in groups: groups[key]={**need,'name':name,'amount':rational(0),'needsReview':bool(need.get('needsReview'))}
        groups[key]['amount']=add(groups[key]['amount'],need['amount']); groups[key]['needsReview'] |= bool(need.get('needsReview'))
    active=[]; covered=[]
    for group in groups.values():
        stock=rational(0)
        for item in pantry:
            if aliases.get(normalize_name(item['name']),normalize_name(item['name']))==group['name'] and item['dimension']==group['dimension']: stock=add(stock,item['amount'])
        remaining=subtract(group['amount'],stock) if compare(group['amount'],stock)>0 else rational(0)
        if compare(remaining,rational(0))==0: covered.append({**group,'amount':group['amount']}); continue
        shown=readable(remaining,group['dimension']) if group['dimension'] in ('mass','volume') else {'amount':remaining,'unit':group.get('unit','')}
        active.append({**group,'amount':remaining,'displayAmount':shown['amount'],'unitDisplay':shown.get('unit') or group.get('unit','')})
    active.sort(key=lambda x:(x['name'],x['dimension'])); active += [{**x,'unitDisplay':x.get('unit',''),'displayAmount':None} for x in review]
    return {'active':active,'covered':covered}

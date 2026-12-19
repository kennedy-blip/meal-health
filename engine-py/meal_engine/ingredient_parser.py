import re, unicodedata
from .rational import rational
GLYPHS={'½':(1,2),'⅓':(1,3),'⅔':(2,3),'¼':(1,4),'¾':(3,4),'⅕':(1,5),'⅙':(1,6),'⅛':(1,8)}
ALIASES=[('fluid ounces','fl oz'),('fluid ounce','fl oz'),('fl oz','fl oz'),('kilograms','kg'),('kilogram','kg'),('milliliters','ml'),('milliliter','ml'),('millilitres','ml'),('millilitre','ml'),('teaspoons','tsp'),('teaspoon','tsp'),('tablespoons','tbsp'),('tablespoon','tbsp'),('ounces','oz'),('ounce','oz'),('pounds','lb'),('pound','lb'),('grams','g'),('gram','g'),('liters','l'),('liter','l'),('litres','l'),('litre','l'),('cups','cup'),('cup','cup'),('tsp','tsp'),('tbsp','tbsp'),('lbs','lb'),('kgs','kg'),('ml','ml'),('kg','kg'),('oz','oz'),('lb','lb'),('g','g'),('l','l')]
ALIASES.sort(key=lambda item:len(item[0]),reverse=True)
def parse_ingredient(value):
    line=' '.join(unicodedata.normalize('NFC',str(value)).strip().split())
    def fail(code): return {'line':line,'amount':None,'unit':'','name':line,'note':'','needsReview':True,'errorCode':code}
    if re.search(r'\d\s*(?:-|–|—|\bto\b)\s*\d',line,re.I): return fail('PARSE_RANGE_UNSUPPORTED')
    if re.search(r'\d,\d',line): return fail('PARSE_INVALID')
    match=re.match(r'^(\d+\s+\d+/\d+|\d+/\d+|\d+\.\d+|\d+[½⅓⅔¼¾⅕⅙⅛]|[½⅓⅔¼¾⅕⅙⅛]|\d+)(?:\s+|$)',line)
    if not match: return {'line':line,'amount':None,'unit':'','name':line,'note':'','needsReview':True,'errorCode':'PARSE_INVALID'}
    token=match.group(1)
    try:
        if re.fullmatch(r'\d+\s+\d+/\d+',token):
            whole,fraction=token.split(); num,den=fraction.split('/'); amount=rational(int(whole)*int(den)+int(num),den)
        elif token in GLYPHS: amount=rational(*GLYPHS[token])
        elif '/' in token:
            num,den=token.split('/'); amount=rational(num,den)
        elif '.' in token:
            whole,frac=token.split('.'); amount=rational(whole+frac,10**len(frac))
        elif token[-1:] in GLYPHS:
            num,den=GLYPHS[token[-1]]; amount=rational(int(token[:-1])*den+num,den)
        else: amount=rational(token)
    except (ValueError,OverflowError) as exc:
        code=getattr(exc,'args',['PARSE_INVALID'])[0]
        return fail('PARSE_INVALID' if code=='ENGINE_INVALID_INPUT' else code)
    rem=line[len(match.group(0)):].strip(); unit=''
    for alias,canonical in ALIASES:
        unit_match=re.match(r'^'+re.escape(alias)+r'\.?(?:\s+|$)',rem,re.I)
        if unit_match: unit=canonical; rem=rem[len(unit_match.group(0)):].strip(); break
    name,note=(rem.split(',',1)+[''])[:2] if ',' in rem else (rem,'')
    name=name.strip(); note=note.strip()
    return {'line':line,'amount':amount,'unit':unit,'name':name,'note':note,'needsReview':not bool(name),'errorCode':'' if name else 'PARSE_INVALID'}
def parse_lines(text): return [parse_ingredient(line) for line in text.splitlines() if line.strip()]

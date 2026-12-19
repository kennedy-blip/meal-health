from .rational import rational,multiply,divide,compare
UNITS={'g':('mass',rational(1)),'kg':('mass',rational(1000)),'oz':('mass',rational(567,20)),'lb':('mass',rational(2268,5)),'ml':('volume',rational(1)),'l':('volume',rational(1000)),'tsp':('volume',rational(5)),'tbsp':('volume',rational(15)),'cup':('volume',rational(240)),'fl oz':('volume',rational(30)),'':('count',rational(1))}
def to_base(amount,unit):
    if unit in UNITS:
        dimension,factor=UNITS[unit]; return {'amount':multiply(amount,factor),'dimension':dimension,'unit':unit}
    return {'amount':amount,'dimension':'raw:'+unit,'unit':unit}
def readable(amount,dimension):
    if dimension=='mass' and compare(amount,rational(1000))>=0: return {'amount':divide(amount,rational(1000)),'unit':'kg'}
    if dimension=='volume' and compare(amount,rational(1000))>=0: return {'amount':divide(amount,rational(1000)),'unit':'l'}
    return {'amount':amount,'unit':'g' if dimension=='mass' else 'ml' if dimension=='volume' else ''}

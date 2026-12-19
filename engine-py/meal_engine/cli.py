import argparse,json,sys
from pathlib import Path
from .rational import scale,display,multiply
from .ingredient_parser import parse_ingredient
from .units import to_base
from .shopping import consolidate
ROOT=Path(__file__).resolve().parents[2]
def vectors(path): return json.loads(Path(path).read_text(encoding='utf-8'))
def engine_value(v):
    try:
        if v['op']=='scale': return scale(v['amount'],v['base'],v['target'])
        if v['op']=='roundTrip': return scale(scale(v['amount'],v['base'],v['middle']),v['middle'],v['base'])
        if v['op']=='overflow': return multiply(v['amount'],v['factor'])
        if v['op']=='display': return display(v['amount'],v['style'])
        if v['op']=='unit': return to_base(v['amount'],v['unit'])
        if v['op']=='shopping': return consolidate(v['needs'],v.get('pantry',[]),v.get('aliases',{}))
        raise ValueError('unknown operation')
    except (ValueError,OverflowError) as exc:
        code=getattr(exc,'args',['ENGINE_INVALID_INPUT'])[0]
        return {'errorCode':code}
def outputs():
    eng=vectors(ROOT/'fixtures/engine-golden.json')['vectors']; pars=vectors(ROOT/'fixtures/parse-golden.json')['vectors']
    return {'engine':[engine_value(v) for v in eng],'parse':[parse_ingredient(v['line']) for v in pars]}
def verify(path):
    data=vectors(path); failed=[]
    for i,v in enumerate(data['vectors']):
        actual=engine_value(v)
        if actual!=v['expected']: failed.append((i,actual,v['expected']))
    if failed: print(json.dumps({'failed':failed[:5]})); return 1
    print(f"verified {len(data['vectors'])} engine vectors"); return 0
def parse(path):
    data=vectors(path);failed=[]
    for i,v in enumerate(data['vectors']):
        actual=parse_ingredient(v['line'])
        if actual!=v['expected']: failed.append((i,actual,v['expected']))
    if failed: print(json.dumps({'failed':failed[:5]},ensure_ascii=False)); return 1
    print(f"verified {len(data['vectors'])} parser vectors"); return 0
def main():
    parser=argparse.ArgumentParser();sub=parser.add_subparsers(dest='command',required=True)
    verify_cmd=sub.add_parser('verify');verify_cmd.add_argument('path')
    parse_cmd=sub.add_parser('parse');parse_cmd.add_argument('path')
    sub.add_parser('run');args=parser.parse_args()
    if args.command=='verify': return verify(args.path)
    if args.command=='parse': return parse(args.path)
    print(json.dumps(outputs(),ensure_ascii=False,separators=(',',':')));return 0
if __name__=='__main__':sys.exit(main())

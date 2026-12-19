const LIMIT = 9007199254740991n;
export function rational(num, den = 1n) {
  let n=BigInt(num), d=BigInt(den); if(d===0n) throw codeError('ENGINE_INVALID_INPUT'); if(d<0n){n=-n;d=-d;}
  const g=gcd(n<0n?-n:n,d); n/=g; d/=g; if((n<0n?-n:n)>LIMIT||d>LIMIT) throw codeError('ENGINE_OVERFLOW');
  return {num:n.toString(),den:d.toString()};
}
export function gcd(a,b){while(b){[a,b]=[b,a%b]}return a||1n}
export function add(a,b){return rational(BigInt(a.num)*BigInt(b.den)+BigInt(b.num)*BigInt(a.den),BigInt(a.den)*BigInt(b.den))}
export function subtract(a,b){return rational(BigInt(a.num)*BigInt(b.den)-BigInt(b.num)*BigInt(a.den),BigInt(a.den)*BigInt(b.den))}
export function multiply(a,b){return rational(BigInt(a.num)*BigInt(b.num),BigInt(a.den)*BigInt(b.den))}
export function divide(a,b){if(BigInt(b.num)===0n)throw codeError('ENGINE_INVALID_INPUT');return rational(BigInt(a.num)*BigInt(b.den),BigInt(a.den)*BigInt(b.num))}
export function compare(a,b){const v=BigInt(a.num)*BigInt(b.den)-BigInt(b.num)*BigInt(a.den);return v<0n?-1:v>0n?1:0}
export function floor(a){const n=BigInt(a.num),d=BigInt(a.den);return n>=0n?n/d:-((-n+d-1n)/d)}
export function scaleAmount(amount,baseServings,targetServings){if(!Number.isInteger(baseServings)||baseServings<1||baseServings>99||!Number.isInteger(targetServings)||targetServings<1||targetServings>99)throw codeError('ENGINE_INVALID_INPUT');return multiply(amount,rational(targetServings,baseServings))}
export function codeError(code){const error=new Error(code);error.code=code;return error}

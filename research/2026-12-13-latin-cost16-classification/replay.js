// Node.js 18+, standard-library only. Full cost-16 enumeration is expensive.
function census(COST){
 let profiles=new Map();let leaves=0;
 function partitions(n,m=4){if(!n)return [[]];let o=[];for(let k=m;k<=n;k+=2)for(const q of partitions(n-k,k))o.push([k,...q]);return o}
 function poly(A){
  let n=A.length,E=A.map(r=>r.map(BigInt)),P=E.map((r,i)=>r.map((_,j)=>BigInt(i===j))),tr=[0n],c=[1n];
  for(let k=1;k<=n;k++){P=P.map(r=>E[0].map((_,j)=>r.reduce((s,x,l)=>s+x*E[l][j],0n)));tr.push(P.reduce((s,r,i)=>s+r[i],0n));}
  for(let k=1;k<=n;k++){let t=0n;for(let j=1;j<=k;j++)t+=(j%2?1n:-1n)*c[k-j]*tr[j];if(t%BigInt(k)!==0n)throw Error("Newton");c.push(t/BigInt(k))}
  while(c.at(-1)===0n)c.pop();return c.map(x=>x.toString())
 }
 for(let units=4;units<=COST;units+=2)for(const lengths of partitions(units)){
  let edges=new Map(),seen=new Set();
  function emit(v,s){leaves++;let key=[...edges].sort((a,b)=>a[0]-b[0]).map(x=>x.join(":")).join(",");if(seen.has(key))return;seen.add(key);
   let A=Array.from({length:v},()=>Array(v).fill(0));for(const [e,w] of edges){let i=Math.floor(e/32),j=e%32;A[i][j]=A[j][i]=w}
   if(A.some(r=>r.reduce((x,y)=>x+y,0)!==0))throw Error("row");let c=poly(A);if(c[2]!==String(-s))throw Error("cost");
   profiles.set(JSON.stringify([s,v,c]),[s,v,c]);
  }
  function start(i,v,s){if(i===lengths.length){emit(v,s);return}for(let u=0;u<=v;u++)walk(i,0,u,u,Math.max(v,u+1),s)}
  function walk(i,k,u,first,v,s){let L=lengths[i],sign=k%2?-1:1;for(let w=0;w<=v;w++){if(w===u||(k===L-1&&w!==first))continue;let pair=Math.min(u,w)*32+Math.max(u,w),a=edges.get(pair)||0;if(a*sign<0)continue;let b=a+sign,cost=s+b*b-a*a;if(cost>COST)continue;edges.set(pair,b);if(k+1===L)start(i+1,v,cost);else walk(i,k+1,w,first,Math.max(v,w+1),cost);if(a)edges.set(pair,a);else edges.delete(pair)}}
  start(0,0,0);
 }
 return {profiles:[...profiles.values()],leaves};
}
const COST=Number(process.argv[2]||8);
if(![4,6,8,10,12,14,16].includes(COST))throw Error("Use an even cost 4..16");
const z=census(COST),hist={};
for(const [s] of z.profiles)hist[s]=(hist[s]||0)+1;
const expected={4:1,6:2,8:8,10:36,12:236,14:1758,16:18716};
for(let s=4;s<=COST;s+=2)if(hist[s]!==expected[s])throw Error("Unexpected profile count at "+s);
function isqrt(n){if(n<0n)throw Error("negative");if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
function evalpoly(c,x){return c.reduce((s,k)=>s*x+BigInt(k),0n)}
const rows=[];
for(let n=6;n<=100;n+=2){let N=BigInt(n),num=N*N*(N+1n);if(num%12n)continue;let mu=num/12n,ideal=mu**(N-1n);if(isqrt(ideal)**2n===ideal){rows.push({n,minimum_cost:0});continue}let feasible=[];for(const [s,v,c] of z.profiles){if(v>n)continue;let d=BigInt(c.length-1),D=mu**(N-1n-d)*evalpoly(c,mu);if(D>0n&&isqrt(D)**2n===D)feasible.push(s)}rows.push({n,minimum_cost:feasible.length?Math.min(...feasible):COST+2})}
console.log(JSON.stringify({COST,hist,leaves:z.leaves,rows},null,2));

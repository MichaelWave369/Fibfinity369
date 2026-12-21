export const stations=[
 ['line','Signed Line','Move through integer indices without rounding.'],
 ['foundry','Recurrence Foundry','Change coefficients, seeds and arithmetic domain.'],
 ['plane','Sideways Plane','Three fields can obey the same local rule and still disagree.'],
 ['tensor','Tensor Chamber','The first three axes are a projection, not the full tensor.'],
 ['paths','Directional Gear Lab','Compare equality of endpoints with equality of full states.'],
 ['coupling','Coupling Lab','Change exact stencil weights and declared boundaries.'],
 ['pockets','Pocket Observatory','See what observations determine, and what remains hidden.'],
 ['complex','Complex Lens','Change the analytic branch without moving the integer anchors.'],
 ['vault','Proof / Evidence Vault','Source-bound proof audit and finite replay, kept separate.']
] as const;
export type Station=typeof stations[number][0];
export type Values=Record<string,string>;
export const defaults:Record<Station,Values>={line:{index:'-6'},foundry:{domain:'Z',a:'1',b:'2',seed0:'0',seed1:'1',index:'-1',modulus:'4'},
 plane:{family:'product',radius:'3',seeds:'0,1,1,2'},tensor:{dimension:'3',coordinates:'2,-1,2'},
 paths:{mode:'shared',first:'Q R',second:'R Q'},coupling:{a:'1',b:'1',c:'1',radius:'3',boundary:'1'},
 pockets:{size:'3',mode:'sequential',observer:'single'},complex:{real:'0.5',imag:'0',branch:'0',digits:'34'},vault:{}};
export const choices:Record<string,string[]>={domain:['Z','Q','Zm'],family:['product','index-sum','seed-cube'],dimension:['1','2','3','6','9'],
 mode:['shared','independent'],size:['3','6','9'],observer:['single','paired','duplicate'],digits:['16','34','64','80']};
export const label:Record<string,string>={index:'Index',domain:'Domain',a:'a',b:'b',c:'c',seed0:'Seed 0',seed1:'Seed 1',modulus:'Modulus',
 family:'Family',radius:'Radius',seeds:'Seed cube',coordinates:'Signed coordinates',mode:'Mode',first:'First path',second:'Second path',boundary:'Axis boundary',
 dimension:'Dimension',size:'Pocket count',observer:'Observer',real:'Real part',imag:'Imaginary part',branch:'Branch',digits:'Precision'};
export function sign(s:string){return s==='0'?'zero':s.startsWith('-')?'negative':'positive'}
export function name(k:Station){return stations.find(([id])=>id===k)?.[1]??k;}

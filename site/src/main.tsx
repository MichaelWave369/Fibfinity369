import React,{useRef,useState} from 'react';
import {createRoot} from 'react-dom/client';
import {stations,defaults,choices,label,name,sign,type Station,type Values} from './model.ts';
import './style.css';
type Exact=string|boolean|null|Exact[]|{[key:string]:Exact};
type D=Record<string,Exact>;
type Packet={body:{schema:string,station:Station,inputs:Values,output:D,authority:string},sha256:string};
const str=(val:Exact|undefined):string=>val==null?'—':typeof val==='object'?JSON.stringify(val):val.toString();
function Grid({cells,onPick}:{cells:Exact[],onPick:(x:string)=>void}){
 const lines:Exact[][]=[]; const size=Math.sqrt(cells.length);
 for(let i=0;i<cells.length;i+=size)lines.push(cells.slice(i,i+size));
 return <div className="scroll"><table aria-label="Exact signed field"><caption>Columns: +X → · Rows: +Y ↓</caption><tbody>{lines.map((row,i)=><tr key={i}>{row.map((c,j)=>{
 const [x,y,v]=(c as Exact[]).map(str);return <td key={j}><button className={'cell '+sign(v)} aria-label={`Coordinate ${x},${y}: ${v}`} onClick={()=>onPick(`(${x}, ${y}) = ${v}`)}><span>{v.startsWith('-')?'−':v==='0'?'':'+'}</span>{v.replace(/^-/,'')}</button></td>;
 })}</tr>)}</tbody></table></div>;
}
function Projection({point}:{point:Exact[]}){
 const [x,y,z]=point.map(v=>Number(v));
 const px=168+x*9-y*8,py=105+x*3+y*4-z*8;
 return <svg viewBox="0 0 336 200" role="img" aria-label={`Projection: ${point.map(str).join(', ')}. Axes X Y Z.`} className="projection">
 <path d="M 168,105 L 271,143 M 168,105 L 65,150 M 168,105 L 168,18"/><text x="274" y="151">+X</text><text x="28" y="155">+Y</text><text x="178" y="24">+Z</text>
 <line x1="168" y1="105" x2={px} y2={py}/><circle cx={px} cy={py} r="7"/></svg>;
}
function App(){
 const [station,setStation]=useState<Station>('line'),[vals,setVals]=useState<Values>({...defaults.line});
 const [answer,setAnswer]=useState<Packet|null>(null),[error,setError]=useState(''),[status,setStatus]=useState('Choose Run to view exact results.'),[picked,setPicked]=useState('');
 const [busy,setBusy]=useState(false),[left,setLeft]=useState(false);
 const counter=useRef(0),playing=useRef(false);
 async function query(body:unknown,restore=false){
  const turn=++counter.current;setBusy(true);setError('');setPicked('');
  try{
   const r=await fetch('/api/evaluate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
   const d=await r.json();if(!r.ok)throw Error(d.error??'Local engine refused.');
   if(turn!==counter.current)return;
   const record=d as Packet;
   if(restore){setStation(record.body.station);setVals(record.body.inputs);}
   setAnswer(record);setStatus(restore?'Snapshot verified by local recomputation.':'Local result received.');
  }catch(e){if(turn===counter.current){setError(e instanceof Error?e.message:'Unavailable');setAnswer(null);}}
  finally{if(turn===counter.current)setBusy(false);}
 }
 function go(s:Station){playing.current=false;counter.current++;setBusy(false);setStation(s);setVals({...defaults[s]});setAnswer(null);setError('');setPicked('');setStatus('Ready for a local experiment.');}
 function pick(k:string,v:string){setVals({...vals,[k]:v,...(k==='dimension'?{coordinates:Array(Number(v)).fill('0').join(',')}: {})});}
 function step(n:number){const index=String(Number(vals.index)+n),p={index};setVals(p);void query({station:'line',params:p});}
 async function play(){
   playing.current=true;const n=Number(vals.index);for(let i=1;i<=6&&playing.current;i++){
       const p={index:String(n+i)};setVals(p);await query({station:'line',params:p});await new Promise(r=>setTimeout(r,300));
   }playing.current=false;
 }
 function save(data:Blob,filename:string){const u=URL.createObjectURL(data); const a=document.createElement('a');a.href=u;a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(u),2000);}
 async function importFile(file:File|undefined){
  if(!file)return;
  try{if(file.size>30000)throw Error('Snapshot exceeds the local limit.');await query({replay:JSON.parse(await file.text())},true);}
  catch(e){setError(e instanceof Error?e.message:'Import failed');}
 }
 const row=answer?.body.output;
 const csv=(data:Exact[])=>save(new Blob([data.map(r=>(r as Exact[]).map(str).join(',')).join('\n')],{type:'text/csv'}),'fibfinity-values.csv');
 return <main className={left?'left':''}>
 <header><p className="eyebrow">Φ369 LABS / LOCAL EXACT RESEARCH</p><h1>Fibfinity369</h1><p className="tag">Follow the recurrence. Keep the proof.</p>
 <p>Signed coordinates, independent directions, and paths that disagree. Computation stays on this machine.</p>
 <button onClick={()=>setLeft(!left)} aria-pressed={left}>Left-hand control layout</button></header>
 <div className="workspace"><nav aria-label="Research stations">{stations.map(([id,n],i)=><button key={id} onClick={()=>go(id)} aria-pressed={station===id}><span>{String(i+1).padStart(2,'0')}</span>{n}</button>)}</nav>
 <section className="panel"><p className="eyebrow">RESEARCH STATION</p><h2>{name(station)}</h2><p>{stations.find(([i])=>i===station)?.[2]}</p>
 <form onSubmit={e=>{e.preventDefault();void query({station,params:vals});}}>
  <div className="fields">{Object.entries(vals).map(([k,v])=>{
   const options= k==='mode'&&station==='pockets'?['sequential','synchronous']:choices[k];
   return <label key={k}>{label[k]??k}{options?<select aria-label={label[k]??k} value={v} onChange={e=>pick(k,e.target.value)}>{options.map(x=><option key={x}>{x}</option>)}</select>:<input aria-label={label[k]??k} value={v} onChange={e=>pick(k,e.target.value)} maxLength={120}/>}</label>;
  })}</div><div className="buttons"><button className="accent" disabled={busy}>Run experiment</button><button type="button" onClick={()=>go(station)}>Reset</button></div>
 </form>
 {station==='line'&&<div className="buttons"><button disabled={busy} onClick={()=>step(-1)}>Step backward</button><button disabled={busy} onClick={()=>step(1)}>Step forward</button><button disabled={busy} onClick={()=>void play()}>Play six steps</button><button onClick={()=>playing.current=false}>Stop playback</button></div>}
 <p role="status">{busy?'Calculating locally…':status}</p>{error&&<p role="alert" className="warn">{error}</p>}
 {row&&<div className="result"><p className="eyebrow">OBSERVED LOCAL RESULT</p>
 {station==='line'&&<div className={'number '+sign(str(row.value))}><span>F({str(row.index)})</span><strong>{str(row.value)}</strong><small>{str(row.orientation)}</small></div>}
 {station==='plane'&&<><Grid cells={row.cells as Exact[]} onPick={setPicked}/><p aria-live="polite">{picked||'Select a cell for the exact signed coordinate.'}</p></>}
 {station==='tensor'&&<Projection point={row.projection as Exact[]}/>}
 {station==='paths'&&<p className="number"><span>Same endpoint: {str(row.same_endpoint)}</span><strong>Same state: {str(row.same_state)}</strong></p>}
 {station==='pockets'&&<details open><summary>Expand or collapse pocket addresses</summary><ul>{(row.pockets as Exact[][]).map(([addr,value])=><li key={str(addr)}>{str(addr)} · {str(value)}</li>)}</ul></details>}
 {station==='complex'&&<p className="warn">Numerical interpolation, not an exact equality or a physical direction.</p>}
 <dl>{Object.entries(row).filter(([k])=>k!=='cells'&&k!=='pockets').map(([k,v])=><React.Fragment key={k}><dt>{k.replaceAll('_',' ')}</dt><dd>{str(v)}</dd></React.Fragment>)}</dl>
 <div className="buttons"><button onClick={()=>answer&&save(new Blob([JSON.stringify(answer)],{type:'application/json'}),'fibfinity-snapshot.json')}>Export snapshot</button>
 {station==='plane'&&<button onClick={()=>csv(row.cells as Exact[])}>Export CSV</button>}{station==='line'&&<button onClick={()=>csv(row.previous_next as Exact[])}>Export CSV</button>}</div>
 </div>}
 <label className="upload">Import and replay a local snapshot <input type="file" accept="application/json,.json" disabled={busy} onChange={e=>{void importFile(e.target.files?.[0]);e.currentTarget.value='';}}/></label>
 </section></div>
 <footer>Text signs accompany every field color. No network provider, no runtime authority, no automatic publication.</footer>
 </main>
}
const el=document.getElementById('root');if(!el)throw Error('Missing observatory root');createRoot(el).render(<App/>);

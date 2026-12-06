(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.PlannerCore=api;})(typeof globalThis!=='undefined'?globalThis:this,()=>{
 'use strict';
 const WORLD=3072,BASE=16,SIDE=WORLD/BASE,CATEGORIES=['migration','retain','investigate'];
 function key(x,y){return y*SIDE+x;}
 function unkey(k){return [k%SIDE,Math.floor(k/SIDE)];}
 function screenToWorld(p,v){return {x:(p.x-v.tx)/v.scale,y:(p.y-v.ty)/v.scale};}
 function worldToScreen(p,v){return {x:p.x*v.scale+v.tx,y:p.y*v.scale+v.ty};}
 function inside(p){return p.x>=0&&p.y>=0&&p.x<WORLD&&p.y<WORLD;}
 function clamp(p){return {x:Math.max(0,Math.min(WORLD-1e-7,p.x)),y:Math.max(0,Math.min(WORLD-1e-7,p.y))};}
 function rect(a,b,grid){a=clamp(a);b=clamp(b);return {x0:Math.floor(Math.min(a.x,b.x)/grid)*grid,y0:Math.floor(Math.min(a.y,b.y)/grid)*grid,x1:Math.min(WORLD,(Math.floor(Math.max(a.x,b.x)/grid)+1)*grid),y1:Math.min(WORLD,(Math.floor(Math.max(a.y,b.y)/grid)+1)*grid)};}
 function rectKeys(r){const out=[];for(let y=r.y0/BASE;y<r.y1/BASE;y++)for(let x=r.x0/BASE;x<r.x1/BASE;x++)out.push(key(x,y));return out;}
 function stroke(a,b,grid){a=clamp(a);b=clamp(b);const n=Math.max(1,Math.ceil(Math.max(Math.abs(b.x-a.x),Math.abs(b.y-a.y))/(grid/3))),out=new Set();for(let i=0;i<=n;i++){const p={x:a.x+(b.x-a.x)*i/n,y:a.y+(b.y-a.y)*i/n};for(const k of rectKeys(rect(p,p,grid)))out.add(k);}return [...out];}
 function empty(dataset){return {schema:'serpent-isle-geographic-intent',version:1,datasetId:dataset,world:{width:WORLD,height:WORLD,unit:'world_tile',xDirection:'east',yDirection:'south'},baseGrid:BASE,defaultCategory:'unclassified',regions:[],cells:[],revision:0,createdAt:new Date().toISOString()};}
 function validate(input,dataset){
  if(!input||input.schema!=='serpent-isle-geographic-intent'||input.version!==1)throw Error('Unsupported geographic selection format/version.');
  if(input.datasetId!==dataset)throw Error('This selection belongs to a different original map dataset; no coordinates were imported.');
  if(input.world?.width!==WORLD||input.world?.height!==WORLD||input.world?.unit!=='world_tile'||input.world?.xDirection!=='east'||input.world?.yDirection!=='south'||input.baseGrid!==BASE||input.defaultCategory!=='unclassified')throw Error('World coordinate/grid contract differs.');
  if(!Array.isArray(input.regions)||input.regions.length>512||!Array.isArray(input.cells)||input.cells.length>SIDE*SIDE)throw Error('Invalid region/cell collection.');
  const ids=new Set(),regions=input.regions.map(r=>{if(!r||typeof r.id!=='string'||!/^[-\w]{1,80}$/.test(r.id)||ids.has(r.id)||!CATEGORIES.includes(r.category)||typeof r.name!=='string'||r.name.length>160||typeof r.notes!=='string'||r.notes.length>4000)throw Error('Invalid or duplicate region metadata.');ids.add(r.id);return {id:r.id,category:r.category,name:r.name,notes:r.notes};});
  const used=new Set(),cells=input.cells.map(c=>{if(!Array.isArray(c)||c.length!==3||!Number.isInteger(c[0])||!Number.isInteger(c[1])||c[0]<0||c[1]<0||c[0]>=SIDE||c[1]>=SIDE||!ids.has(c[2])||used.has(key(c[0],c[1])))throw Error('Invalid, duplicate or out-of-world intent cell.');used.add(key(c[0],c[1]));return [...c];}).sort((a,b)=>a[1]-b[1]||a[0]-b[0]);
  return {...empty(dataset),regions,cells,revision:Number.isSafeInteger(input.revision)&&input.revision>=0?input.revision:0,createdAt:typeof input.createdAt==='string'?input.createdAt:undefined};
 }
 function monitorBlocks(spans){const out=new Map();for(const [y,lo,hi]of spans)for(let x=lo;x<=hi;x++){const k=key(Math.floor(x/BASE),Math.floor(y/BASE));out.set(k,(out.get(k)||0)+1);}return out;}
 function conflicts(cells,regions,blocks){const cats=new Map(regions.map(r=>[r.id,r.category]));return cells.filter(c=>cats.get(c[2])==='migration'&&blocks.has(key(c[0],c[1]))).map(c=>({x:c[0]*BASE,y:c[1]*BASE,width:BASE,height:BASE,approvedDecision:'O1',overlapFloorTiles:blocks.get(key(c[0],c[1])),status:'OWNER_INTENT_CONFLICT; REQUIRES_RECONCILIATION'}));}
 return {WORLD,BASE,SIDE,CATEGORIES,key,unkey,screenToWorld,worldToScreen,inside,clamp,rect,rectKeys,stroke,empty,validate,monitorBlocks,conflicts};
});

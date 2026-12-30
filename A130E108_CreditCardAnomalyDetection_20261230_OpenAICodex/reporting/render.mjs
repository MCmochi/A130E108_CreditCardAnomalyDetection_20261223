import fs from 'node:fs'
import {Presentation,PresentationFile} from '@oai/artifact-tool'
for(const [file,out] of [['long','ProjectReport'],['short','ExecutionBrief']]){
const pages=JSON.parse(fs.readFileSync('reporting/'+file+'.json'))
const p=Presentation.create({slideSize:{width:1120,height:840}})
for(let [i,[title,rows,tab,cap]] of pages.entries()){
const s=p.slides.add(),navy='#0E303B',green='#006757'
s.background.fill=i?'#F8FAF9':navy
function label(n,v,x,y,w,h,size,c,bold=false){
let o=s.shapes.add({name:n,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}})
o.text=v;o.text.style={typeface:'Noto Sans CJK TC',fontSize:size+'pt',bold,color:c,verticalAlignment:'middle',autoFit:'none',insets:{top:0,bottom:0,left:0,right:0}}}
label('Title',title,60,i?52:193,1000,110,i?30:43,i?navy:'#FFFFFF',true)
if(!i){rows.forEach((v,k)=>label('subtitle'+k,v,65,340+k*90,990,70,23,'#A5E8D7'));continue}
if(tab){
let t=s.tables.add({left:60,top:194,width:1000,height:tab.length===6?345:290,rows:tab.length,columns:7,columnWidths:[217,148,148,133,132,106,116],values:tab})
tab.forEach((row,r)=>row.forEach((v,c)=>{let b=t.getCell(r,c);b.fill=r===0?navy:r===1?'#D6F2EA':r%2?'#EDF2F3':'#FFFFFF';b.text.style={typeface:'Noto Sans CJK TC',fontSize:'17pt',bold:r<2,alignment:c?'right':'left',color:r?navy:'#FFFFFF'}}))
label('interpretation',cap,60,565,985,153,20,navy)
}else rows.forEach((v,j)=>{label('number'+j,'0'+(j+1),60,176+184*j,75,142,23,green,true);label('paragraph'+j,v,152,176+184*j,895,142,21,navy)})
label('footer','A130E108    /    信用卡交易異常偵測',60,767,750,42,14,green)
label('page',String(i+1).padStart(2,'0')+' / '+pages.length,950,767,115,42,14,green)
}
await(await PresentationFile.exportPptx(p)).save(out+'.pptx')
for(let [i,s] of p.slides.items.entries())fs.writeFileSync('reporting/'+file+String(i).padStart(2,'0')+'.png',new Uint8Array(await(await p.export({slide:s,format:'png',scale:.35})).arrayBuffer()))
}

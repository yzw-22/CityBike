import fs from 'node:fs/promises'
import path from 'node:path'
import {Presentation,PresentationFile} from '@oai/artifact-tool'
const tools=process.env.SKILL_DIR+'/container_tools/'
const {makeSpeakerNotesParagraphs,finalizePresentation}=await import(tools+'artifact_tool_utils.mjs')
const {defineLayoutSlot,fillLayoutSlot}=await import(tools+'native_layout_slots.mjs')
const family='Arial',fontPolicy={basis:'design',families:[family],scriptFonts:{ea:'PingFang SC'}}
const slides=[
['城市的呼吸','纽约共享单车的 24 小时出行图谱','map17'],
['9 月记录了约 498 万次出发','工作日日均出发 17.98 万次，周末降至 12.83 万次，非会员的日均出发量却略有增加','overview'],
['工作日早晚各有一峰，周末高点在 15 时','工作日 8 时平均出发 13,423 次，17 时增至 18,418 次','clock'],
['从凌晨到深夜，曼哈顿的热点怎样变化？','圆面积表示站点日均借还总量，下方曲线表示全域工作日每小时平均出发量','hero'],
['同一座站，早上还车多，傍晚借车多','按站点汇总所有方向的借还，2,435 站中有 1,671 站早晚净流向相反。红色净流入，蓝色净流出','tide'],
['工作日 8 时，会员出发更集中','8 时出发占会员工作日行程的 8.09%，占非会员工作日行程的 4.42%','users'],
['回到第九大道和西三十三街','这个站在两峰的借还总量均居首，早上平均净流入 61.1 次，傍晚平均净流出 85.4 次','method']]
const deck=Presentation.create({slideSize:{width:1280,height:720}})
const master=deck.masters.add('CityBike'),layout=deck.layouts.add('Evidence')
layout.setParentLayoutId(master.id)
const style=(size,bold,color)=>({fontFamily:family,fontSize:size+'pt',bold,color})
const pos=(left,top,width,height)=>({left,top,width,height})
const slots=['Title','Subtitle'].map((name,i)=>defineLayoutSlot(layout,{name,type:i?'body':'title',index:i,position:pos(52,i?89:15,1180,i?49:72),style:style(i?18:32,!i,i?'#007E78':'#132E45')}))
const talk=(await fs.readFile('presentation/talk.md','utf8')).split('## ').slice(1)
const talkSlideIndexes=[0,1,2,3,4,5,6]
for(const [i,[title,sub,img]] of slides.entries()){
 const slide=deck.slides.add(i?{layoutId:layout.id}:{})
 const label=(name,str,position,sty)=>{
 let s=slide.shapes.add({name,geometry:'textbox',position,fill:'none',line:{fill:'none',style:'solid',width:0}})
 s.text=str;s.text.style=sty}
 if(i){fillLayoutSlot(slide,slots[0],title);fillLayoutSlot(slide,slots[1],sub)}
 else{
 label('Title',title,pos(58,217,630,120),style(62,true,'#132E45'))
 label('Subtitle',sub,pos(60,345,630,70),style(25,false,'#007E78'))
 label('Date','Citi Bike     2026 年 9 月',pos(61,440,575,55),style(18,false,'#415F77'))
 }
 const blob=await fs.readFile('outputs/figures/'+img+'.png')
 slide.images.add({blob,contentType:'image/png',alt:img,fit:'contain',position:i?pos(40,144,1200,550):pos(682,0,598,720)})
 slide.speakerNotes.text=makeSpeakerNotesParagraphs({cues:[talk[talkSlideIndexes[i]].trim().replaceAll('\n',' ')],sources:['Citi Bike https://citibikenyc.com/system-data','NYC DCP https://data.cityofnewyork.us/d/gthc-hcne']})
 await fs.writeFile('.build/s'+i+'.png',new Uint8Array(await (await deck.export({slide,format:'png',scale:1})).arrayBuffer()))
}
const dir=process.cwd(),candidatePath=path.resolve('.build/candidate.pptx')
await(await PresentationFile.exportPptx(deck)).save(candidatePath)
;(await import('node:child_process')).execFileSync('python3',['src/font.py'])
await finalizePresentation({workspaceDir:dir,candidatePath,finalPath:path.resolve(process.env.DECK_OUTPUT || 'presentation/CityBike.pptx'),pythonExecutable:process.env.RUNTIME+'/python/bin/python',integrityValidatorPath:tools+'inspect_presentation_package_integrity.py',layoutValidatorPath:tools+'inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],explicitTotalSlideCount:7,requiredNativeChartOwnerSlides:[],requiredNativeTableOwnerSlides:[],fontPolicy,verifyArtifactToolImport:true,receiptPath:path.resolve('.build/check-'+Date.now()+'.json')})

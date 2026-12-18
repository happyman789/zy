const fs=require('fs'),assert=require('assert'),{execFileSync}=require('child_process')
let nodes={},document={getElementById:i=>nodes[i]??={},createElement:()=>({click(){}})},scrollTo=()=>{}
class DOMParser{parseFromString(s){
let tree=JSON.parse(execFileSync('python',['-c',`import sys,json,xml.etree.ElementTree as ET
def item(e):return [e.tag.split('}')[-1],{('r:id' if k.endswith('}id') else k):v for k,v in e.attrib.items()},''.join(e.itertext()),list(map(item,e))]
print(json.dumps(item(ET.fromstring(sys.stdin.read()))))`],{input:s}))
function wrap([name,attr,textContent,children]){return {name,textContent,getAttribute:k=>attr[k],querySelectorAll(k){return children.map(wrap).flatMap(c=>[...(c.name==k?[c]:[]),...c.querySelectorAll(k)])},querySelector(k){return this.querySelectorAll(k)[0]}}}return wrap(tree)}}
eval(fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]+ `
;(async()=>{
for(let i=0;i<6;i++){go(i);assert($('app').innerHTML.length>100)}
M.models.forEach((m,i)=>m.examples.forEach(([s,y,z])=>assert.equal(predict(s,i),z)))
for(let name of ['demo.csv','demo.xlsx']){
let file=new Blob([fs.readFileSync(name)]);file.name=name;rows=[];await upload(file);console.log($('msg').textContent);assert.equal(rows.length,52)}
assert.equal(record(['a','没有发现头发']).tags.length,0)
sample();run(false);console.log($('res').innerHTML)
q='青禾';let a=filtered();assert(a.length&&a.length<52)
let content;URL.createObjectURL=b=>{content=b;return 'blob:mock'}
download(a,1);assert.equal(parse(await content.text()).length,a.length+1)
console.log('OK',a.length)
})()`)

import {readFile} from 'node:fs/promises'
import assert from 'node:assert/strict'
const source=await readFile('docs/_worker.js')
const {default:worker}=await import('data:text/javascript;base64,'+source.toString('base64'))
const request=p=>new Request('https://example.invalid'+p)
const env={ASSETS:{fetch:async()=>new Response('static')}}
assert.equal(await (await worker.fetch(request('/'),env)).text(),'static')
assert.equal((await worker.fetch(request('/health'),env)).status,503)
env.API_ORIGIN='https://backend.invalid'
globalThis.fetch=async req=>new Response(req.url+' '+req.method)
for (const path of ['/health','/ui/','/ui/gradio_api/info','/docs','/openapi.json']){
 assert.equal(await (await worker.fetch(request(path),env)).text(),env.API_ORIGIN+path+' GET')
}
const resp=await worker.fetch(new Request('https://example.invalid/predict',{method:'POST'}),env)
assert.equal(await resp.text(),env.API_ORIGIN+'/predict POST')
console.log('Worker mock routing: PASS (static, missing backend, UI, docs, health, predict)')

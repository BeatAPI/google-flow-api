import test from 'node:test';
import assert from 'node:assert/strict';
import {estimate,video,videoBody,task,wait,keyframe} from '../index.mjs';
test('six prices and bounded input',()=>{
 assert.deepEqual(['lite','fast'].flatMap(q=>['720p','1080p','4K'].map(r=>estimate(q,r,10).usd)),[1.5,2.5,7.5,3,4,9]);
 for(const x of [{prompt:''},{prompt:'x',quality:'quality'},{prompt:'x',frame:'file:///tmp/a'}])assert.throws(()=>videoBody(x));
 assert.throws(()=>task('../foo'));
});
test('mock frame to video',async()=>{
 process.env.BEATAPI_API_KEY='mock';
 const calls=[];
 global.fetch=async (url,init)=>{calls.push([url,init.body&&JSON.parse(init.body)]);return {ok:true,json:async()=>({data:{id:'task_1',status:'succeeded',output:{media:[{url:'https://example.org/a.png'}]}}})}};
 const frame=(await wait((await keyframe('glass')).id))[0].url;
 await video({prompt:'pan left',frame});
 assert.equal(calls[0][1].model,'nano-banana-3');
 assert.equal(calls[1][0],'https://api.beatapi.io/v1/tasks/task_1');
 assert.deepEqual(calls[2][1],{model:'veo-3.1',prompt:'pan left',quality:'lite',resolution:'720p',aspect_ratio:'16:9',images:[frame]});
});

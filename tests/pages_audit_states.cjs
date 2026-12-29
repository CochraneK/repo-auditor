// Exercise the published dashboard with a small DOM and no network or packages.
const assert = require("node:assert/strict");
const vm = require("node:vm");
const {readFileSync} = require("node:fs");
const source = readFileSync("docs/app.js", "utf8");
const repo = {name:"example", visibility:"public", latest_audit:"audits/example.md"};
const base = "a".repeat(40);
const next = "b".repeat(40);
const report = {
  repository:"CochraneK/example", audited_commit:base,
  findings:[{status:"open",severity:"P1",title:"Known issue"}],
  freshness:{ignore_paths:["audits/**","portfolio/registry.json"]}
};
const metadata = {filename:"audits/example.json"};
const tick = () => new Promise(resolve => setImmediate(resolve));

async function render({head=next, files=[metadata], status="ahead", offline, missing, denied, hold}={}){
  const elements = {};
  const getElementById = id => elements[id] ??= {
    value:"",innerHTML:"",classList:{add(){},remove(){}},addEventListener(){}
  };
  const response = data => ({ok:true,json:async()=>structuredClone(data)});
  const fetch = async url => {
    if(url.startsWith("./data/registry.json"))return response({repositories:[repo]});
    if(url.startsWith("./data/audits/"))return missing ? {ok:false,status:404} : response(report);
    if(url.startsWith("./"))return response({});
    if(offline)throw Error("offline");
    if(denied)return {ok:false,status:403};
    if(hold)await hold;
    if(url.includes("/commits?"))return response([{sha:head}]);
    assert.ok(url.endsWith("/compare/"+base+"..."+head));
    return response({status,files});
  };
  vm.runInNewContext(source,{
    fetch,window:{},localStorage:{getItem:()=>null},setTimeout,clearTimeout,AbortController,
    document:{documentElement:{dataset:{}},getElementById,querySelectorAll:()=>[],addEventListener(){}}
  });
  await tick();
  assert.equal(elements.error?.innerHTML||"","");
  return elements;
}

(async()=>{
  for(const options of [{head:base},{},{files:[{filename:"portfolio/registry.json"}]}]){
    const page=await render(options);
    assert.equal(page.freshAuditCount.textContent,1);
    assert.match(page.auditList.innerHTML,/Known issue/);
  }
  for(const options of [
    {files:[]},{status:"diverged"},{files:[{filename:"docs/app.js"}]},
    {files:[{...metadata,status:"renamed",previous_filename:"docs/app.js"}]},
    {files:[{...metadata,status:"renamed"}]},{files:[{filename:"audits-other/file.json"}]}
  ]){
    const page=await render(options);
    assert.equal(page.freshAuditCount.textContent,0);
    assert.match(page.auditMeta.textContent,/stale/);
  }
  for(const options of [{offline:true},{denied:true},{head:"invalid"},{files:Array(300).fill(metadata)}]){
    const page=await render(options);
    assert.match(page.auditList.innerHTML,/Known issue/);
    assert.match(page.auditMeta.textContent,/unverified/);
    assert.equal(page.freshAuditCount.textContent,"—");
    assert.match(page.attentionList.innerHTML,/1 P1/);
  }
  const missing=await render({missing:true});
  assert.match(missing.auditMeta.textContent,/unavailable/);
  assert.match(missing.auditList.innerHTML,/incomplete/);
  assert.doesNotMatch(missing.auditList.innerHTML,/No open/);
  let release;
  const delayed=await render({hold:new Promise(resolve=>{release=resolve})});
  assert.match(delayed.auditList.innerHTML,/Known issue/);
  assert.match(delayed.auditMeta.textContent,/checking/);
  release();
  await tick();
  assert.equal(delayed.freshAuditCount.textContent,1);
})().catch(error=>{console.error(error);process.exitCode=1});

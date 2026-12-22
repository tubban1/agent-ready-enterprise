import { createAuthClient } from "@neon/auth";
const RESOURCE="https://aent.world2.co/enterprise/mcp";
const el=id=>document.getElementById(id);
const status=s=>{el("status").textContent=s};
const route=document.body.dataset.page;
const getParams=()=>new URLSearchParams(location.search);
const sha=async s=>new Uint8Array(await crypto.subtle.digest("SHA-256",new TextEncoder().encode(s)));
const b64=b=>btoa(String.fromCharCode(...b)).replaceAll("+","-").replaceAll("/","_").replaceAll("=","");
const random=()=>b64(crypto.getRandomValues(new Uint8Array(32)));
let token=null,client,config,project=null;
async function call(name,args={}){
 const r=await fetch("/enterprise/mcp",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json, text/event-stream","Authorization":"Bearer "+token},body:JSON.stringify({jsonrpc:"2.0",id:crypto.randomUUID(),method:"tools/call",params:{name,arguments:args}})});
 if(r.status===401){token=null;throw Error("Authorization expired. Sign in again.")}
 if(!r.ok)throw Error("Workspace unavailable");
 const j=await r.json();if(j.error||j.result?.isError)throw Error(j.result?.content?.[0]?.text??"Request failed");
 return JSON.parse(j.result.content[0].text);
}
function appendOption(select,v,t){const o=document.createElement("option");o.value=v;o.textContent=t;select.append(o)}
async function refresh(){
 let [tenants,projects]=await Promise.all([call("list_tenants"),call("list_projects")]);
 el("tenant").replaceChildren();for(const t of tenants.filter(t=>t.role==="OWNER"))appendOption(el("tenant"),t.tenant_id,t.tenant_id);
 el("project").replaceChildren();appendOption(el("project"),"","Choose project");for(const p of projects)appendOption(el("project"),p.project_id,p.title+" · "+p.role);
 status("Signed in. "+projects.length+" accessible projects.");el("workspace").hidden=false;
}
async function openProject(pid){if(!pid){project=null;el("details").hidden=true;return}project=await call("get_project",{project_id:pid});el("details").hidden=false;el("role").textContent=project.role+" · Revision "+project.revision;el("tasks").replaceChildren();el("criterion").replaceChildren();const seen=new Set();for(const [id,t] of Object.entries(project.tasks)){appendOption(el("tasks"),id,id+" · "+t.operation+" · "+project.state.tasks[id].status);for(const c of t.criteria){if(!seen.has(c)){appendOption(el("criterion"),c,c);seen.add(c)}}}el("data").textContent=JSON.stringify(project.state,null,2);el("implementation").hidden=project.role!=="IMPLEMENTER";el("review").hidden=project.role!=="REVIEWER";}
async function update(name,args){if(!project)throw Error("Choose project");await call(name,{project_id:project.project_id,revision:project.revision,...args});await openProject(project.project_id);status("Saved and read back.")}
function bind(id,fn){el(id).addEventListener("submit",async e=>{e.preventDefault();try{await fn()}catch(e){status(e.message??"Request unavailable")}})}
async function begin(){
 const meta=await fetch(config.issuer+"/.well-known/oauth-authorization-server").then(r=>r.json());
 if(meta.issuer!==config.issuer||!meta.authorization_endpoint?.startsWith(config.issuer+"/"))throw Error("Unexpected issuer");
 const verifier=random(),state=random();
 sessionStorage.setItem("aent.pkce",JSON.stringify({verifier,state,at:Date.now()}));
 const u=new URL(meta.authorization_endpoint);for(const [k,v] of Object.entries({response_type:"code",client_id:config.client_id,redirect_uri:location.origin+"/enterprise.html",resource:RESOURCE,scope:"openid",state,code_challenge:b64(await sha(verifier)),code_challenge_method:"S256"}))u.searchParams.set(k,v);location.assign(u.href);
}
async function workspace(){
 bind("signin",begin);el("signin-button").disabled=false;
 const p=getParams();
 if(p.has("code")){
  const saved=JSON.parse(sessionStorage.getItem("aent.pkce")??"null");sessionStorage.removeItem("aent.pkce");history.replaceState({},"",location.pathname);
  if(!saved||saved.state!==p.get("state")||Date.now()-saved.at>600000)throw Error("Invalid or expired OAuth state");
  const meta=await fetch(config.issuer+"/.well-known/oauth-authorization-server").then(r=>r.json());
  if(meta.issuer!==config.issuer||!meta.token_endpoint?.startsWith(config.issuer+"/"))throw Error("Unexpected issuer");
  const r=await fetch(meta.token_endpoint,{method:"POST",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:new URLSearchParams({grant_type:"authorization_code",client_id:config.client_id,redirect_uri:location.origin+"/enterprise.html",resource:RESOURCE,code:p.get("code"),code_verifier:saved.verifier})});
  const j=await r.json();if(!r.ok||!j.access_token)throw Error("OAuth token exchange failed");token=j.access_token;
  await refresh();
 }else if(p.has("error")){history.replaceState({},"",location.pathname);status("Authorization denied or expired.")}
 el("project").onchange=async()=>{try{await openProject(el("project").value)}catch(e){status(e.message)}};
 bind("create",async()=>{await call("create_project",{tenant_id:el("tenant").value,title:el("title").value});await refresh()});
 bind("evidence",()=>update("attach_evidence",{criterion:el("criterion").value,sha256:el("hash").value,classification:el("classification").value}));
 bind("submit-task",()=>update("submit_task",{task_id:el("tasks").value,evidence_ids:el("evidence-ids").value.split(",").map(x=>x.trim()).filter(Boolean)}));
 bind("review-task",()=>update("review_task",{task_id:el("tasks").value,decision:el("decision").value,review_reference:el("reference").value}));
 el("logout").onclick=()=>{token=null;sessionStorage.removeItem("aent.pkce");location.replace("/enterprise.html")};
}
async function main(){
 const r=await fetch("/api/enterprise_config",{cache:"no-store"});config=await r.json();
 if(!r.ok||!config.issuer)throw Error("Enterprise onboarding is not enabled.");
 client=createAuthClient(config.issuer);
 if(route==="login"){
  el("login-button").disabled=false;bind("login",async()=>{const {data,error}=await client.signIn.email({email:el("email").value,password:el("password").value});el("password").value="";if(error)throw Error("Sign-in failed");if(!data?.redirect){const result=await client.oauth2.continue({selected:true});if(result.error)throw Error("Expired authorization request")}});
  const {data}=await client.getSession();if(data?.user){const r=await client.oauth2.continue({selected:true});if(r.error)status("Authorization link expired. Return to your application.");}
 }else if(route==="consent"){
  const p=getParams();const {data:c,error}=await client.oauth2.publicClient({query:{client_id:p.get("client_id")??""}});
  if(error||!c)throw Error("Unable to verify requesting client");
  el("client").textContent=c.client_name??c.name??p.get("client_id");el("scope").textContent=p.get("scope")??"";el("resource").textContent=p.get("resource")??"";
  if(p.get("resource")!==RESOURCE)throw Error("Unexpected resource");
  const uris=c.redirect_uris??[];el("redirects").textContent=uris.map(x=>{try{return new URL(x).host}catch{return "Invalid URI"}}).join(", ")||"Not provided";
  if(uris.length&&uris.every(x=>/^https?:\/\/(localhost|127\.0\.0\.1|\[::1\])[:/]/.test(x)))status("All client redirects are loopback. Only approve if you initiated this on your device.");
  el("approve").disabled=false;el("deny").disabled=false;
  for(const [id,accept] of [["approve",true],["deny",false]])el(id).onclick=async()=>{el("approve").disabled=el("deny").disabled=true;const {error}=await client.oauth2.consent({accept});if(error)status("Consent request expired or invalid.")};
 }else {status("Sign in to your enterprise workspace.");await workspace();}
}
main().catch(e=>status(e.message??"Authorization unavailable"));

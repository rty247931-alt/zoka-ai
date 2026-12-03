const form=document.getElementById("chat-form");
const input=document.getElementById("message");
const list=document.getElementById("messages");
const send=document.getElementById("send");
const statusEl=document.getElementById("status");
const dialog=document.getElementById("settings-dialog");
const apiInput=document.getElementById("api-url");
const settingsStatus=document.getElementById("settings-status");
let history=[];
let busy=false;
let API_BASE=(localStorage.getItem("mostafa_api_url")||"").replace(/\/$/,"");
function status(text,error=false){statusEl.textContent=text;statusEl.classList.toggle("error",error)}
function settingsMessage(text,error=false){settingsStatus.textContent=text;settingsStatus.classList.toggle("error",error)}
function addBubble(text,role){const oldWelcome=document.getElementById("welcome");if(oldWelcome)oldWelcome.remove();const el=document.createElement("div");el.className="bubble "+role;el.textContent=text;list.appendChild(el);list.scrollTop=list.scrollHeight;return el}
async function checkServer(base){const res=await fetch(base+"/api/health",{method:"GET"});if(!res.ok)throw new Error("السيرفر لم يستجب بشكل سليم");const data=await res.json();if(data.model_loaded!==true)throw new Error("السيرفر يعمل لكن النموذج لم يكتمل تحميله بعد");return data}
async function refreshStatus(){if(!API_BASE){status("النموذج غير متصل — اضغط «ربط السيرفر»",true);return}try{await checkServer(API_BASE);status("Mostafa AI متصل وجاهز")}catch(e){status("السيرفر غير متاح حاليًا: "+e.message,true)}}
async function ask(text){if(busy||!text.trim())return;if(!API_BASE){addBubble("لسه محتاجين نربط سيرفر النموذج. اضغط زر «ربط السيرفر» بعد ما نجهز السيرفر.","assistant");status("النموذج غير متصل بعد",true);return}busy=true;send.disabled=true;addBubble(text,"user");const wait=addBubble("يفكر Mostafa AI الآن…","assistant");status("جارٍ توليد الرد");try{const res=await fetch(API_BASE+"/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message:text,history})});const data=await res.json();if(!res.ok)throw new Error(data.detail||"تعذر الاتصال بالخادم");wait.textContent=data.reply;history.push({role:"user",content:text},{role:"assistant",content:data.reply});history=history.slice(-20);status("متصل — Mostafa AI جاهز")}catch(e){wait.textContent="حدثت مشكلة في الاتصال: "+e.message;status("تعذر الاتصال بالنموذج",true)}finally{busy=false;send.disabled=false;input.focus();list.scrollTop=list.scrollHeight}}
form.addEventListener("submit",e=>{e.preventDefault();const text=input.value.trim();if(!text)return;input.value="";ask(text)});
document.getElementById("new-chat").addEventListener("click",()=>{history=[];list.innerHTML='<section class="welcome" id="welcome"><div class="welcome-logo">M</div><h1>محادثة جديدة</h1><p>ابدأ بسؤالك الأول.</p></section>';status(API_BASE?"محادثة جديدة":"النموذج غير متصل بعد",!API_BASE)});
document.querySelectorAll("[data-prompt]").forEach(b=>b.addEventListener("click",()=>ask(b.dataset.prompt)));
input.addEventListener("keydown",e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();form.requestSubmit()}});
document.getElementById("settings-open").addEventListener("click",()=>{apiInput.value=API_BASE;settingsMessage("");dialog.showModal()});
document.getElementById("settings-cancel").addEventListener("click",()=>dialog.close());
document.getElementById("settings-test").addEventListener("click",async()=>{const base=apiInput.value.trim().replace(/\/$/,"");if(!base){settingsMessage("اكتب رابط السيرفر أولًا",true);return}try{settingsMessage("جارٍ اختبار الاتصال…");await checkServer(base);settingsMessage("الاتصال ناجح والنموذج جاهز")}catch(e){settingsMessage(e.message,true)}});
document.getElementById("settings-form").addEventListener("submit",e=>{e.preventDefault();const base=apiInput.value.trim().replace(/\/$/,"");if(!base){settingsMessage("اكتب رابط السيرفر أولًا",true);return}try{new URL(base)}catch{settingsMessage("الرابط غير صحيح",true);return}API_BASE=base;localStorage.setItem("mostafa_api_url",base);dialog.close();refreshStatus()});
refreshStatus();
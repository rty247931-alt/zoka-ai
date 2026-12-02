const form=document.getElementById("chat-form");
const input=document.getElementById("message");
const list=document.getElementById("messages");
const send=document.getElementById("send");
const statusEl=document.getElementById("status");
const welcome=document.getElementById("welcome");
let history=[];
let busy=false;
const API_BASE=(localStorage.getItem("mostafa_api_url")||"").replace(/\/$/,"");
function status(text,error=false){statusEl.textContent=text;statusEl.classList.toggle("error",error)}
function addBubble(text,role){if(document.getElementById("welcome"))document.getElementById("welcome").remove();const el=document.createElement("div");el.className="bubble "+role;el.textContent=text;list.appendChild(el);list.scrollTop=list.scrollHeight;return el}
async function ask(text){if(busy||!text.trim())return;if(!API_BASE){addBubble("الواجهة منشورة، لكن سيرفر الذكاء الاصطناعي لم يتم ربطه بعد. عند تجهيز رابط السيرفر سنربطه هنا.","assistant");status("النموذج غير متصل بعد",true);return}busy=true;send.disabled=true;addBubble(text,"user");const wait=addBubble("يفكر Mostafa AI الآن…","assistant");status("جارٍ توليد الرد");try{const res=await fetch(API_BASE+"/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message:text,history})});const data=await res.json();if(!res.ok)throw new Error(data.detail||"تعذر الاتصال بالخادم");wait.textContent=data.reply;history.push({role:"user",content:text},{role:"assistant",content:data.reply});history=history.slice(-20);status("متصل");}catch(e){wait.textContent="حدثت مشكلة: "+e.message;status("تعذر الاتصال بالنموذج",true)}finally{busy=false;send.disabled=false;input.focus();list.scrollTop=list.scrollHeight}}
form.addEventListener("submit",e=>{e.preventDefault();const text=input.value.trim();if(!text)return;input.value="";ask(text)});
document.getElementById("new-chat").addEventListener("click",()=>{history=[];list.innerHTML='<section class="welcome" id="welcome"><div class="welcome-logo">M</div><h1>أهلاً بك في Mostafa AI</h1><p>اسألني أي سؤال، وسأحاول مساعدتك.</p></section>';status(API_BASE?"محادثة جديدة":"النموذج غير متصل بعد",!API_BASE)});
document.querySelectorAll("[data-prompt]").forEach(b=>b.addEventListener("click",()=>ask(b.dataset.prompt)));
input.addEventListener("keydown",e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();form.requestSubmit()}});
status(API_BASE?"تم حفظ رابط السيرفر":"الواجهة جاهزة — النموذج غير متصل بعد",!API_BASE);

import os, shutil
s = open('index.html', encoding='utf-8').read()
if 'id="fx"' in s: raise SystemExit('متركّب من قبل')

CSS = '''<style id="fx">
.fx{min-width:48px;min-height:48px;touch-action:manipulation;-webkit-tap-highlight-color:transparent;filter:drop-shadow(0 5px 3px #0009)}
.fxs{position:absolute;display:block;border-radius:14px;background:#06101fe6;box-shadow:inset 0 3px 8px #000;pointer-events:none}
.fxmain{overflow:hidden;animation:fxp 1.6s ease-in-out infinite!important}
.fxmain::after{content:""!important;position:absolute;inset:0!important;width:auto!important;height:auto!important;border:0!important;border-radius:inherit;pointer-events:none;background:linear-gradient(110deg,transparent 40%,#fff9 50%,transparent 60%) 200% 0/250% 100% no-repeat;animation:fxs 3s linear infinite!important}
@keyframes fxp{50%{scale:1.04}}
@keyframes fxs{0%{background-position:150% 0}30%,100%{background-position:-50% 0}}
.fx:disabled{opacity:.45;filter:grayscale(1)!important;animation:none!important;pointer-events:none}
.fx:disabled::after{display:none!important}
#shopList button.sel{animation:fxg 1.2s ease-in-out infinite alternate}
@keyframes fxg{from{box-shadow:0 0 5px #ffc23c}to{box-shadow:0 0 20px 4px #ffc23c}}
</style>'''

JS = r'''<script>/*fx: مكوّن الأزرار*/(()=>{
const MAIN='#go,#again,#roomStart,#shopBuy,#suDone,.skgo,.skh[aria-label=bots],.skh[aria-label=friends],.sx.green';
const last={};
function Button(b){
 if(b.fx)return; b.fx=1; b.classList.add('fx');
 if(b.matches(MAIN))b.classList.add('fxmain');
 if(getComputedStyle(b).position==='static')b.style.position='relative';
 let a;
 const down={scale:.92,filter:'brightness(.85) drop-shadow(0 1px 1px #0009)'},
       up={scale:1,filter:'brightness(1) drop-shadow(0 5px 3px #0009)'};
 b.addEventListener('pointerdown',()=>{if(b.disabled)return;a?.cancel();
  a=b.animate([up,down],{duration:80,fill:'forwards'});navigator.vibrate?.(15)});
 const release=()=>{if(!a)return;a.cancel();a=null;
  b.animate([down,up],{duration:150,easing:'cubic-bezier(.3,1.8,.5,1)'})};
 for(const n of['pointerup','pointercancel','pointerleave'])b.addEventListener(n,release);
}
// أزرار الصور: كل زر يأخذ قطعته من الصورة، وتحته تجويف وظل
function picture(b){
 const p=b.parentElement,img=p.style.backgroundImage;
 if(!img||!b.offsetWidth)return;
 if(!b.sock){b.sock=document.createElement('i');b.sock.className='fxs';p.insertBefore(b.sock,b)}
 const x=b.offsetLeft,y=b.offsetTop,set=(k,v)=>b.style.setProperty(k,v,'important');
 Object.assign(b.sock.style,{left:x+'px',top:y+'px',width:b.offsetWidth+'px',height:b.offsetHeight+'px',
  visibility:getComputedStyle(b).visibility});
 set('background-image',img);set('background-size',p.offsetWidth+'px '+p.offsetHeight+'px');
 set('background-position',-x+'px '+-y+'px');set('border-radius','14px');
}
function scan(){document.querySelectorAll('button').forEach(Button);
 document.querySelectorAll('.skh,.skgo').forEach(picture)}
new MutationObserver(()=>document.querySelectorAll('button').forEach(Button))
 .observe(document.body,{childList:true,subtree:true});
setInterval(scan,300);scan();
// منع التنفيذ مرتين (أزرار المعركة مستثناة لأنها تحتاج ضغطاً سريعاً)
addEventListener('click',e=>{const b=e.target.closest('button');
 if(!e.isTrusted||!b||b.closest('#hud'))return;
 const k=b.id||b.getAttribute('aria-label')||b.textContent,t=Date.now();
 if(t-(last[k]||0)<400){e.preventDefault();e.stopImmediatePropagation();return}
 last[k]=t},true);
})();</script>'''

shutil.copy('index.html', '../index.before-buttons.html')
# حذف حركة الضغط القديمة حتى لا تتعارض
s = s.replace("b.animate([{scale:1},{scale:.93,filter:'brightness(1.5)'},{scale:1}],220);", '')
n = s.rfind('</body>')
open('index.html', 'w', encoding='utf-8').write(s[:n] + CSS + JS + s[n:])

m = os.path.expanduser('~/game/android/app/src/main/AndroidManifest.xml')
if os.path.exists(m):
    x = open(m, encoding='utf-8').read()
    if 'android.permission.VIBRATE' not in x:
        x = x.replace('<application', '<uses-permission android:name="android.permission.VIBRATE"/>\n    <application', 1)
        open(m, 'w', encoding='utf-8').write(x)
print('BUTTONS OK')

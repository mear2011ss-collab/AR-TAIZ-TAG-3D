(()=>{const $=i=>document.getElementById(i),D=__D__;
const add=(p,cls,css='')=>{const e=document.createElement('div');e.className=cls;e.style.cssText=css;p.append(e);return e};
const box=(e,x,y,w,h,W,H)=>Object.assign(e.style,{left:x/W*100+'%',top:y/H*100+'%',width:w/W*100+'%',height:h/H*100+'%'});
const st=$('start'),V={};
const spec={main:[1344,756,[['bots',868,163,396,110],['train',868,290,396,116],['friends',868,419,396,112],['shopBtn',868,558,396,108]]],
friends:[1344,756,[['host',490,184,396,115],['join',490,462,396,112],['back',624,590,136,52]]],
modes:[1454,672,[['pickCoop',530,80,442,130],['pickDuel',530,230,442,132],['pickFour',530,380,442,132],['back',674,535,155,58]]]};
for(const k in spec){const[W,H,B]=spec[k],v=V[k]=add(st,'skv');v.style.backgroundImage=`url(ui/${k}.jpg)`;
 D[k].forEach(([x,y,w,h],j)=>{const d=add(v,'skd');box(d,x,y,w,h,W,H);d.style.animationDelay=-j*.7+'s';d.style.backgroundImage=`url(ui/${k}${j}.png)`;add(d,'skf','left:24%');add(d,'skf','left:68%')});
 for(const[id,x,y,w,h]of B){const b=document.createElement('button');b.type='button';b.className='skh';b.setAttribute('aria-label',id);box(b,x,y,w,h,W,H);b.onclick=()=>$(id)?.click();v.append(b)}}
const code=$('code'),mine=document.createElement('input');mine.className='skc';mine.inputMode='numeric';mine.placeholder=' ';mine.setAttribute('aria-label','رمز الغرفة');box(mine,492,318,396,115,1344,756);mine.oninput=()=>{code.value=mine.value;code.dispatchEvent(new Event('input'))};V.friends.append(mine);
const card=add(V.main,'skp');box(card,120,300,525,170,1344,756);
const intro=$('intro'),go=intro.querySelector('button'),ld=$('introLoad');intro.append(go,ld);go.classList.add('skgo');
const bar=add(intro,'skl');
setInterval(()=>{const m=$('pickMode').style.display==='flex'?'modes':st.classList.contains('friends')?'friends':'main';for(const k in V)V[k].style.display=k===m?'block':'none';
 const t=id=>$(id)?.textContent||'';const h=`<b>${t('pName').replace(/</g,'&lt;')}</b><span>المستوى ${t('pLevel')}</span><i><u style="width:${$('pXp')?.style.width||0}"></u></i><small>${t('pXpText')}</small><b class="c" dir="ltr">${t('pCoins')}</b>`;if(card.h!==h)card.innerHTML=card.h=h;
 if(intro.isConnected){const ready=go.style.visibility!=='hidden';intro.style.backgroundImage=`url(ui/${ready?'start':'load'}.jpg)`;bar.hidden=ready;bar.innerHTML=`<i><u style="width:${$('introFill')?.style.width||0}"></u></i>${t('introPct')}`}},200);
addEventListener('pointerdown',e=>{const b=e.target.closest('button');if(!b||b.closest('#hud'))return;b.animate([{scale:1},{scale:.93,filter:'brightness(1.5)'},{scale:1}],220);
 const r=add(document.body,'skr',`left:${e.clientX}px;top:${e.clientY}px`);setTimeout(()=>r.remove(),450)},true);
})();
(()=>{const $=i=>document.getElementById(i),W=1454,H=672;
const el=(p,c,x,y,w,h,t='div')=>{const e=document.createElement(t);e.className=c;Object.assign(e.style,{left:x/W*100+'%',top:y/H*100+'%',width:w/W*100+'%',height:h/H*100+'%'});p.append(e);return e};
const set=(e,h)=>{if(e.h!==h)e.innerHTML=e.h=h};
const shop=$('shop'),view=$('shopView');if(!shop)return;const ui=el(shop,'sx',0,0,W,H);shop.append(view);
const money=el(ui,'sx t',72,38,112,36),name=el(ui,'sx t big',92,135,292,66),buy=el(ui,'sx t',112,478,250,128,'button');buy.onclick=()=>$('shopBuy').click();
el(ui,'sx',1352,18,84,84,'button').onclick=()=>$('shopClose').click();
const bars=[['stPow',262],['stRate',343],['stMag',424]].map(([id,y])=>[id,el(ui,'sx bar',108,y,258,18)]);
const rows=[108,201,286,371,458,543].map((y,i)=>{const r=el(ui,'sx row',1101,y,332,68,'button');r.onclick=()=>$('shopList').children[i]?.click();return r});
const card=document.querySelector('.skp'),main=card.parentNode;card.remove();
const cw=(c,x,y,w,h)=>{const e=el(main,'sx '+c,0,0,0,0);Object.assign(e.style,{left:x/1344*100+'%',top:y/756*100+'%',width:w/1344*100+'%',height:h/756*100+'%'});return e};
const pn=cw('t r',250,330,272,38),bar=cw('bar',136,379,384,14),xp=cw('t r sm',135,405,386,26),co=cw('t r gold',400,438,122,30),lv=cw('t dark',555,388,56,46);
const t=i=>($(i)?.textContent||'').replace(/</g,'&lt;'),fill=i=>`<u style="width:${$(i)?.style.width||0}"></u>`;
setInterval(()=>{set(pn,t('pName'));set(bar,fill('pXp'));set(xp,t('pXpText'));set(co,t('pCoins'));set(lv,t('pLevel'));
 if(shop.style.display!=='flex')return;const L=[...$('shopList').children],ak=t('shopName')==='AK-74';
 view.style.display=ak?'none':'block';set(money,t('shopMoney'));set(name,ak?'':t('shopName'));name.classList.toggle('plate',!ak);
 bars.forEach(([id,b])=>{set(b,ak?'':fill(id));b.classList.toggle('on',!ak)});
 const label=t('shopBuy'),asPic=ak&&label.includes('10000');set(buy,asPic?'':label);buy.classList.toggle('green',!asPic);
 rows.forEach((r,i)=>{const s=L[i];if(!s)return;r.style.backgroundImage=`url(ui/${s.className==='sel'?'gold':'blue'}.jpg)`;set(r,`<i>${s.querySelector('small')?.textContent||''}</i><b>${s.querySelector('span')?.textContent||''}</b>`)})},200);
})();

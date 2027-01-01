import shutil
s = open('index.html', encoding='utf-8').read()
HOOK = 'view.pivot.add(holder);'
if 'id="shop2"' in s: raise SystemExit('متركّب من قبل')
if HOOK not in s: raise SystemExit('لم أجد مكان المتجر')

# حدود سوداء كرتونية حول السلاح
OUTLINE = r'''{const L=[];model.traverse(o=>{if(o.isMesh&&o.visible&&!o.userData.ol)L.push(o)});
const mat=new THREE.MeshBasicMaterial({color:0x07090d,side:THREE.BackSide,skinning:false}),sk=mat.clone();sk.skinning=true;
for(const m of [mat,sk])m.onBeforeCompile=h=>{h.vertexShader=h.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
vec3 on=normal;
#ifdef USE_SKINNING
mat4 sm=skinWeight.x*boneMatX+skinWeight.y*boneMatY+skinWeight.z*boneMatZ+skinWeight.w*boneMatW;
on=(bindMatrixInverse*sm*bindMatrix*vec4(normal,0.)).xyz;
#endif
vec2 d=(projectionMatrix*modelViewMatrix*vec4(on,0.)).xy;
gl_Position.xy+=d/max(length(d),1e-5)*.007*gl_Position.w;`)};
for(const o of L){const l=o.isSkinnedMesh?new THREE.SkinnedMesh(o.geometry,sk):new THREE.Mesh(o.geometry,mat);
if(o.isSkinnedMesh)l.bind(o.skeleton,o.bindMatrix);l.position.copy(o.position);l.quaternion.copy(o.quaternion);l.scale.copy(o.scale);
l.userData.ol=1;l.frustumCulled=false;o.parent.add(l);}}
'''

# متجر مبني بالكامل بالكود (بدون صورة)
CSS = '''<style id="shop2">
#shop#shop#shop#shop{background:radial-gradient(circle at 50% 45%,#1d4a68,#0c1a2c 70%)!important}
#shop#shop>.sx{display:none!important}
#shop#shop#shop>header,#shop#shop#shop #shopList,#shop#shop#shop #shopInfo,#shop#shop#shop #shopNote{visibility:visible!important}
#shop header span{color:#ffc14d;font:900 24px system-ui;text-shadow:0 3px 0 #6b3500,0 0 14px #ffae2a}
#shop #shopMoney{font-size:15px;color:#fff;background:#14263f;border:3px solid #8fa3b8;border-radius:10px;padding:3px 16px;text-shadow:none}
#shop #shopClose{background:linear-gradient(#ffb347,#c76a12);border:3px solid #cfd5da;box-shadow:0 4px 0 #0007}
#shop #shopList button{border:3px solid #7f95ab;border-radius:10px;background:linear-gradient(#3a6288,#1f3a58);color:#fff;font:900 italic 16px system-ui;box-shadow:inset 0 2px 0 #fff3,0 3px 0 #0008}
#shop #shopList small{color:#ffd23a;font-size:14px}
#shop #shopList button.sel{border-color:#ffe08a;background:linear-gradient(#ffc23c,#c47a0c);box-shadow:0 0 16px #ffc23c}
#shop #shopList button.sel small{color:#fff}
#shop #shopInfo{justify-content:flex-start;padding:10px;border:4px solid #8fa3b8;border-radius:12px;background:linear-gradient(#2c5578,#152c47 45%);box-shadow:0 0 0 3px #d99a1e;color:#fff;font-weight:800;overflow:auto}
#shop #shopInfo h2{text-align:center;color:#ffc14d;text-shadow:0 3px 0 #5a2e00}
#shop .stat{height:12px;margin-top:3px;border:2px solid #7f95ab;border-radius:8px;background:#0c1a2c;overflow:hidden}
#shop .stat i{display:block;height:100%;transition:width .5s;background:repeating-linear-gradient(90deg,transparent 0 13px,#0c1a2c 13px 15px),linear-gradient(90deg,#f04a1c,#ffd23a)}
#shop #shopBuy{margin-top:auto;background:linear-gradient(#7be052,#2c8c22);color:#fff;border:4px solid #f0b42c;border-radius:12px;box-shadow:0 4px 0 #0008;animation:sp 1.6s infinite}
#shop #shopBuy:disabled{animation:none;filter:saturate(.6)}
@keyframes sp{50%{filter:brightness(1.2)}}
#shop#shop #shopView{position:relative!important;border:4px solid #8fa3b8;border-radius:10px;box-shadow:0 0 0 3px #d99a1e,inset 0 0 30px #38d6ff99;background:repeating-linear-gradient(90deg,#6fd8ff14 0 1px,transparent 1px 34px),repeating-linear-gradient(#6fd8ff14 0 1px,transparent 1px 34px),#12344c}
#shop#shop #shopView::before{display:block!important;content:"";position:absolute;inset:0;background:linear-gradient(#aef0ff66,#6fd8ff18 80%,transparent);clip-path:polygon(38% 0,62% 0,80% 85%,20% 85%);animation:sp 2s infinite}
#shop#shop #shopView::after{display:block!important;content:"";position:absolute;left:22%;right:22%;top:auto;bottom:6%;width:auto;height:15%;transform:none;border-radius:50%;background:radial-gradient(#fff,#7fe6ff 35%,#53748f 55%,#233b52 70%);box-shadow:0 7px 0 #7f95ab,0 0 24px #4fdcff}
#shop #shopCanvas{z-index:1}
</style>
<script>(()=>{const v=document.getElementById('shopView'),i=document.getElementById('shopInfo');if(v&&i){i.parentNode.insertBefore(v,i);v.removeAttribute('style')}})()</script>
'''
shutil.copy('index.html', '../index.before-shop.html')
s = s.replace(HOOK, OUTLINE + HOOK, 1)
n = s.rfind('</body>')
open('index.html', 'w', encoding='utf-8').write(s[:n] + CSS + s[n:])
print('SHOP OK')

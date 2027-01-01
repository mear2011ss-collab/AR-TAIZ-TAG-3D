import json,shutil,re
s=open('index.html',encoding='utf-8').read()
if 'id="skin2"' in s: s=open('../index.before-ui.html',encoding='utf-8').read()
else: shutil.copy('index.html','../index.before-ui.html')
k='view.pivot.add(holder);'
toon='model.traverse(o=>{if(o.isMesh){const f=m=>new THREE.MeshToonMaterial({map:m.map,color:m.color,skinning:!!o.isSkinnedMesh});o.material=Array.isArray(o.material)?o.material.map(f):f(o.material)}}); '
print('ستايل الأسلحة: '+('تم' if k in s else 'لم أجد مكانه'))
s=s.replace(k,toon+k,1)
js=open('skin.js',encoding='utf-8').read().replace('__D__',open('drones.json').read())
add='<style id="skin2">'+open('skin.css',encoding='utf-8').read()+'</style><script>'+js+'</script>'
i=s.rfind('</body>');open('index.html','w',encoding='utf-8').write(s[:i]+add+s[i:])
print('تم تركيب التصميم')

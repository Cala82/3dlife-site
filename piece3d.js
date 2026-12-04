{
/* pièce 3D sous éclairage de vitrine ; si la 3D ne peut pas tourner, l'image fixe reste affichée */
const cv=document.getElementById('piece'),img=document.getElementById('piece-img');
try{
  if(!window.THREE||!cv)throw new Error('three absent');
  const r=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true});r.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
  const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(32,1,.1,100);cam.position.set(0,.4,9);
  const m=new THREE.Mesh(new THREE.TorusKnotGeometry(1.25,.42,260,40,2,3),new THREE.MeshStandardMaterial({color:0xc9ced4,metalness:.55,roughness:.38}));sc.add(m);
  const key=new THREE.SpotLight(0xffffff,2.2,30,.5,.6);key.position.set(3,7,6);sc.add(key);
  const rim=new THREE.DirectionalLight(0x9fc0d6,1.1);rim.position.set(-6,2,-4);sc.add(rim);
  sc.add(new THREE.AmbientLight(0xffffff,.22));
  const still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fit=()=>{const w=cv.clientWidth||1,h=cv.clientHeight||1;r.setSize(w,h,false);cam.aspect=w/h;
    const wide=w>760;m.position.set(wide?2.2:0,wide?.9:.2,0);m.scale.setScalar(wide?1:.85);cam.updateProjectionMatrix();r.render(sc,cam)};
  if(window.ResizeObserver){const ro=new ResizeObserver(fit);ro.observe(cv)}else{window.addEventListener('resize',fit)}
  m.rotation.set(.5,.3,0);fit();
  if(img)img.style.display='none';
  const loop=t=>{m.rotation.y=.3+t*.00022;m.rotation.x=.5+Math.sin(t*.0003)*.12;r.render(sc,cam);requestAnimationFrame(loop)};
  if(!still)requestAnimationFrame(loop);
}catch(e){if(cv)cv.style.display='none'}
}

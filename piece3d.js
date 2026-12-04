{
/* pièce 3D sous éclairage de vitrine */
const cv=document.getElementById('piece');
if(window.THREE&&cv){
  const r=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true});r.setPixelRatio(Math.min(devicePixelRatio,2));
  const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(32,1,.1,100);cam.position.set(0,.4,9);
  const geo=new THREE.TorusKnotGeometry(1.25,.42,260,40,2,3);
  const mat=new THREE.MeshStandardMaterial({color:0xc9ced4,metalness:.55,roughness:.38});
  const m=new THREE.Mesh(geo,mat);sc.add(m);
  const key=new THREE.SpotLight(0xffffff,2.2,30,.5,.6);key.position.set(3,7,6);sc.add(key);
  const rim=new THREE.DirectionalLight(0x9fc0d6,1.1);rim.position.set(-6,2,-4);sc.add(rim);
  sc.add(new THREE.AmbientLight(0xffffff,.22));
  const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fit=()=>{const w=cv.clientWidth,h=cv.clientHeight;r.setSize(w,h,false);cam.aspect=w/h;
    const wide=w>760;m.position.set(wide?2.2:0,wide?.9:.2,0);m.scale.setScalar(wide?1:.85);cam.updateProjectionMatrix()};
  const ro=new ResizeObserver(fit);ro.observe(cv);fit();
  m.rotation.set(.5,.3,0);
  const loop=t=>{if(!still){m.rotation.y=.3+t*.00022;m.rotation.x=.5+Math.sin(t*.0003)*.12}r.render(sc,cam);if(!still)requestAnimationFrame(loop)};
  requestAnimationFrame(loop);
}
}

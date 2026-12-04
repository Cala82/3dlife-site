{
/* menu mobile */
const top=document.getElementById('top'),bg=top&&top.querySelector('.burger');
if(bg){bg.addEventListener('click',()=>{const o=top.classList.toggle('open');bg.setAttribute('aria-expanded',o);bg.textContent=o?'✕':'☰';bg.setAttribute('aria-label',o?'Fermer le menu':'Ouvrir le menu')});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&top.classList.contains('open'))bg.click()})}

/* galeries par catégorie — ajouter une photo = ajouter une ligne {t:'Légende', img:'photos/fichier.jpg'} */
const cats=[
 {id:'pochoirs',t:'Pochoirs pour artisans',d:"Pochoirs imprimés en 3D pour les poseurs de moquette de pierre : l'atelier fabrique le pochoir, l'artisan réalise le motif.",items:[
   {t:'Pochoir salamandre imprimé en PLA',img:'photos/gecko-mural.jpg',home:1},
   {t:'Résultat : moquette de pierre posée par un artisan',img:'photos/gecko-pierres-ocre.jpg',home:1},
   {t:'Même pochoir, autres coloris de pierres',img:'photos/gecko-pierres-blanc.jpg'},
   {t:'Pochoir triskèle en cours d\'impression',img:'photos/triskele.jpg'},
   {t:'Pochoir en S modélisé sous Fusion 360',img:'photos/modelisation-panneau.jpg'}]},
 {id:'sur-mesure',t:'Pièces techniques sur mesure',d:"Des pièces dessinées pour un besoin précis, de la modélisation à la pièce posée.",items:[
   {t:'Bague d\'adaptation modélisée sous Fusion 360',img:'photos/modelisation-bague.jpg'},
   {t:'La bague imprimée, posée sur la multiprise encastrée de bureau',img:'photos/support-chargeur.jpg',home:1},
   {t:'Support mural pour tablette',img:'photos/support-mural.jpg'}]},
 {id:'decoration',t:'Décoration',d:"Objets décoratifs imprimés en plusieurs couleurs, comme ce calendrier de l'Avent.",items:[
   {t:'Calendrier de l\'Avent bouledogue, impression multicolore',img:'photos/bouledogue.jpg',home:1}]}];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fig=(i,c,k)=>'<figure><button type="button" class="zoom" data-c="'+c+'" data-k="'+k+'" aria-label="Agrandir : '+esc(i.t)+'"><img class="shot" src="'+esc(i.img)+'" alt="'+esc(i.t)+'" loading="lazy"></button><figcaption>'+esc(i.t)+'</figcaption></figure>';
const g=document.getElementById('galeries');
if(g){
  g.innerHTML='<nav class="chips" aria-label="Catégories">'+cats.map(c=>'<a href="#'+c.id+'">'+esc(c.t)+' <span>'+c.items.length+'</span></a>').join('')+'</nav>'+
    cats.map((c,ci)=>'<section class="cat" id="'+c.id+'"><h2>'+esc(c.t)+'</h2><p class="lead">'+esc(c.d)+'</p><div class="vitrine">'+c.items.map((i,k)=>fig(i,ci,k)).join('')+'</div></section>').join('');
}
document.querySelectorAll('.vitrine[data-home]').forEach(v=>{const out=[];cats.forEach((c,ci)=>c.items.forEach((i,k)=>{if(i.home)out.push(fig(i,ci,k))}));v.innerHTML=out.join('')});

/* agrandissement des photos, navigation dans la catégorie */
const dlg=document.createElement('dialog');dlg.className='lb';
dlg.innerHTML='<button type="button" class="lb-x" aria-label="Fermer">✕</button><img alt=""><p></p><div class="lb-nav"><button type="button" class="lb-p" aria-label="Photo précédente">‹</button><span></span><button type="button" class="lb-n" aria-label="Photo suivante">›</button></div>';
document.body.appendChild(dlg);
let cc=0,ck=0;
const showLb=()=>{const it=cats[cc].items[ck];const im=dlg.querySelector('img');im.src=it.img;im.alt=it.t;dlg.querySelector('p').textContent=it.t;dlg.querySelector('span').textContent=cats[cc].t+' · '+(ck+1)+' / '+cats[cc].items.length};
const go=d=>{const n=cats[cc].items.length;ck=(ck+d+n)%n;showLb()};
document.addEventListener('click',e=>{const z=e.target.closest('.zoom');if(!z)return;cc=+z.dataset.c;ck=+z.dataset.k;showLb();try{dlg.showModal()}catch(_){dlg.setAttribute('open','')}});
dlg.querySelector('.lb-x').onclick=()=>dlg.close();dlg.querySelector('.lb-p').onclick=()=>go(-1);dlg.querySelector('.lb-n').onclick=()=>go(1);
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
dlg.addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)});

/* formulaire de devis */
const form=document.getElementById('form');
if(form){
  const type=document.getElementById('type'),h=location.hash.slice(1);
  if(h&&[...type.options].some(o=>o.value===h))type.value=h;
  const drop=document.getElementById('drop'),fi=document.getElementById('fichier'),fn=document.getElementById('fname');
  const show=()=>{const f=fi.files[0];fn.textContent=f?f.name+' ('+(f.size/1048576).toFixed(1)+' Mo)':'Glissez votre fichier ici ou touchez pour le choisir'};
  drop.onclick=e=>{if(e.target!==fi)fi.click()};fi.onchange=show;
  ['dragenter','dragover'].forEach(ev=>drop.addEventListener(ev,e=>{e.preventDefault();drop.classList.add('over')}));
  ['dragleave','drop'].forEach(ev=>drop.addEventListener(ev,e=>{e.preventDefault();drop.classList.remove('over')}));
  drop.addEventListener('drop',e=>{if(e.dataTransfer.files.length){fi.files=e.dataTransfer.files;show()}});
  const msg=document.getElementById('msg'),send=document.getElementById('send');
  const say=(t,ok)=>{msg.textContent=t;msg.className='msg '+(ok?'ok':'err')};
  form.addEventListener('submit',async e=>{
    e.preventDefault();const f=fi.files[0];
    if(!form.nom.value.trim()||!form.email.value||!form.email.validity.valid||!form.message.value.trim()){say('Renseignez votre nom, un e-mail valide et la description de votre projet.');return}
    if(!form.rgpd.checked){say("Cochez la case d'accord pour envoyer votre demande.");return}
    if(f&&f.size>20*1048576){say('Le fichier dépasse 20 Mo. Envoyez une version plus légère ou écrivez à contact@3dlife.fr.');return}
    send.disabled=true;send.textContent='Envoi en cours…';
    try{const r=await fetch(form.action,{method:'POST',body:new FormData(form)});const j=await r.json();
      if(j.ok){form.reset();show();say('Demande envoyée. Vous recevrez une réponse par e-mail.',true)}else say(j.error||"La demande n'a pas pu être envoyée. Écrivez à contact@3dlife.fr.")}
    catch(err){say("La demande n'a pas pu être envoyée. Écrivez directement à contact@3dlife.fr ou appelez le 06 51 43 73 76.")}
    send.disabled=false;send.textContent='Envoyer ma demande';
  });
}
}

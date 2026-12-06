// selected-zone highlight and tap-to-pick in 3D
var ZHM=new T.MeshBasicMaterial({color:0xf26b1d,transparent:true,opacity:.28,depthWrite:false}),zhl=new T.Group(),zhs=new T.Mesh(new T.BoxGeometry(1,1,1),ZHM);zhl.add(zhs);
var zap=[];(function(){var r=RA-0.35;zap.push(new T.Vector3(r,0.25,0),new T.Vector3(r,LEG,0));for(var a=0;a<=32;a++){var t=a/32*Math.PI;zap.push(new T.Vector3(Math.cos(t)*r,LEG+Math.sin(t)*r,0))}zap.push(new T.Vector3(-r,0.25,0))})();
var zag=new T.BufferGeometry().setFromPoints(zap),zlm=new T.LineBasicMaterial({color:0xff8a3d,transparent:true,opacity:.95,depthTest:false}),zg0=new T.Line(zag,zlm),zg1=new T.Line(zag,zlm);zg0.renderOrder=zg1.renderOrder=9;zhl.add(zg0,zg1);zhl.visible=false;S.add(zhl);
window.vsbZoneHL=function(){var q=st.z[sel];if(!q||(window.vsbEng&&vsbEng.on)||!tabs[1].classList.contains('on')){zhl.visible=false;return}var L=calc().L,len=Math.max(0,Math.min(q.ft,L-q.at));zhl.visible=len>0;zhs.scale.set(2*(RA-0.45),0.05,Math.max(0.1,len-0.1));zhs.position.set(0,0.27,q.at+len/2);zg0.position.z=q.at+0.03;zg1.position.z=q.at+len-0.03};
(function(){var dn=null,rc=new T.Raycaster(),pl=new T.Plane(new T.Vector3(0,1,0),-0.25),hit=new T.Vector3();
 R.domElement.addEventListener('pointerdown',function(e){dn={x:e.clientX,y:e.clientY,t:Date.now()}});
 R.domElement.addEventListener('pointerup',function(e){if(!dn||walk)return;var d=dn;dn=null;if(Math.hypot(e.clientX-d.x,e.clientY-d.y)>7||Date.now()-d.t>600)return;if(!tabs[1].classList.contains('on'))return;
  var b=R.domElement.getBoundingClientRect();rc.setFromCamera(new T.Vector2((e.clientX-b.left)/b.width*2-1,-(e.clientY-b.top)/b.height*2+1),cam);if(!rc.ray.intersectPlane(pl,hit)||Math.abs(hit.x)>RA)return;
  var i=-1;st.z.forEach(function(q,k){if(hit.z>=q.at&&hit.z<q.at+q.ft)i=k});if(i<0)return;window.vsbSelZone(i===sel?-1:i);if(i!==sel)return;toast(Z[st.z[i].type][0]+' picked. Change it in the room card.')})})();

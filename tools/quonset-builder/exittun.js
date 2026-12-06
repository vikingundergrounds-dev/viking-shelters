// EXIT TUNNEL: small emergency exit tunnel off the BACK end wall, through the hill to a vertical hatch shaft. Soil never shows inside (tube + mound fill).
if(st.xt){(function(){var XR=1.6,XG=1.8,B=-1.02,z1=L+0.1,XL=st.xl||10,z2=z1+XL;
 function prof(r){var s=new T.Shape();s.moveTo(r,B);s.lineTo(r,B+XG);s.absarc(0,B+XG,r,0,Math.PI,false);s.lineTo(-r,B);s.lineTo(r,B);return s}
 function path(r){var p=new T.Path();p.moveTo(r,B);p.lineTo(r,B+XG);p.absarc(0,B+XG,r,0,Math.PI,false);p.lineTo(-r,B);p.lineTo(r,B);return p}
 var s1=prof(XR+0.06);s1.holes.push(path(XR));add(new T.ExtrudeGeometry(s1,{depth:XL,bevelEnabled:false,curveSegments:32}),'pipe',8,'ExitTunnel_corrugated',0,0,z1);
 var s2=prof(XR+0.7);s2.holes.push(path(XR+0.07));add(new T.ExtrudeGeometry(s2,{depth:XL,bevelEnabled:false,curveSegments:32}),'crete',8,'ExitTunnel_shotcrete',0,0,z1);
 for(var z=z1+0.3;z<z2;z+=0.55)add(new T.TorusGeometry(XR-0.03,0.04,6,20,Math.PI),'pipe',8,'ExitTunnel_corrugation',0,B+XG,z);
 add(new T.BoxGeometry(2*XR,0.1,XL),'crete',8,'ExitTunnel_floor',0,-0.05,z1+XL/2);
 var ec=prof(XR+0.7);add(new T.ExtrudeGeometry(ec,{depth:0.4,bevelEnabled:false,curveSegments:32}),'crete',8,'ExitTunnel_endcap',0,0,z2);
 var top=tH(0,z2+1.2),sb=B+0.1,sh=Math.max(1,top-sb+0.5);
 var sw=add(new T.CylinderGeometry(1.6,1.6,sh,28,1,true),'crete',8,'ExitShaft',0,sb+sh/2,z2+1.2);sw.material.side=T.DoubleSide;
 add(new T.CylinderGeometry(1.9,1.9,0.35,28),'crete',8,'ExitShaft_collar',0,top+0.3,z2+1.2);
 add(new T.CylinderGeometry(1.5,1.5,0.18,28),'door',8,'Exit_hatch_lid',0,top+0.55,z2+1.2);
 for(var r=0;r<Math.floor(sh/1);r++)add(new T.BoxGeometry(1.1,0.07,0.07),'pipe',8,'Exit_ladder_rung',0,sb+0.6+r,z2+2.5);
 add(new T.BoxGeometry(2.4,4.6,0.15),'door',8,'Exit_door_backwall',0,2.3,L-0.25);
})()}

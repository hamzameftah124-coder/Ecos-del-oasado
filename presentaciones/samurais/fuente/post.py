# Añade transición uniforme (desvanecer) a todas las diapositivas y animación discreta (aparecer con desvanecimiento) a las imágenes.
import sys, zipfile, re, shutil
src, dst = sys.argv[1], sys.argv[2]
TR = '<p:transition spd="med"><p:fade/></p:transition>'
def timing(ids):
    if not ids: return ''
    n=4; inner=[]
    for k,sid in enumerate(ids):
        b,c,d,e=n,n+1,n+2,n+3; n+=4
        inner.append(f'<p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="{600*k}"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{c}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="afterEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="{d}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set><p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{e}" dur="600"/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    outer=('<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>'+''.join(inner)+'</p:childTnLst></p:cTn></p:par>')
    return ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
            '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>' + outer +
            '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
            '</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
zin=zipfile.ZipFile(src); zout=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data=zin.read(it.filename)
    if re.match(r'ppt/slides/slide\d+\.xml$', it.filename):
        x=data.decode('utf8')
        ids=re.findall(r'<p:cNvPr id="(\d+)" name="img_[^"]*"', x)
        x=re.sub(r'<p:transition.*?</p:transition>|<p:timing>.*?</p:timing>','',x,flags=re.S)
        x=x.replace('</p:clrMapOvr>','</p:clrMapOvr>'+TR+timing(ids),1)
        data=x.encode('utf8')
    zout.writestr(it,data)
zout.close(); print("ok")

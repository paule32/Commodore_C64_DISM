"""Qt clipboard actions for structured solver steps; no formula string evaluation."""
import json
import math
import re
import uuid
import xml.etree.ElementTree as ET
from PyQt5.QtCore import QByteArray,QBuffer,QIODevice,QMimeData,QObject,QRectF,QTimer,QUrl
from PyQt5.QtGui import QFont,QImage,QPainter,QTextDocument
from PyQt5.QtWidgets import QApplication
from math_solver_formula_text import step_formula_text

MAX_PIXELS=16000000
MAX_SIDE=8192


def svg_group_image(items):
    from PyQt5.QtSvg import QSvgRenderer
    if not isinstance(items,list) or not 1<=len(items)<=256 or any(not isinstance(item,dict) for item in items):raise ValueError('Keine gerenderten Formeln vorhanden.')
    renderers=[];width=0;height=12
    if sum(len(str(item.get('svg',''))) for item in items)>8000000:raise ValueError('Formelgruppe zu groß.')
    for item in items:
        w=float(item['width']);h=float(item['height']);text=item['svg']
        if not math.isfinite(w+h) or not (0<w<=MAX_SIDE and 0<h<=MAX_SIDE):raise ValueError('Ungültige Bildgröße.')
        if '<!DOCTYPE' in text.upper() or '<!ENTITY' in text.upper():raise ValueError('Ungültiges SVG.')
        root=ET.fromstring(text)
        for node in root.iter():
            if node.tag.rsplit('}',1)[-1] in ('script','image','foreignObject'):raise ValueError('Nicht unterstütztes SVG.')
            for key,value in node.attrib.items():
                if key.rsplit('}',1)[-1] in ('href','src') and not value.startswith('#'):raise ValueError('Externer SVG-Verweis.')
                if any(not ref.strip().strip("\"'").startswith('#') for ref in re.findall(r'url\(([^)]*)\)',value)):raise ValueError('Externer SVG-Stil.')
        renderer=QSvgRenderer(QByteArray(text.encode('utf-8')))
        if not renderer.isValid():raise ValueError('SVG konnte nicht gelesen werden.')
        renderers.append((renderer,w,h));width=max(width,w);height+=h+8
    width=math.ceil(width+24);height=math.ceil(height+4)
    if 2*width>MAX_SIDE or 2*height>MAX_SIDE or 4*width*height>MAX_PIXELS:raise ValueError('Formelgruppe zu groß für die Zwischenablage.')
    image=QImage(2*width,2*height,QImage.Format_ARGB32);image.fill(0xffffffff)
    image.setDotsPerMeterX(7559);image.setDotsPerMeterY(7559)
    painter=QPainter(image);painter.setRenderHint(QPainter.Antialiasing);painter.scale(2,2)
    y=12
    for renderer,w,h in renderers:
        renderer.render(painter,QRectF(12,y,w,h));y+=h+8
    painter.end()
    return image


def unicode_image(text):
    doc=QTextDocument();doc.setDefaultFont(QFont('Segoe UI',11));doc.setPlainText(text)
    doc.setTextWidth(min(1600,max(320,doc.idealWidth()+24)))
    width=math.ceil(doc.size().width()+16);height=math.ceil(doc.size().height()+16)
    if 2*width>MAX_SIDE or 2*height>MAX_SIDE or 4*width*height>MAX_PIXELS:raise ValueError('Formelgruppe zu groß für die Zwischenablage.')
    image=QImage(2*width,2*height,QImage.Format_ARGB32);image.fill(0xffffffff)
    painter=QPainter(image);painter.scale(2,2);painter.translate(8,8);doc.drawContents(painter);painter.end()
    return image


def image_mime(image):
    data=QByteArray();buffer=QBuffer(data);buffer.open(QIODevice.WriteOnly)
    if not image.save(buffer,'PNG'):raise ValueError('PNG konnte nicht erzeugt werden.')
    buffer.close();mime=QMimeData();mime.setData('image/png',data);mime.setImageData(image)
    return mime


def install_copy_page(view,controller):
    from PyQt5.QtWebEngineWidgets import QWebEnginePage,QWebEngineScript
    class CopyPage(QWebEnginePage):
        def javaScriptConsoleMessage(self,level,message,line,source):
            if message.startswith('D64_SOLVER_COPY|'):
                url=QUrl(message[len('D64_SOLVER_COPY|'):])
                QTimer.singleShot(0,lambda u=url:controller.activate_url(u))
                return
            super().javaScriptConsoleMessage(level,message,line,source)
        def acceptNavigationRequest(self,url,kind,is_main):
            if url.scheme()=='solver-copy':
                QTimer.singleShot(0,lambda u=QUrl(url):controller.activate_url(u))
                return False
            return super().acceptNavigationRequest(url,kind,is_main)
    page=CopyPage(view)
    # Chromium may reject an unregistered URL scheme before its navigation
    # callback. An isolated application script handles these local buttons
    # before navigation; it needs neither network access nor clipboard permission.
    script=QWebEngineScript()
    script.setName('d64_solver_copy_buttons')
    script.setInjectionPoint(QWebEngineScript.DocumentReady)
    script.setWorldId(QWebEngineScript.ApplicationWorld)
    script.setRunsOnSubFrames(False)
    script.setSourceCode('''document.addEventListener('click',function(event){
        const a=event.target.closest?event.target.closest('a[data-copy-kind]'):null;
        if(!a)return;const url=a.getAttribute('href')||'';
        if(url.indexOf('solver-copy://copy/')!==0)return;
        event.preventDefault();event.stopPropagation();
        console.info('D64_SOLVER_COPY|'+url);
    },true);''')
    page.scripts().insert(script)
    view.setPage(page)
    return page


class SolverFormulaClipboard(QObject):
    sequence=0
    def __init__(self,panel):
        super().__init__(panel);self.panel=panel;self.token='';self.report={};self.alive=True
        panel.destroyed.connect(self._destroyed)
    def _destroyed(self,*args):self.alive=False;self.token=''
    def invalidate(self):self.token=''
    def set_report(self,report):
        self.token=uuid.uuid4().hex;self.report=report
        return self.token
    def status(self,text):
        label=getattr(self.panel,'copy_status',None)
        if self.alive and label is not None:label.setText(text)
    def activate_url(self,url):
        if not self.alive:return
        if not isinstance(url,QUrl):url=QUrl(str(url))
        parts=url.path().strip('/').split('/')
        if url.scheme()!='solver-copy' or url.host()!='copy' or len(parts)!=3:return
        token,number,kind=parts
        if token!=self.token or not re.fullmatch(r'\d{1,5}',number) or kind not in ('png','unicode','mathjax'):return
        index=int(number);steps=self.report.get('steps',[])
        if not 0<=index<len(steps):return
        step=steps[index]
        if not step.get('tex'):self.status('Dieser Schritt enthält keine Formel.');return
        SolverFormulaClipboard.sequence+=1;sequence=SolverFormulaClipboard.sequence
        try:
            if kind in ('unicode','mathjax'):
                text=step_formula_text(step,kind)
                if not text:raise ValueError('Dieser Schritt enthält keine Formel.')
                QApplication.clipboard().setText(text)
                self.status(('Unicode' if kind=='unicode' else 'MathJAX')+'-Text kopiert.')
                return
            if not self.panel.web:
                QApplication.clipboard().setMimeData(image_mime(unicode_image(step_formula_text(step,'unicode'))))
                self.status('PNG der Unicode-Textansicht kopiert.');return
            step_id='solver-formulas-'+str(index)
            script='''(()=>{const box=document.getElementById(ID);
                if(!box||!document.documentElement||document.documentElement.classList.contains('mathjax-loading'))return {error:'Die Formeln werden noch gerendert.'};
                const items=[];
                for(const svg of box.querySelectorAll('mjx-container > svg')){
                    const r=svg.getBoundingClientRect(),c=svg.cloneNode(true);
                    c.setAttribute('xmlns','http://www.w3.org/2000/svg');
                    c.setAttribute('width',r.width+'px');c.setAttribute('height',r.height+'px');
                    c.setAttribute('color','#000000');c.style.color='#000000';
                    for(const n of [c,...c.querySelectorAll('*')]){
                        if(n.getAttribute('fill')==='currentColor')n.setAttribute('fill','#000000');
                        if(n.getAttribute('stroke')==='currentColor')n.setAttribute('stroke','#000000');
                    }
                    items.push({svg:new XMLSerializer().serializeToString(c),width:r.width,height:r.height});
                }
                return {items:items};})()'''.replace('ID',json.dumps(step_id))
            def copied(result):
                if not self.alive or token!=self.token or sequence!=SolverFormulaClipboard.sequence:return
                try:
                    if not isinstance(result,dict):raise ValueError('Die Seite ist noch nicht bereit.')
                    if result.get('error'):raise ValueError(result['error'])
                    image=svg_group_image(result.get('items'))
                    QApplication.clipboard().setMimeData(image_mime(image));self.status('PNG kopiert.')
                except (ValueError,TypeError,KeyError,ET.ParseError,OverflowError) as exc:self.status('Kopieren nicht möglich: '+str(exc))
            self.panel.page.runJavaScript(script,copied)
        except (ValueError,TypeError,OverflowError) as exc:self.status('Kopieren nicht möglich: '+str(exc))

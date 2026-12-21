"""Qt5 view of measured geometry. Use one scale for both screen axes."""
from math import hypot, log10, floor
from PyQt5.QtCore import QPointF, QRectF, Qt
from PyQt5.QtGui import (QColor, QFont, QPen, QPolygonF, QBrush,
                         QLinearGradient, QRadialGradient)
from agent_0002_logic import SOLID_SHAPES


def paint_drawing(p, rect, drawing, measures, dark):
    p.save()
    try:
        _paint(p, rect, drawing, measures, dark)
    finally:
        p.restore()


def _paint(p, rect, drawing, measures, dark):
    width,height=rect.width(),rect.height()
    bg=QColor("#1b1f26" if dark else "#ffffff")
    ink=QColor("#eef5ff" if dark else "#152943")
    edge=QColor("#86c5ff" if dark else "#1764ad")
    guide=QColor("#ffd582" if dark else "#8c4600")
    fills=[QColor(c) for c in (("#315678","#517ea6","#203e59") if dark else
                               ("#d5eafe","#eaf5ff","#aacfee"))]
    labels=measures.labels()
    p.setFont(QFont("Arial",10))
    metrics=p.fontMetrics()
    row=metrics.height()+4
    title=drawing.shape.capitalize()
    text_rows=[f"{k} = {v}" for k,v in labels]
    legend=max([metrics.horizontalAdvance(t) for t in text_rows+[title]]+[112])+22
    # Narrow views place a compact legend under the figure.
    compact=width<legend+160
    if compact:
        msg="    ".join(text_rows)
        if drawing.note:msg+="\n"+drawing.note
        flags=Qt.AlignHCenter|Qt.AlignVCenter|Qt.TextWordWrap
        box=metrics.boundingRect(0,0,max(1,width-8),1000,flags,msg)
        h=min(height-15,box.height()+6)
        p.setPen(ink)
        p.drawText(QRectF(4,height-h,width-8,h),flags,msg)
        area=QRectF(0,0,width,height-h)
    else:
        legend=max(legend,min(205,width*.34))
        area=QRectF(0,0,width-legend,height)
        x=area.right()+4
        note=drawing.note
        if note:
            nh=metrics.boundingRect(0,0,int(legend)-10,1000,Qt.TextWordWrap,note).height()+5
        else:nh=0
        y=max(2,(height-row*(len(labels)+1)-nh)/2)
        font=QFont(p.font())
        font.setBold(True)
        p.setFont(font)
        p.setPen(ink)
        p.drawText(QRectF(x,y,legend-5,row),Qt.AlignVCenter|Qt.AlignLeft,title)
        font.setBold(False)
        p.setFont(font)
        for k,value in labels:
            y+=row
            p.setPen(guide)
            p.drawText(QRectF(x,y,20,row),Qt.AlignLeft|Qt.AlignVCenter,k)
            p.setPen(ink)
            p.drawText(QRectF(x+18,y,legend-23,row),Qt.AlignLeft|Qt.AlignVCenter,"= "+value)
        if note:
            p.setPen(edge)
            p.drawText(QRectF(x,y+row+2,legend-10,nh),Qt.AlignLeft|Qt.TextWordWrap,note)
    x0,y0,x1,y1=drawing.bounds()
    pad=min(24,area.height()*.18,area.width()*.16)
    scale=min((area.width()-2*pad)/(x1-x0),(area.height()-2*pad)/(y1-y0))
    if scale<=0:return
    center=area.center()
    def screen(pt):
        return QPointF(center.x()+(pt[0]-(x0+x1)/2)*scale,
                       center.y()+(pt[1]-(y0+y1)/2)*scale)
    if min((x1-x0)*scale,(y1-y0)*scale)<1:
        p.setPen(ink)
        p.drawText(area,Qt.AlignCenter|Qt.TextWordWrap,
                   "Zu schmal für die verfügbare Pixelauflösung.")
        return
    p.setPen(QPen(edge,1.8,Qt.SolidLine,Qt.RoundCap,Qt.RoundJoin))
    for points,shade in drawing.faces:
        polygon=QPolygonF([screen(pt) for pt in points])
        bounds=polygon.boundingRect()
        if shade in (3,4):
            if shade==3:
                grad=QRadialGradient(bounds.topLeft()+QPointF(.33*bounds.width(),.28*bounds.height()),.8*bounds.width())
            else:
                grad=QLinearGradient(bounds.topLeft(),bounds.topRight())
            grad.setColorAt(0,fills[1] if shade==3 else fills[2])
            grad.setColorAt(.4,fills[0] if shade==3 else fills[1])
            grad.setColorAt(1,fills[2])
            p.setBrush(QBrush(grad))
        else:
            p.setBrush(fills[shade])
        p.drawPolygon(polygon)
    p.setPen(QPen(edge,1.1,Qt.DashLine))
    p.setBrush(Qt.NoBrush)
    for points in drawing.lines:
        p.drawPolyline(QPolygonF([screen(pt) for pt in points]))
    marks=[]
    for key,start,end in drawing.dimensions:
        a,b=screen(start),screen(end)
        delta=b-a
        length=hypot(delta.x(),delta.y())
        if not length:continue
        axis=delta/length
        normal=QPointF(-axis.y(),axis.x())
        mid=(a+b)/2
        if QPointF.dotProduct(normal,mid-center)<0:normal=-normal
        # Area quantities use a marker on the face, never a dimension line.
        if key not in ("G","M"):
            offset=0
            if (key in ("a","b","c","d") and drawing.shape not in
                    ("ellipse","kreis","kugel","kegel","zylinder")):
                offset=min(10,pad*.47)
            p.setPen(QPen(guide,1.25))
            for pt in a,b:
                p.drawLine(pt+normal*(offset-3),pt+normal*(offset+3))
            a+=normal*offset
            b+=normal*offset
            p.drawLine(a,b)
            mid=(a+b)/2
        elif key=="M":
            mid=mid+(screen(drawing.faces[0][0][0])-mid)*.18
        marks.append((key,mid,normal,axis,length))
    occupied=[]
    font=QFont("Arial",9)
    font.setBold(True)
    p.setFont(font)
    size=max(16,p.fontMetrics().height()+1)
    for key,mid,normal,axis,length in marks:
        if key in ("e","f","d") and drawing.shape in ("raute","kugel","kreis","zylinder","kegel"):
            mid+=axis*(.24*length)
        candidates=[]
        for shift in (0,-.22,.22,-.37,.37):
            for distance in (0,12,-12,21,-21):
                c=mid+axis*(shift*length)+normal*distance
                box=QRectF(c.x()-size/2,c.y()-size/2,size,size)
                if area.contains(box) and not any(box.intersects(old) for old in occupied):
                    candidates.append(box)
        if not candidates:continue
        box=candidates[0]
        occupied.append(box)
        p.setPen(Qt.NoPen)
        p.setBrush(bg)
        p.drawRoundedRect(box,3,3)
        p.setPen(guide)
        p.drawText(box,Qt.AlignCenter,key)
    # A variable fit-to-view scale with a reference length in model units.
    if not compact and height>=135 and area.width()>=330:
        target=63/scale
        step=10**floor(log10(target))
        n=max(t*step for t in (1,2,5) if t*step<=target)
        label=format(n,'.5g').replace('.',',')+" "+measures.base
        x,y=9,height-10
        if screen((x0,0)).x()>max(90,p.fontMetrics().horizontalAdvance(label)+20):
            p.setPen(QPen(ink,1))
            p.drawLine(QPointF(x,y),QPointF(x+n*scale,y))
            for xx in (x,x+n*scale):p.drawLine(QPointF(xx,y-3),QPointF(xx,y+3))
            p.drawText(QPointF(x,y-6),label)

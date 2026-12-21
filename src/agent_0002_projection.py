"""Stage 770. Metric geometry in a single length unit, independent of Qt."""
from dataclasses import dataclass, field
from math import cos, sin, sqrt, pi, atan2, acos, isfinite, radians


class GeometryError(ValueError):
    pass


@dataclass
class Drawing:
    shape: str
    faces: list = field(default_factory=list)
    lines: list = field(default_factory=list)
    dimensions: list = field(default_factory=list)
    note: str = ""

    def face(self, *points, shade=0):
        self.faces.append((points,shade))

    def dimension(self,key,start,end):
        self.dimensions.append((key,start,end))

    def bounds(self):
        points=[p for face,_ in self.faces for p in face]
        xs,ys=zip(*points)
        return min(xs),min(ys),max(xs),max(ys)


def _require(ok):
    if not ok:
        raise GeometryError("Diese Maße ergeben keine gültige Figur.")


def _arc(r,ry,y,start=0,end=2*pi):
    return [(r*cos(t),y+ry*sin(t)) for t in
            (start+(end-start)*i/160 for i in range(161))]


def project(measures):
    """Build the geometry before fitting it uniformly into the viewport."""
    form=measures.form
    v={k:float(value) for k,value in measures.converted.items()}
    keys=set(v)
    _require(all(isfinite(x) and x>0 for x in v.values()))
    drawing=Drawing(form)
    face,dim=drawing.face,drawing.dimension
    a,b,c,d,h,r=(v.get(k) for k in "abcdhr")
    diameter="d_radius" in measures.original

    def radial(y):
        dim("d" if diameter else "r",(-r if diameter else 0,y),(r,y))

    if form in ("kreis","kugel") and keys=={"r"}:
        face(*_arc(r,r,0),shade=3 if form=="kugel" else 0)
        radial(0)
    elif form=="ellipse" and keys=={"a","b"}:
        face(*_arc(a,b,0))
        dim("a",(0,0),(a,0))
        dim("b",(0,0),(0,-b))
    elif (form=="quadrat" and keys=={"a"}) or (form=="rechteck" and keys=={"a","b"}):
        b=a if form=="quadrat" else b
        face((0,0),(a,0),(a,b),(0,b))
        dim("a",(0,b),(a,b))
        if form=="rechteck":dim("b",(a,0),(a,b))
    elif form=="dreieck" and keys in ({"a","h"},{"a","b","c"}):
        if h is None:
            _require(abs(b-c)<a<b+c)
            x=(a*a+c*c-b*b)/(2*a)
            h=sqrt(max(0,(c-x)*(c+x)))
            _require(h>0)
            dim("b",(a,0),(x,-h))
            dim("c",(x,-h),(0,0))
        else:
            x=a/2
            drawing.note="Spitze mittig gewählt"
            dim("h",(x,-h),(x,0))
        face((0,0),(a,0),(x,-h))
        dim("a",(0,0),(a,0))
    elif form=="trapez" and keys in ({"a","c","h"},{"a","b","c","d"}):
        delta=a-c
        if h is not None:
            x=delta/2
            drawing.note="Obere Seite zentriert"
            dim("h",(a/2,0),(a/2,-h))
        else:
            if delta==0:
                _require(b==d)
                x=d/2
                drawing.note="Grundwinkel 60° gewählt"
            else:
                _require(abs(b-d)<abs(delta)<b+d)
                x=(delta*delta+(d-b)*(d+b))/(2*delta)
            h=sqrt(max(0,(d-x)*(d+x)))
            _require(h>0)
            dim("b",(a,0),(x+c,-h))
            dim("d",(x,-h),(0,0))
        face((0,0),(a,0),(x+c,-h),(x,-h))
        dim("a",(0,0),(a,0))
        dim("c",(x+c,-h),(x,-h))
    elif form=="raute" and keys=={"e","f"}:
        x,y=v["e"]/2,v["f"]/2
        face((-x,0),(0,-y),(x,0),(0,y))
        dim("e",(-x,0),(x,0))
        dim("f",(0,-y),(0,y))
    elif (form=="raute" and keys in ({"a","h"},{"a"})) or (
            form=="parallelogramm" and keys in ({"a","b"},{"a","h"},{"a","b","h"})):
        if form=="raute":b=a
        if h is None:
            h=b*sqrt(3)/2
            drawing.note="Grundwinkel 60° gewählt"
        if b is not None:
            _require(h<=b)
            x=sqrt((b-h)*(b+h))
        else:
            x=min(a*.25,h*.4)
            drawing.note="Neigung beispielhaft"
        face((0,0),(a,0),(a+x,-h),(x,-h))
        dim("a",(0,0),(a,0))
        if "b" in keys:dim("b",(a,0),(a+x,-h))
        if "h" in keys:
            dim("h",(x,-h),(x,0))
            if x>a:drawing.lines.append(((a,0),(x,0)))
    elif (form=="würfel" and keys=={"a"}) or (form=="quader" and keys=={"a","b","h"}):
        if form=="würfel":b=h=a
        # Parallel projection from the front right, elevation 20 degrees.
        yaw,el=radians(30),radians(20)
        def point(x,y,z):
            return (x*cos(yaw)+y*sin(yaw), (x*sin(yaw)-y*cos(yaw))*sin(el)-z*cos(el))
        A,B,C,D=[point(x,y,0) for x,y in ((0,0),(a,0),(a,b),(0,b))]
        E,F,G,H=[point(x,y,h) for x,y in ((0,0),(a,0),(a,b),(0,b))]
        face(A,B,F,E)
        face(B,C,G,F,shade=2)
        face(E,F,G,H,shade=1)
        dim("a",A,B)
        if form=="quader":
            dim("b",B,C)
            dim("h",C,G)
    elif form in ("zylinder","kegel") and (keys=={"r","h"} or (form=="kegel" and keys=={"r","s"})):
        if "s" in keys:
            _require(v["s"]>r)
            h=sqrt((v["s"]-r)*(v["s"]+r))
        # Orthographic projection. Tangency bounds the visible base arc.
        el=min(radians(17),atan2(h,r)*.45)
        ry=r*sin(el)
        y=-h*cos(el)
        if form=="zylinder":
            face((-r,y),*_arc(r,ry,0,pi,0),(r,y),shade=4)
            face(*_arc(r,ry,y),shade=1)
            radial(y)
            dim("h",(-r,0),(-r,y))
        else:
            angle=acos(-ry/(-y))-pi/2
            face((0,y),*_arc(r,ry,0,pi+angle,-angle),shade=4)
            drawing.lines.append(_arc(r,ry,0,pi+angle,2*pi-angle))
            radial(0)
            if "s" in keys:dim("s",(0,y),(-r,0))
            else:dim("h",(0,0),(0,y))
    elif form=="pyramide" and keys in ({"a","h"},{"a","s"},{"G","h"},{"G","M"}):
        if "G" in v:
            a=sqrt(v["G"])
        if h is None:
            s=v["s"] if "s" in v else v["M"]/(2*a)
            _require(s>a/2)
            h=sqrt((s-a/2)*(s+a/2))
        drawing.note="Gerade quadratische Pyramide"
        yaw=radians(28)
        el=min(radians(19),atan2(h,a)*.7)
        def point(x,y):
            return ((x*cos(yaw)+y*sin(yaw))*a, (x*sin(yaw)-y*cos(yaw))*sin(el)*a)
        A,B,C,D=[point(x,y) for x,y in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
        apex=(0,-h*cos(el))
        face(A,B,apex)
        face(B,C,apex,shade=2)
        drawing.lines.extend([(A,D,C),(D,apex)])
        if "a" in keys:dim("a",A,B)
        else:dim("G",A,C)
        if "h" in keys:dim("h",(0,0),apex)
        elif "s" in keys:dim("s",point(0,-.5),apex)
        else:dim("M",point(0,-.5),apex)
    else:
        raise GeometryError("Für diese Maßkombination ist keine eindeutige Zeichnung verfügbar.")
    x0,y0,x1,y1=drawing.bounds()
    _require(x1>x0 and y1>y0)
    return drawing

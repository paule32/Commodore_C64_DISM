"""Offline unit dictionary; exact rational conversion via SI reference units."""
from fractions import Fraction
from decimal import Decimal, localcontext
import re
from agent_0002_response import Decision

# symbol, German name, factor, optional offset (reference = value * factor + offset)
GROUPS = {
'length': '''pm Pikometer 1e-12
nm Nanometer 1e-9
µm Mikrometer 1e-6
mm Millimeter 1e-3
cm Zentimeter 1e-2
dm Dezimeter 1e-1
m Meter 1
km Kilometer 1000
in Zoll 0.0254
ft Fuß 0.3048
yd Yard 0.9144
mi Meile 1609.344
nmi Seemeile 1852
Å Ångström 1e-10''',
'area': '''mm² Quadratmillimeter 1e-6
cm² Quadratzentimeter 1e-4
dm² Quadratdezimeter 1e-2
m² Quadratmeter 1
km² Quadratkilometer 1e6
a Ar 100
ha Hektar 10000
ft² Quadratfuß 0.09290304
in² Quadratzoll 0.00064516''',
'volume': '''mm³ Kubikmillimeter 1e-9
cm³ Kubikzentimeter 1e-6
dm³ Kubikdezimeter 1e-3
m³ Kubikmeter 1
km³ Kubikkilometer 1e9
µL Mikroliter 1e-9
mL Milliliter 1e-6
cL Zentiliter 1e-5
dL Deziliter 1e-4
L Liter 1e-3
hL Hektoliter 0.1
gal US-Gallone 0.003785411784''',
'mass': '''µg Mikrogramm 1e-9
mg Milligramm 1e-6
g Gramm 1e-3
kg Kilogramm 1
t Tonne 1000
lb Pfund-US 0.45359237
oz Unze 0.028349523125
ct Karat 0.0002''',
 'time': '''ns Nanosekunde 1e-9
µs Mikrosekunde 1e-6
ms Millisekunde 1e-3
s Sekunde 1
min Minute 60
h Stunde 3600
d Tag 86400
wk Woche 604800''',
'speed': '''m/s Meter-pro-Sekunde 1
km/h Kilometer-pro-Stunde 5/18
mph Meilen-pro-Stunde 0.44704
kn Knoten 463/900
cm/s Zentimeter-pro-Sekunde 0.01''',
 'temperature': '''K Kelvin 1
°C Celsius 1 273.15
°F Fahrenheit 5/9 45967/180''',
'pressure': '''Pa Pascal 1
hPa Hektopascal 100
kPa Kilopascal 1000
MPa Megapascal 1e6
bar Bar 100000
mbar Millibar 100
atm Atmosphäre 101325
psi PSI 6894.757293168''',
'energy': '''J Joule 1
kJ Kilojoule 1000
MJ Megajoule 1e6
Wh Wattstunde 3600
kWh Kilowattstunde 3600000
cal Kalorie 4.184
kcal Kilokalorie 4184''',
'power': '''W Watt 1
kW Kilowatt 1000
MW Megawatt 1e6
PS Pferdestärke 735.49875''',
'frequency': '''Hz Hertz 1
kHz Kilohertz 1000
MHz Megahertz 1e6
GHz Gigahertz 1e9''',
'data': '''bit Bit 1
B Byte 8
kB Kilobyte 8000
MB Megabyte 8000000
GB Gigabyte 8000000000
TB Terabyte 8000000000000
KiB Kibibyte 8192
MiB Mebibyte 8388608
GiB Gibibyte 8589934592
TiB Tebibyte 8796093022208''',
'force': '''N Newton 1
kN Kilonewton 1000
mN Millinewton 0.001''',
'current': '''A Ampere 1
mA Milliampere 0.001
µA Mikroampere 1e-6''',
'voltage': '''V Volt 1
mV Millivolt 0.001''',
}
UNITS = {}
ALIASES = {}
for group, rows in GROUPS.items():
    for row in rows.splitlines():
        symbol, name, factor, *offset = row.split()
        UNITS[symbol] = (group, Fraction(factor), Fraction(offset[0]) if offset else Fraction(0))
        for alias in (name, name+'n', name+'e', name+'en', name.replace('-', ' ')):
            ALIASES[alias.casefold()] = symbol
        ALIASES[symbol.replace('µ','u').replace('²','2').replace('³','3')] = symbol
        ALIASES[symbol.replace('²','^2').replace('³','^3')] = symbol
ALIASES.update({'l':'L','ml':'mL','cl':'cL','dl':'dL','hl':'hL','ul':'µL','µl':'µL','grad celsius':'°C','grad fahrenheit':'°F','celsius':'°C','fahrenheit':'°F'})

def resolve(unit):
    unit=unit.strip().replace('μ','µ')
    if unit in UNITS:return unit
    if unit in ALIASES:return ALIASES[unit]
    if len(unit)>2 and unit.casefold() in ALIASES:return ALIASES[unit.casefold()]
    raise ValueError('Unbekannte Maßeinheit: '+unit)

def convert(value, source, target):
    a,b=resolve(source),resolve(target)
    ga,fa,oa=UNITS[a];gb,fb,ob=UNITS[b]
    if ga!=gb:raise ValueError('Die Maßeinheiten gehören zu unterschiedlichen Größen.')
    return (Fraction(value)*fa+oa-ob)/fb

def display(value):
    with localcontext() as ctx:
        ctx.prec=24
        n=Decimal(value.numerator)/Decimal(value.denominator)
        return format(n.normalize(),'f').replace('.',',')

_QUERY=re.compile(r'(?:(?:rechne|wandle|konvertiere|berechne)\s+|wie\s+(?:viel|viele)\s+(?:sind|ist)\s+|was\s+sind\s+)?(?P<n>[+-]?\d{1,30}(?:[.,]\d{1,30})?)\s*(?P<a>.+?)\s*(?:\s+(?:in|nach|zu|entsprechen)\s+|\s*->\s*|\s*=\s*)(?P<b>.+?)(?:\s+um)?[?.!]*$',re.I)
_ALT=re.compile(r'wie\s+(?:viel|viele)\s+(.+?)\s+sind\s+([+-]?\d{1,30}(?:[.,]\d{1,30})?)\s*(.+?)[?.!]*$',re.I)

def answer_conversion(text):
    text=' '.join(text.split())
    m=_ALT.fullmatch(text)
    if m:b,n,a=m.groups()
    else:
        m=_QUERY.fullmatch(text)
        if not m:return None
        n,a,b=m.group('n','a','b')
    try:
        a,b=resolve(a),resolve(b)
        result=convert(n.replace(',','.'),a,b)
        return Decision((f'{n} {a} = {display(result)} {b}',),'',1.,'umrechnung','Offline-Maßeinheitenwörterbuch; Umrechnung über Referenzeinheit.')
    except ValueError as exc:
        return Decision((str(exc),),'',0.,'berechnungsfehler','Maßeinheiten prüfen.')

"""Einheiten, Umrechnungen und Beispiele im Mathematik-Dock."""
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import NamedTuple

from agent_0002_units import GROUPS, convert
from math_constants_fact import reference_table_html
from physical_quantities_fact import UNITS as QUANTITY_UNITS


# Die Schreibweise der Einheitenzeichen bleibt einschließlich Groß-/Kleinschreibung erhalten.
_NAMES = {row.split()[0]: row.split()[1].replace('-pro-', ' pro ')
          for group, rows in GROUPS.items() if group != 'data' for row in rows.splitlines()}
_NAMES.update({key: value[0] for key, value in QUANTITY_UNITS.items()})
_NAMES.update({
    'lb': 'Englisches Pfund', 'oz': 'Unze', 'gal': 'US-Flüssiggallone',
    '°C': 'Grad Celsius', '°F': 'Grad Fahrenheit', 'atm': 'Normatmosphäre',
    'psi': 'Pfundkraft pro Quadratzoll', 'PS': 'Pferdestärke',
    'cal': 'Thermochemische Kalorie', 'kcal': 'Thermochemische Kilokalorie',
    'rad': 'Radiant', 'sr': 'Steradiant', 'Bq': 'Becquerel',
    'Gy': 'Gray', 'Sv': 'Sievert', 'kat': 'Katal',
})

# Ergänzungen zur bestehenden Umrechnung. Jede Zeile legt die Zieleinheit
# und ihren exakten Faktor fest. Die Agenten-Datenbank bleibt unverändert.
_EXTRA = {
    'mol': ('mmol', 1000), 'cd': ('mcd', 1000),
    'kg/m³': ('g/L', 1), 'm/s²': ('cm/s²', 100), 'kg·m/s': ('N·s', 1),
    'N·m': ('N·cm', 100), 'J/K': ('mJ/K', 1000), 'J/(kg·K)': ('J/(g·K)', '0.001'),
    'C': ('A·s', 1), 'Ω': ('mΩ', 1000), 'S': ('mS', 1000), 'F': ('µF', 1000000),
    'V/m': ('mV/m', 1000), 'Ω·m': ('Ω·cm', 100), 'T': ('mT', 1000),
    'Wb': ('V·s', 1), 'A/m': ('mA/m', 1000), 'H': ('mH', 1000),
    'rad/s': ('mrad/s', 1000), 'lm': ('cd·sr', 1), 'lx': ('lm/m²', 1),
    'rad': ('mrad', 1000), 'sr': ('msr', 1000), 'Bq': ('kBq', '0.001'),
    'Gy': ('J/kg', 1), 'Sv': ('mSv', 1000), 'kat': ('mol/s', 1),
}

# Zahlenwerte der Temperaturskalen, keine Temperaturdifferenzen.
_TEMPERATURE = {
    'K': ('t_C = T_K − 273,15', r't_{\mathrm C}=T_{\mathrm K}-273{,}15'),
    '°C': ('T_K = t_C + 273,15', r'T_{\mathrm K}=t_{\mathrm C}+273{,}15'),
    '°F': ('t_C = (t_F − 32) · 5/9', r't_{\mathrm C}=(t_{\mathrm F}-32)\cdot\frac59'),
}


def _unit_tex(symbol):
    if symbol in QUANTITY_UNITS:
        return QUANTITY_UNITS[symbol][1]
    if symbol in ('°C', '°F'):
        return r'{}^\circ\mathrm{' + symbol[1] + '}'
    if symbol == 'Å':
        return r'\mathring{\mathrm{A}}'
    text = symbol.replace('²', '^2').replace('³', '^3').replace('·', r'\cdot ')
    text = text.replace('µ', r'\mu ').replace('Ω', r'\Omega ')
    return r'\mathrm{' + text + '}'


def _number(value):
    """Dezimalkomma und maximal sieben signifikante Stellen für Näherungen."""
    with localcontext() as ctx:
        ctx.prec = 7
        result = Decimal(value.numerator) / Decimal(value.denominator)
        return format(result.normalize(), 'f').replace('.', ','), Fraction(result) == value


def _equation(amount, source, target):
    if source in _EXTRA:
        destination, factor = _EXTRA[source]
        if target != destination:
            raise ValueError(f'Unbekannte Umrechnung von {source} nach {target}')
        result = amount * Fraction(factor)
    else:
        result = convert(amount, source, target)
    a, exact_a = _number(amount)
    b, exact_b = _number(result)
    exact = exact_a and exact_b and source != 'psi'
    plain = f'{a} {source} {"=" if exact else "≈"} {b} {target}'
    relation = '=' if exact else r'\approx '
    tex = (a.replace(',', '{,}') + r'\,' + _unit_tex(source) + relation
           + b.replace(',', '{,}') + r'\,' + _unit_tex(target))
    return plain, tex


class UnitRow(NamedTuple):
    symbol: str
    target: str
    amount: str
    meaning: str
    context: str

    @property
    def name(self):
        return _NAMES[self.symbol]

    @property
    def conversion(self):
        if self.symbol in _TEMPERATURE:
            return _TEMPERATURE[self.symbol]
        return _equation(Fraction(1), self.symbol, self.target)

    @property
    def example(self):
        return _equation(Fraction(self.amount), self.symbol, self.target)[0]

    @property
    def example_tex(self):
        return _equation(Fraction(self.amount), self.symbol, self.target)[1]


def _extra(symbol, amount, meaning, context):
    return UnitRow(symbol, _EXTRA[symbol][0], amount, meaning, context)


UNIT_GROUPS = (
    ('SI-Basiseinheiten', (
        UnitRow('s', 'ms', '2.5', 'Basiseinheit der Zeit.', 'Dauer eines Tons'),
        UnitRow('m', 'cm', '1.8', 'Basiseinheit der Länge.', 'Höhe einer Türöffnung'),
        UnitRow('kg', 'g', '2.5', 'Basiseinheit der Masse.', 'Masse eines Pakets'),
        UnitRow('A', 'mA', '0.35', 'Basiseinheit der elektrischen Stromstärke.', 'Strom durch eine Lampe'),
        UnitRow('K', '°C', '293.15', 'Basiseinheit der thermodynamischen Temperatur. Die Skala beginnt am absoluten Nullpunkt.', 'Raumtemperatur in Grad Celsius'),
        _extra('mol', '0.25', 'Basiseinheit der Stoffmenge. Sie bezieht sich auf festgelegte Teilchen wie Atome oder Moleküle.', 'Stoffmenge von Wassermolekülen'),
        _extra('cd', '0.4', 'Basiseinheit der Lichtstärke in einer bestimmten Richtung.', 'Lichtstärke einer Leuchtdiode'),
    )),
    ('Länge', (
        UnitRow('pm', 'nm', '150', 'Längeneinheit für Abstände zwischen Atomen.', 'Abstand zweier Atomkerne'),
        UnitRow('Å', 'nm', '5', 'Längeneinheit für atomare Strukturen.', 'Gitterabstand im Kristall'),
        UnitRow('nm', 'µm', '550', 'Längeneinheit für Lichtwellen und sehr dünne Schichten.', 'Wellenlänge von grünem Licht'),
        UnitRow('µm', 'mm', '80', 'Längeneinheit für mikroskopisch kleine Strukturen.', 'Durchmesser eines Haars'),
        UnitRow('mm', 'cm', '35', 'Längeneinheit für kleine Abmessungen.', 'Breite eines Filmstreifens'),
        UnitRow('cm', 'm', '175', 'Längeneinheit für Alltagsmaße.', 'Körpergröße'),
        UnitRow('dm', 'cm', '4', 'Ein Zehntel eines Meters.', 'Breite einer Kiste'),
        UnitRow('km', 'm', '3.5', 'Längeneinheit für größere Entfernungen.', 'Länge eines Wanderwegs'),
        UnitRow('in', 'cm', '24', 'Internationaler Zoll, gebräuchlich bei Bildschirmdiagonalen.', 'Diagonale eines Monitors'),
        UnitRow('ft', 'm', '10', 'Internationaler Fuß mit zwölf Zoll.', 'Höhe einer Leiter'),
        UnitRow('yd', 'm', '100', 'Längeneinheit aus drei internationalen Fuß.', 'Abstand auf einem Sportplatz'),
        UnitRow('mi', 'km', '5', 'Internationale Landmeile für Streckenangaben.', 'Straßenentfernung'),
        UnitRow('nmi', 'km', '12', 'Streckenmaß in der See- und Luftfahrt.', 'Länge einer Schiffsroute'),
    )),
    ('Fläche', (
        UnitRow('mm²', 'cm²', '250', 'Fläche eines Quadrats mit 1 mm Seitenlänge.', 'Kontaktfläche eines Bauteils'),
        UnitRow('cm²', 'mm²', '12', 'Fläche eines Quadrats mit 1 cm Seitenlänge.', 'Fläche einer Briefmarke'),
        UnitRow('dm²', 'cm²', '6', 'Fläche eines Quadrats mit 1 dm Seitenlänge.', 'Fläche einer Platte'),
        UnitRow('m²', 'cm²', '2.5', 'SI-Einheit des Flächeninhalts.', 'Fläche einer Tischplatte'),
        UnitRow('km²', 'ha', '3.2', 'Flächeneinheit für Landschaften und Städte.', 'Fläche eines Sees'),
        UnitRow('a', 'm²', '7', 'Fläche eines Quadrats mit 10 m Seitenlänge.', 'Größe eines Gartens'),
        UnitRow('ha', 'm²', '2.4', 'Flächeneinheit für Grundstücke und Felder.', 'Fläche einer Wiese'),
        UnitRow('ft²', 'm²', '100', 'Fläche eines Quadrats mit einem Fuß Seitenlänge.', 'Grundfläche eines Zimmers'),
        UnitRow('in²', 'cm²', '4', 'Fläche eines Quadrats mit einem Zoll Seitenlänge.', 'Fläche eines quadratischen Aufklebers'),
    )),
    ('Volumen', (
        UnitRow('mm³', 'µL', '25', 'Rauminhalt eines Würfels mit 1 mm Kantenlänge.', 'Volumen eines Tropfens'),
        UnitRow('cm³', 'mL', '125', 'Rauminhalt eines Würfels mit 1 cm Kantenlänge.', 'Volumen eines Messbechers'),
        UnitRow('dm³', 'L', '18', 'Rauminhalt eines Würfels mit 1 dm Kantenlänge.', 'Inhalt einer Kühlbox'),
        UnitRow('m³', 'L', '0.75', 'SI-Einheit des Volumens.', 'Fassungsvermögen eines Tanks'),
        UnitRow('km³', 'm³', '0.002', 'Volumeneinheit für große Wassermengen.', 'Wasservolumen eines Stausees'),
        UnitRow('µL', 'mL', '250', 'Ein Millionstel eines Liters.', 'Volumen einer kleinen Probe'),
        UnitRow('mL', 'L', '330', 'Ein Tausendstel eines Liters.', 'Inhalt einer Getränkedose'),
        UnitRow('cL', 'mL', '25', 'Ein Hundertstel eines Liters.', 'Inhalt eines Glases'),
        UnitRow('dL', 'mL', '3', 'Ein Zehntel eines Liters.', 'Wassermenge in einem Rezept'),
        UnitRow('L', 'mL', '1.5', 'Volumeneinheit, die einem Kubikdezimeter entspricht.', 'Inhalt einer Wasserflasche'),
        UnitRow('hL', 'L', '2.5', 'Volumeneinheit für größere Flüssigkeitsmengen.', 'Fassungsvermögen eines Fasses'),
        UnitRow('gal', 'L', '3', 'US-amerikanisches Flüssigkeitsmaß. Die britische Gallone hat ein anderes Volumen.', 'Volumen eines Kanisters'),
    )),
    ('Masse und Dichte', (
        UnitRow('µg', 'mg', '750', 'Masse im Bereich von Millionstel Gramm.', 'Masse einer Staubprobe'),
        UnitRow('mg', 'g', '125', 'Ein Tausendstel eines Gramms.', 'Masse einer kleinen Feder'),
        UnitRow('g', 'kg', '750', 'Masse im Bereich von Tausendstel Kilogramm.', 'Masse eines Brotlaibs'),
        UnitRow('t', 'kg', '1.6', 'Metrische Tonne für große Massen.', 'Masse eines Fahrzeugs'),
        UnitRow('lb', 'kg', '10', 'Internationales Handelspfund mit 16 Unzen.', 'Masse eines Gepäckstücks'),
        UnitRow('oz', 'g', '4', 'Gewöhnliche Handelsunze, keine Feinunze.', 'Masse einer Packung'),
        UnitRow('ct', 'g', '2.5', 'Metrisches Karat für die Masse von Edelsteinen.', 'Masse eines geschliffenen Steins'),
        _extra('kg/m³', '800', 'Dichte, also Masse pro Volumen.', 'Dichte einer Flüssigkeit'),
    )),
    ('Zeit und Frequenz', (
        UnitRow('ns', 'µs', '500', 'Ein Milliardstel einer Sekunde.', 'Dauer eines Impulses'),
        UnitRow('µs', 'ms', '250', 'Ein Millionstel einer Sekunde.', 'Schaltzeit'),
        UnitRow('ms', 's', '125', 'Ein Tausendstel einer Sekunde.', 'Zeit zwischen zwei Bildern'),
        UnitRow('min', 's', '3.5', 'Zeitspanne von 60 Sekunden.', 'Dauer eines Musikstücks'),
        UnitRow('h', 'min', '1.5', 'Zeitspanne von 60 Minuten.', 'Dauer einer Zugfahrt'),
        UnitRow('d', 'h', '2.5', 'Als Zeiteinheit umfasst ein Tag genau 24 Stunden.', 'Dauer einer Messung'),
        UnitRow('wk', 'd', '3', 'Zeitspanne von sieben Tagen.', 'Beobachtungszeitraum'),
        UnitRow('Hz', 'kHz', '440', 'Frequenz einer periodischen Schwingung. Ein Hertz entspricht einer Schwingung pro Sekunde.', 'Frequenz des Kammertons a′'),
        UnitRow('kHz', 'Hz', '44.1', 'Tausend Schwingungen pro Sekunde.', 'Abtastrate einer Audioaufnahme'),
        UnitRow('MHz', 'kHz', '2.5', 'Eine Million Schwingungen pro Sekunde.', 'Taktfrequenz'),
        UnitRow('GHz', 'MHz', '2.4', 'Eine Milliarde Schwingungen pro Sekunde.', 'Frequenz eines Funksignals'),
    )),
    ('Bewegung und Kraft', (
        UnitRow('m/s', 'km/h', '10', 'Geschwindigkeit als zurückgelegte Strecke pro Zeit.', 'Geschwindigkeit eines Läufers'),
        UnitRow('km/h', 'm/s', '90', 'Geschwindigkeit in Kilometern pro Stunde.', 'Geschwindigkeit eines Zuges'),
        UnitRow('mph', 'km/h', '60', 'Geschwindigkeit in Landmeilen pro Stunde.', 'Geschwindigkeit eines Autos'),
        UnitRow('kn', 'km/h', '12', 'Ein Knoten entspricht einer Seemeile pro Stunde.', 'Fahrt eines Segelboots'),
        UnitRow('cm/s', 'm/s', '35', 'Geschwindigkeit für langsame Bewegungen.', 'Vorschub eines Förderbands'),
        _extra('m/s²', '2.5', 'Beschleunigung als Geschwindigkeitsänderung pro Sekunde.', 'Beschleunigung eines Wagens'),
        _extra('kg·m/s', '8', 'Einheit des Impulses, dem Produkt aus Masse und Geschwindigkeit.', 'Impuls eines rollenden Balls'),
        UnitRow('N', 'mN', '0.25', 'Kraft, die 1 kg mit 1 m/s² beschleunigt.', 'Federkraft'),
        UnitRow('kN', 'N', '3.5', 'Krafteinheit für größere Lasten.', 'Zugkraft eines Seils'),
        UnitRow('mN', 'N', '45', 'Ein Tausendstel eines Newtons.', 'Kraft einer kleinen Feder'),
        _extra('N·m', '2.5', 'Drehmoment aus Kraft und senkrechtem Hebelarm.', 'Drehmoment einer Welle'),
    )),
    ('Druck', (
        UnitRow('Pa', 'hPa', '250', 'Druck einer senkrechten Kraft von 1 N auf 1 m².', 'Druckunterschied'),
        UnitRow('hPa', 'Pa', '1013', 'Druckeinheit der Meteorologie.', 'Luftdruck'),
        UnitRow('kPa', 'Pa', '25', 'Ein Kilopascal entspricht tausend Pascal.', 'Druck in einem Behälter'),
        UnitRow('MPa', 'bar', '2.5', 'Einheit für hohe Drücke und mechanische Spannungen.', 'Druck in einem Zylinder'),
        UnitRow('bar', 'Pa', '2', 'Technische Druckeinheit.', 'Druck einer Flüssigkeit'),
        UnitRow('mbar', 'Pa', '12', 'Ein Tausendstel eines Bar.', 'Druck in einer Vakuumkammer'),
        UnitRow('atm', 'Pa', '2', 'Vereinbarter Referenzdruck, unabhängig vom aktuellen Wetter.', 'Doppelter Normdruck'),
        UnitRow('psi', 'kPa', '30', 'Druck einer Pfundkraft auf einen Quadratzoll.', 'Anzeige eines Manometers'),
    )),
    ('Wärme und Energie', (
        UnitRow('°C', 'K', '20', 'Temperaturskala mit einem um 273,15 verschobenen Nullpunkt gegenüber Kelvin.', 'Raumtemperatur in Kelvin'),
        UnitRow('°F', '°C', '68', 'Temperaturskala mit anderem Nullpunkt und anderer Schrittweite als Celsius.', 'Raumtemperatur in Grad Celsius'),
        UnitRow('J', 'kJ', '750', 'SI-Einheit für Energie, Arbeit und Wärme.', 'Bewegungsenergie'),
        UnitRow('kJ', 'J', '4.5', 'Tausend Joule Energie.', 'Zugeführte Wärme'),
        UnitRow('MJ', 'kJ', '2.5', 'Eine Million Joule Energie.', 'Gespeicherte Energie'),
        UnitRow('Wh', 'J', '15', 'Energie bei einem Watt Leistung während einer Stunde.', 'Energie eines Akkus'),
        UnitRow('kWh', 'MJ', '2.5', 'Energie bei einem Kilowatt Leistung während einer Stunde.', 'Stromverbrauch eines Geräts'),
        UnitRow('cal', 'J', '50', 'Thermochemisch definierte Energieeinheit.', 'Übertragene Wärmemenge'),
        UnitRow('kcal', 'kJ', '250', 'Tausend thermochemische Kalorien.', 'Energieangabe auf einer Verpackung'),
        _extra('J/K', '2.5', 'Wärmekapazität eines Körpers, also zugeführte Wärme pro Kelvin Temperaturanstieg.', 'Wärmekapazität eines Bauteils'),
        _extra('J/(kg·K)', '4200', 'Spezifische Wärmekapazität eines Stoffes.', 'Wärmekapazität bezogen auf ein Gramm'),
    )),
    ('Leistung und Strom', (
        UnitRow('W', 'kW', '750', 'Leistung bei einer Energieübertragung von 1 J pro Sekunde.', 'Leistung eines Motors'),
        UnitRow('kW', 'W', '1.8', 'Einheit für die Leistung elektrischer Geräte und Maschinen.', 'Leistung eines Wasserkochers'),
        UnitRow('MW', 'kW', '3.5', 'Einheit für die Leistung großer Anlagen.', 'Leistung einer Windkraftanlage'),
        UnitRow('PS', 'W', '75', 'Metrische Pferdestärke für mechanische Leistung.', 'Leistung eines Motors'),
        UnitRow('mA', 'A', '350', 'Ein Tausendstel eines Ampere.', 'Stromstärke einer Leuchte'),
        UnitRow('µA', 'mA', '250', 'Ein Millionstel eines Ampere.', 'Ruhestrom eines Sensors'),
        UnitRow('V', 'mV', '1.5', 'Elektrische Spannung, also Energie pro Ladung.', 'Spannung einer Batterie'),
        UnitRow('mV', 'V', '750', 'Ein Tausendstel eines Volt.', 'Ausgangsspannung eines Sensors'),
        _extra('C', '6', 'Elektrische Ladung, die bei 1 A in 1 s fließt.', 'Transportierte Ladung'),
        _extra('Ω', '4.7', 'Elektrischer Widerstand als Verhältnis von Spannung zu Stromstärke.', 'Widerstand einer Spule'),
        _extra('S', '0.25', 'Elektrischer Leitwert, der Kehrwert des Widerstands.', 'Leitwert eines Bauteils'),
        _extra('F', '0.0022', 'Elektrische Kapazität, also Ladung pro Spannung.', 'Kapazität eines Kondensators'),
        _extra('V/m', '0.75', 'Einheit der elektrischen Feldstärke.', 'Feldstärke zwischen zwei Platten'),
        _extra('Ω·m', '0.02', 'Spezifischer elektrischer Widerstand eines Materials.', 'Materialkennwert'),
    )),
    ('Magnetismus', (
        _extra('T', '0.35', 'Magnetische Flussdichte, gemessen in Weber pro Quadratmeter.', 'Flussdichte im Luftspalt'),
        _extra('Wb', '0.025', 'Magnetischer Fluss durch eine Fläche.', 'Fluss durch eine Leiterschleife'),
        _extra('A/m', '0.8', 'Einheit der magnetischen Feldstärke.', 'Feldstärke im Inneren einer Spule'),
        _extra('H', '0.047', 'Induktivität einer Spule, gemessen in Weber pro Ampere.', 'Induktivität einer Drossel'),
    )),
    ('Winkel und Licht', (
        _extra('rad', '0.25', 'Ebener Winkel als Verhältnis von Kreisbogenlänge zu Radius.', 'Drehwinkel'),
        _extra('sr', '0.02', 'Raumwinkel als Verhältnis von Kugelflächenstück zum Quadrat des Radius.', 'Raumwinkel eines Lichtkegels'),
        _extra('rad/s', '2.5', 'Winkeländerung oder Phasenänderung pro Sekunde.', 'Winkelgeschwindigkeit einer Scheibe'),
        _extra('lm', '120', 'Lichtstrom, gewichtet nach der Helligkeitsempfindlichkeit des Auges.', 'Lichtstrom einer Lampe'),
        _extra('lx', '500', 'Beleuchtungsstärke, also auftreffender Lichtstrom pro Fläche.', 'Beleuchtung einer Tischfläche'),
    )),
    ('Aktivität und Dosis', (
        _extra('Bq', '2500', 'Radioaktive Aktivität. Ein Becquerel entspricht einem Kernzerfall pro Sekunde im Mittel.', 'Aktivitätsangabe'),
        _extra('Gy', '0.025', 'Energiedosis, also absorbierte Strahlungsenergie pro Masse.', 'Energieaufnahme eines Materials'),
        _extra('Sv', '0.002', 'Einheit für gewichtete Strahlendosen wie die Äquivalentdosis.', 'Umrechnung einer Dosisangabe'),
        _extra('kat', '0.003', 'Katalytische Aktivität, gemessen als umgesetzte Stoffmenge pro Zeit.', 'Stoffumsatz pro Sekunde'),
    )),
)


def physical_units_html(dark, web=True):
    return reference_table_html('Physikalische Einheiten', UNIT_GROUPS,
                                lambda row: (row.symbol, _unit_tex(row.symbol)), dark, web, kind='units')

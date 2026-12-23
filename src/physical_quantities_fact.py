"""Formelzeichen, SI-Einheiten und Rechenbeispiele für das Mathematik-Dock."""
from typing import NamedTuple

from math_constants_fact import reference_table_html


# Einheitensymbol → deutscher Name und aufrecht gesetzte SI-Schreibweise.
UNITS = {
    's': ('Sekunde', r'\mathrm{s}'),
    'm': ('Meter', r'\mathrm{m}'),
    'kg': ('Kilogramm', r'\mathrm{kg}'),
    'A': ('Ampere', r'\mathrm{A}'),
    'K': ('Kelvin', r'\mathrm{K}'),
    'mol': ('Mol', r'\mathrm{mol}'),
    'cd': ('Candela', r'\mathrm{cd}'),
    'm²': ('Quadratmeter', r'\mathrm{m^2}'),
    'm³': ('Kubikmeter', r'\mathrm{m^3}'),
    'kg/m³': ('Kilogramm pro Kubikmeter', r'\mathrm{kg/m^3}'),
    'm/s': ('Meter pro Sekunde', r'\mathrm{m/s}'),
    'm/s²': ('Meter pro Sekunde zum Quadrat', r'\mathrm{m/s^2}'),
    'N': ('Newton', r'\mathrm{N}'),
    'kg·m/s': ('Kilogramm mal Meter pro Sekunde', r'\mathrm{kg\cdot m/s}'),
    'N·m': ('Newtonmeter', r'\mathrm{N\cdot m}'),
    'Pa': ('Pascal', r'\mathrm{Pa}'),
    'J': ('Joule', r'\mathrm{J}'),
    'W': ('Watt', r'\mathrm{W}'),
    'J/K': ('Joule pro Kelvin', r'\mathrm{J/K}'),
    'J/(kg·K)': ('Joule pro Kilogramm und Kelvin', r'\mathrm{J/(kg\cdot K)}'),
    'C': ('Coulomb', r'\mathrm{C}'),
    'V': ('Volt', r'\mathrm{V}'),
    'Ω': ('Ohm', r'\Omega'),
    'S': ('Siemens', r'\mathrm{S}'),
    'F': ('Farad', r'\mathrm{F}'),
    'V/m': ('Volt pro Meter', r'\mathrm{V/m}'),
    'Ω·m': ('Ohm mal Meter', r'\Omega\cdot\mathrm{m}'),
    'T': ('Tesla', r'\mathrm{T}'),
    'Wb': ('Weber', r'\mathrm{Wb}'),
    'A/m': ('Ampere pro Meter', r'\mathrm{A/m}'),
    'H': ('Henry', r'\mathrm{H}'),
    'Hz': ('Hertz', r'\mathrm{Hz}'),
    'rad/s': ('Radiant pro Sekunde', r'\mathrm{rad/s}'),
    'lm': ('Lumen', r'\mathrm{lm}'),
    'lx': ('Lux', r'\mathrm{lx}'),
}


class Quantity(NamedTuple):
    name: str
    symbol: str
    tex: str
    unit: str
    meaning: str
    context: str
    expression: str
    expression_tex: str
    result: str

    @property
    def unit_name(self):
        return UNITS[self.unit][0]

    @property
    def unit_tex(self):
        return UNITS[self.unit][1]

    @property
    def example(self):
        return f'{self.symbol} = {self.expression} = {self.result} {self.unit}'

    @property
    def example_tex(self):
        number = self.result.replace(',', '{,}').replace('π', r'\pi')
        return rf'{self.tex}={self.expression_tex}={number}\,{self.unit_tex}'


QUANTITY_GROUPS = (
    ('SI-Basisgrößen', (
        Quantity('Zeit', 't', 't', 's', 'Dauer zwischen zwei Ereignissen.',
                 'Drei Runden zu je 40 Sekunden', '3 · 40 s', r'3\cdot40\,\mathrm{s}', '120'),
        Quantity('Länge', 'ℓ', r'\ell', 'm', 'Abstand zwischen zwei Punkten oder Ausdehnung eines Körpers.',
                 'Vier Abschnitte von je 2 Metern', '4 · 2 m', r'4\cdot2\,\mathrm{m}', '8'),
        Quantity('Masse', 'm', 'm', 'kg', 'Maß für die Trägheit eines Körpers.',
                 'Sechs Pakete mit jeweils 0,5 kg Masse', '6 · 0,5 kg', r'6\cdot0{,}5\,\mathrm{kg}', '3'),
        Quantity('Elektrische Stromstärke', 'I', 'I', 'A', 'Ladung, die pro Zeit durch einen Leiterquerschnitt fließt.',
                 'Bei konstantem Strom fließen 12 C in 4 s', 'Q/t', r'\frac{Q}{t}', '3'),
        Quantity('Thermodynamische Temperatur', 'T', 'T', 'K', 'Temperatur auf einer Skala mit dem absoluten Nullpunkt als Ursprung.',
                 'Umrechnung einer Raumtemperatur von 20 °C', '(20 + 273,15) K', r'(20+273{,}15)\,\mathrm{K}', '293,15'),
        Quantity('Stoffmenge', 'n', 'n', 'mol', 'Gibt an, wie viele definierte Teilchen, etwa Moleküle, in einer Probe enthalten sind.',
                 '36 g eines Stoffes mit der molaren Masse 18 g/mol', 'm/M', r'\frac{m}{M}', '2'),
        Quantity('Lichtstärke', 'Iᵥ', r'I_{\mathrm v}', 'cd', 'Lichtstrom pro Raumwinkel in einer bestimmten Richtung.',
                 '60 lm gleichmäßig in 2 sr Raumwinkel', 'Φᵥ/Ω', r'\frac{\Phi_{\mathrm v}}{\Omega}', '30'),
    )),
    ('Mechanik', (
        Quantity('Flächeninhalt', 'A', 'A', 'm²', 'Größe einer zweidimensionalen Fläche.',
                 'Rechteck mit 4 m Länge und 3 m Breite', 'a · b', r'a\cdot b', '12'),
        Quantity('Volumen', 'V', 'V', 'm³', 'Rauminhalt eines Körpers.',
                 'Quader mit Kanten von 2 m, 3 m und 4 m', 'a · b · c', r'a\cdot b\cdot c', '24'),
        Quantity('Dichte', 'ρ', r'\rho', 'kg/m³', 'Masse pro Volumen.',
                 'Ein Block mit 6 kg Masse und 0,003 m³ Volumen', 'm/V', r'\frac{m}{V}', '2000'),
        Quantity('Geschwindigkeit', 'v', 'v', 'm/s', 'Änderung des Ortes pro Zeit, hier bei gleichförmiger geradliniger Bewegung.',
                 'Ein Zug legt in 10 s genau 200 m zurück', 's/t', r'\frac{s}{t}', '20'),
        Quantity('Beschleunigung', 'a', 'a', 'm/s²', 'Änderung der Geschwindigkeit pro Zeit.',
                 'Gleichmäßig von 0 auf 12 m/s in 4 s', 'Δv/Δt', r'\frac{\Delta v}{\Delta t}', '3'),
        Quantity('Kraft', 'F', 'F', 'N', 'Eine resultierende Kraft beschleunigt einen Körper.',
                 'Ein Körper von 5 kg wird mit 2 m/s² beschleunigt', 'm · a', r'm\cdot a', '10'),
        Quantity('Impuls', 'p', 'p', 'kg·m/s', 'Produkt aus Masse und Geschwindigkeit in der klassischen Mechanik.',
                 'Ein Ball von 0,5 kg fliegt mit 8 m/s', 'm · v', r'm\cdot v', '4'),
        Quantity('Drehmoment', 'M', 'M', 'N·m', 'Drehwirkung einer Kraft um eine Achse.',
                 'Eine Kraft von 40 N greift senkrecht an einem 0,3 m langen Hebel an', 'F · r', r'F\cdot r', '12'),
        Quantity('Druck', 'p', 'p', 'Pa', 'Senkrechte Kraft pro Fläche.',
                 '100 N verteilen sich gleichmäßig auf 0,02 m²', 'F/A', r'\frac{F}{A}', '5000'),
    )),
    ('Energie und Wärme', (
        Quantity('Mechanische Arbeit', 'W', 'W', 'J', 'Energie, die eine Kraft entlang eines Weges überträgt.',
                 'Eine konstante Kraft von 20 N wirkt über 3 m in Bewegungsrichtung', 'F · s', r'F\cdot s', '60'),
        Quantity('Kinetische Energie', 'E_kin', r'E_{\mathrm{kin}}', 'J', 'Energie eines Körpers aufgrund seiner Bewegung.',
                 'Ein Wagen von 2 kg fährt mit 3 m/s', 'mv²/2', r'\frac{mv^2}{2}', '9'),
        Quantity('Potenzielle Energie', 'E_pot', r'E_{\mathrm{pot}}', 'J', 'Lageenergie relativ zu einer gewählten Bezugshöhe.',
                 '2 kg in 5 m Höhe bei einer Fallbeschleunigung von 9,81 m/s²', 'mgh', 'mgh', '98,1'),
        Quantity('Leistung', 'P', 'P', 'W', 'Übertragene Energie pro Zeit.',
                 'Eine Maschine verrichtet gleichmäßig 600 J Arbeit in 3 s', 'W/t', r'\frac{W}{t}', '200'),
        Quantity('Wärmemenge', 'Q', 'Q', 'J', 'Energie, die aufgrund eines Temperaturunterschieds übertragen wird.',
                 'Ein Körper mit 50 J/K Wärmekapazität erwärmt sich ohne Verluste um 4 K', 'C · ΔT', r'C\cdot\Delta T', '200'),
        Quantity('Wärmekapazität', 'C', 'C', 'J/K', 'Benötigte Wärme pro Kelvin Temperaturerhöhung eines Körpers unter festgelegten Bedingungen.',
                 '300 J erhöhen die Temperatur um 6 K', 'Q/ΔT', r'\frac{Q}{\Delta T}', '50'),
        Quantity('Spezifische Wärmekapazität', 'c', 'c', 'J/(kg·K)', 'Wärmekapazität pro Masse eines Stoffes.',
                 'Eine Probe von 2 kg hat eine Wärmekapazität von 1800 J/K', 'C/m', r'\frac{C}{m}', '900'),
    )),
    ('Elektrizität', (
        Quantity('Elektrische Ladung', 'Q', 'Q', 'C', 'Ladungsmenge, die beispielsweise durch einen Leiter transportiert wird.',
                 'Ein konstanter Strom von 2 A fließt 5 s lang', 'I · t', r'I\cdot t', '10'),
        Quantity('Elektrische Spannung', 'U', 'U', 'V', 'Elektrische Potenzialdifferenz zwischen zwei Punkten.',
                 'Bei 3 C Ladung werden 18 J Energie übertragen', 'W/Q', r'\frac{W}{Q}', '6'),
        Quantity('Elektrischer Widerstand', 'R', 'R', 'Ω', 'Verhältnis von Spannung zu Stromstärke.',
                 'An einem Widerstand fließen bei 12 V genau 2 A', 'U/I', r'\frac{U}{I}', '6'),
        Quantity('Elektrischer Leitwert', 'G', 'G', 'S', 'Kehrwert des elektrischen Widerstands.',
                 'Leitwert eines Widerstands von 4 Ω', '1/R', r'\frac{1}{R}', '0,25'),
        Quantity('Elektrische Kapazität', 'C', 'C', 'F', 'Gespeicherte Ladung pro Spannung eines Kondensators.',
                 'Ein Kondensator speichert bei 5 V eine Ladung von 0,01 C', 'Q/U', r'\frac{Q}{U}', '0,002'),
        Quantity('Elektrische Feldstärke', 'E', 'E', 'V/m', 'Kraft auf eine positive Probeladung pro Ladungseinheit.',
                 'Homogenes Feld zwischen Platten mit 10 V Spannung und 0,02 m Abstand', 'U/d', r'\frac{U}{d}', '500'),
        Quantity('Elektrische Leistung', 'P_el', r'P_{\mathrm{el}}', 'W', 'Elektrisch übertragene Energie pro Zeit.',
                 'Ein Gleichstromverbraucher nimmt bei 12 V einen Strom von 2 A auf', 'U · I', r'U\cdot I', '24'),
        Quantity('Spezifischer Widerstand', 'ρ', r'\rho', 'Ω·m', 'Materialeigenschaft, die den Widerstand eines Leiters bei gegebener Temperatur bestimmt.',
                 'Homogener Leiter mit 2 Ω, 1 m Länge und 1 mm² Querschnitt', 'RA/ℓ', r'\frac{RA}{\ell}', '0,000002'),
    )),
    ('Magnetismus', (
        Quantity('Magnetische Flussdichte', 'B', 'B', 'T', 'Magnetischer Fluss pro senkrecht zum Feld stehender Fläche bei homogenem Feld.',
                 'Ein Fluss von 0,02 Wb durchsetzt 0,1 m² senkrecht', 'Φ/A', r'\frac{\Phi}{A}', '0,2'),
        Quantity('Magnetischer Fluss', 'Φ', r'\Phi', 'Wb', 'Maß dafür, wie stark ein Magnetfeld eine Fläche durchsetzt.',
                 'Ein homogenes Feld von 0,5 T durchsetzt 0,04 m² senkrecht', 'B · A', r'B\cdot A', '0,02'),
        Quantity('Magnetische Feldstärke', 'H', 'H', 'A/m', 'Beschreibt die magnetisierende Wirkung elektrischer Ströme.',
                 'Ideale lange Spule mit 500 Windungen, 0,5 m Länge und 2 A Strom', 'NI/ℓ', r'\frac{NI}{\ell}', '2000'),
        Quantity('Induktivität', 'L', 'L', 'H', 'Verhältnis von Flussverkettung zu Stromstärke bei einer linearen Spule.',
                 'Bei 2 A beträgt die Flussverkettung 0,1 Wb', 'Ψ/I', r'\frac{\Psi}{I}', '0,05'),
    )),
    ('Wellen und Licht', (
        Quantity('Periodendauer', 'T', 'T', 's', 'Dauer einer vollständigen Schwingung.',
                 'Eine Schwingung mit 50 Hz', '1/f', r'\frac{1}{f}', '0,02'),
        Quantity('Frequenz', 'f', 'f', 'Hz', 'Anzahl vollständiger Schwingungen pro Sekunde.',
                 '120 Schwingungen in 2 s', 'N/t', r'\frac{N}{t}', '60'),
        Quantity('Wellenlänge', 'λ', r'\lambda', 'm', 'Abstand zwischen zwei aufeinanderfolgenden Wellenbergen.',
                 'Eine Welle mit 340 m/s Phasengeschwindigkeit und 170 Hz', 'v/f', r'\frac{v}{f}', '2'),
        Quantity('Kreisfrequenz', 'ω', r'\omega', 'rad/s', 'Änderung der Phase einer harmonischen Schwingung pro Zeit.',
                 'Bei 5 Hz durchläuft die Phase fünf volle Umdrehungen pro Sekunde', '2πf', r'2\pi f', '10π'),
        Quantity('Phasengeschwindigkeit', 'v_ph', r'v_{\mathrm{ph}}', 'm/s', 'Geschwindigkeit eines Punktes gleicher Phase, etwa eines Wellenbergs.',
                 'Wellenlänge 0,5 m bei einer Frequenz von 8 Hz', 'λ · f', r'\lambda\cdot f', '4'),
        Quantity('Lichtstrom', 'Φᵥ', r'\Phi_{\mathrm v}', 'lm', 'Strahlungsleistung, gewichtet nach der Helligkeitsempfindlichkeit des menschlichen Auges.',
                 'Konstante Lichtstärke von 40 cd innerhalb eines Raumwinkels von 2 sr', 'Iᵥ · Ω', r'I_{\mathrm v}\cdot\Omega', '80'),
        Quantity('Beleuchtungsstärke', 'Eᵥ', r'E_{\mathrm v}', 'lx', 'Auf eine Fläche auftreffender Lichtstrom pro Flächeninhalt.',
                 '600 lm treffen gleichmäßig auf eine Fläche von 3 m²', 'Φᵥ/A', r'\frac{\Phi_{\mathrm v}}{A}', '200'),
    )),
)


def physical_quantities_html(dark, web=True):
    return reference_table_html('Physikalische Größen', QUANTITY_GROUPS,
                                lambda q: (q.symbol, q.tex), dark, web, kind='quantities')

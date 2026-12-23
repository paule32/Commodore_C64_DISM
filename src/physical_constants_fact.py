"""Physikalische Konstanten und Bezugswerte nach CODATA 2022.
Quelle: https://physics.nist.gov/cuu/Constants/Table/allascii.txt
"""
from typing import NamedTuple

from math_constants_fact import constants_table_html


EXACT = 'Exakt definiert'
STANDARD = 'Exakter Bezugswert'
DERIVED = 'Exakt abgeleitet, gerundet angezeigt'
MEASURED = 'Messwert'

class PhysicalConstant(NamedTuple):
    name: str
    symbol: str
    tex: str
    number: str  # Dezimalzahl mit optionalem Zehnerexponenten
    unit: str
    unit_tex: str
    status: str
    meaning: str
    context: str
    example: str
    example_tex: str


PHYSICAL_GROUPS = (
    ('Mechanik und Licht', (
        PhysicalConstant('Lichtgeschwindigkeit', 'c', 'c', '299792458',
                         'm/s', r'\mathrm{m/s}', EXACT,
                         'Geschwindigkeit, mit der sich Licht im Vakuum ausbreitet.',
                         'Lichtweg in einer Mikrosekunde im Vakuum',
                         's = c · 1 µs ≈ 299,79 m', r's=c\cdot 1\,\mu\mathrm{s}\approx299{,}79\,\mathrm{m}'),
        PhysicalConstant('Gravitationskonstante', 'G', 'G', '6.67430e-11',
                         'm³/(kg·s²)', r'\mathrm{m^3/(kg\cdot s^2)}', MEASURED,
                         'Bestimmt die Stärke der Anziehung zwischen zwei Massen im Newtonschen Gravitationsgesetz.',
                         'Zwei Punktmassen von 5 kg und 8 kg im Abstand von 2 m',
                         'F = Gm₁m₂/r² ≈ 6,67 · 10⁻¹⁰ N',
                         r'F=G\frac{m_1m_2}{r^2}\approx6{,}67\cdot10^{-10}\,\mathrm{N}'),
        PhysicalConstant('Normfallbeschleunigung', 'gₙ', 'g_{\\mathrm n}', '9.80665',
                         'm/s²', r'\mathrm{m/s^2}', STANDARD,
                         'Vereinbarter Referenzwert für die Fallbeschleunigung. Der örtliche Wert kann abweichen.',
                         'Gewichtskraft einer Masse von 2 kg unter Normfallbeschleunigung',
                         'F = mgₙ ≈ 19,61 N', r'F=mg_{\mathrm n}\approx19{,}61\,\mathrm{N}'),
        PhysicalConstant('Normatmosphäre', 'pₐₜₘ', r'p_{\mathrm{atm}}', '101325',
                         'Pa', r'\mathrm{Pa}', STANDARD,
                         'Festgelegter Vergleichsdruck, der einer Standardatmosphäre entspricht.',
                         'Kraft bei diesem Druckunterschied auf 100 cm² Fläche',
                         'F = pₐₜₘ A = 1013,25 N', r'F=p_{\mathrm{atm}} A=1013{,}25\,\mathrm{N}'),
    )),
    ('Quantenphysik', (
        PhysicalConstant('Plancksches Wirkungsquantum', 'h', 'h', '6.62607015e-34',
                         'J·s', r'\mathrm{J\cdot s}', EXACT,
                         'Verknüpft die Energie eines Photons mit der Frequenz des Lichts.',
                         'Energie eines Photons bei 500 THz',
                         'E = hf ≈ 3,31 · 10⁻¹⁹ J', r'E=hf\approx3{,}31\cdot10^{-19}\,\mathrm{J}'),
        PhysicalConstant('Reduziertes Wirkungsquantum', 'ℏ', r'\hbar', '1.054571818e-34',
                         'J·s', r'\mathrm{J\cdot s}', DERIVED,
                         'Das Plancksche Wirkungsquantum geteilt durch 2π. Es verknüpft Energie und Kreisfrequenz.',
                         'Photon mit einer Kreisfrequenz von 10¹² rad/s',
                         'E = ℏω ≈ 1,05 · 10⁻²² J', r'E=\hbar\omega\approx1{,}05\cdot10^{-22}\,\mathrm{J}'),
        PhysicalConstant('Bohrscher Radius', 'a₀', 'a_0', '5.29177210544e-11',
                         'm', r'\mathrm{m}', MEASURED,
                         'Längenskala des Wasserstoffatoms. Im Bohrschen Modell mit festem Kern ist dies der Radius der ersten Bahn.',
                         'Radius der zweiten Bahn in diesem Modell',
                         'r₂ = 4a₀ ≈ 211,67 pm', r'r_2=4a_0\approx211{,}67\,\mathrm{pm}'),
        PhysicalConstant('Rydberg-Konstante', 'R∞', r'R_\infty', '10973731.568157',
                         'm⁻¹', r'\mathrm{m}^{-1}', MEASURED,
                         'Bestimmt die Wellenzahlen der Wasserstoff-Spektrallinien im Grenzfall eines unendlich schweren Kerns.',
                         'Übergang vom zweiten zum ersten Niveau in diesem Modell',
                         'λ = 4/(3R∞) ≈ 121,50 nm', r'\lambda=\frac{4}{3R_\infty}\approx121{,}50\,\mathrm{nm}'),
    )),
    ('Teilchenmassen', (
        PhysicalConstant('Elektronenmasse', 'mₑ', r'm_{\mathrm e}', '9.1093837139e-31',
                         'kg', r'\mathrm{kg}', MEASURED,
                         'Ruhemasse eines freien Elektrons.',
                         'Ruheenergie eines Elektrons',
                         'E₀ = mₑc² ≈ 8,19 · 10⁻¹⁴ J', r'E_0=m_{\mathrm e}c^2\approx8{,}19\cdot10^{-14}\,\mathrm{J}'),
        PhysicalConstant('Protonenmasse', 'mₚ', r'm_{\mathrm p}', '1.67262192595e-27',
                         'kg', r'\mathrm{kg}', MEASURED,
                         'Ruhemasse eines freien Protons, des Kerns des gewöhnlichen Wasserstoffatoms.',
                         'Massenverhältnis von Proton und Elektron',
                         'mₚ/mₑ ≈ 1836,15', r'\frac{m_{\mathrm p}}{m_{\mathrm e}}\approx1836{,}15'),
        PhysicalConstant('Neutronenmasse', 'mₙ', r'm_{\mathrm n}', '1.67492750056e-27',
                         'kg', r'\mathrm{kg}', MEASURED,
                         'Ruhemasse eines freien Neutrons. Sie ist etwas größer als die Protonenmasse.',
                         'Massendifferenz zwischen Neutron und Proton',
                         'mₙ − mₚ ≈ 2,31 · 10⁻³⁰ kg', r'm_{\mathrm n}-m_{\mathrm p}\approx2{,}31\cdot10^{-30}\,\mathrm{kg}'),
        PhysicalConstant('Atomare Massenkonstante', 'mᵤ', r'm_{\mathrm u}', '1.66053906892e-27',
                         'kg', r'\mathrm{kg}', MEASURED,
                         'Ein Zwölftel der Masse eines freien, neutralen Kohlenstoff-12-Atoms im Grundzustand.',
                         'Masse eines solchen Kohlenstoffatoms',
                         '12mᵤ ≈ 1,993 · 10⁻²⁶ kg', r'12m_{\mathrm u}\approx1{,}993\cdot10^{-26}\,\mathrm{kg}'),
    )),
    ('Elektromagnetismus', (
        PhysicalConstant('Elementarladung', 'e', 'e', '1.602176634e-19',
                         'C', r'\mathrm{C}', EXACT,
                         'Positive Ladung eines Protons. Ein Elektron trägt die entgegengesetzte Ladung.',
                         'Gesamtladung einer Million Elektronen',
                         'Q = −10⁶e ≈ −1,60 · 10⁻¹³ C', r'Q=-10^6e\approx-1{,}60\cdot10^{-13}\,\mathrm{C}'),
        PhysicalConstant('Elektrische Feldkonstante', 'ε₀', r'\varepsilon_0', '8.8541878188e-12',
                         'F/m', r'\mathrm{F/m}', MEASURED,
                         'Permittivität des Vakuums. Sie verknüpft dort die elektrische Flussdichte mit der elektrischen Feldstärke.',
                         'Parallele Platten mit 100 cm² Fläche und 1 mm Abstand im Vakuum, ohne Randeffekte',
                         'C = ε₀A/d ≈ 88,54 pF', r'C=\varepsilon_0\frac{A}{d}\approx88{,}54\,\mathrm{pF}'),
        PhysicalConstant('Magnetische Feldkonstante', 'μ₀', r'\mu_0', '1.25663706127e-6',
                         'N/A²', r'\mathrm{N/A^2}', MEASURED,
                         'Permeabilität des Vakuums. Sie verknüpft dort magnetische Flussdichte und Feldstärke.',
                         'Magnetfeld in 10 cm Abstand von einem langen geraden Leiter mit 2 A im Vakuum',
                         'B = μ₀I/(2πr) ≈ 4,00 µT', r'B=\frac{\mu_0 I}{2\pi r}\approx4{,}00\,\mu\mathrm{T}'),
        PhysicalConstant('Faraday-Konstante', 'F', 'F', '96485.33212',
                         'C/mol', r'\mathrm{C/mol}', DERIVED,
                         'Ladungsbetrag eines Mols Elektronen. Er entspricht dem Produkt aus Elementarladung und Avogadro-Konstante.',
                         'Ladungsbetrag von 0,5 mol Elektronen',
                         '|Q| = nF ≈ 48,24 kC', r'|Q|=nF\approx48{,}24\,\mathrm{kC}'),
    )),
    ('Wärme und Materie', (
        PhysicalConstant('Boltzmann-Konstante', 'k_B', r'k_{\mathrm B}', '1.380649e-23',
                         'J/K', r'\mathrm{J/K}', EXACT,
                         'Verknüpft die absolute Temperatur mit einer charakteristischen thermischen Energie pro Teilchen.',
                         'Thermische Energieskala bei 300 K',
                         'k_BT ≈ 4,14 · 10⁻²¹ J', r'k_{\mathrm B}T\approx4{,}14\cdot10^{-21}\,\mathrm{J}'),
        PhysicalConstant('Avogadro-Konstante', 'N_A', r'N_{\mathrm A}', '6.02214076e23',
                         'mol⁻¹', r'\mathrm{mol}^{-1}', EXACT,
                         'Anzahl der angegebenen Teilchen pro Mol.',
                         'Zahl der Moleküle in 0,5 mol Wasser',
                         'N = nN_A ≈ 3,01 · 10²³', r'N=nN_{\mathrm A}\approx3{,}01\cdot10^{23}'),
        PhysicalConstant('Universelle Gaskonstante', 'R', 'R', '8.314462618',
                         'J/(mol·K)', r'\mathrm{J/(mol\cdot K)}', DERIVED,
                         'Verknüpft bei idealen Gasen Druck, Volumen, Stoffmenge und absolute Temperatur.',
                         'Druck von 1 mol idealem Gas bei 300 K in 25 Litern',
                         'p = nRT/V ≈ 99,77 kPa', r'p=\frac{nRT}{V}\approx99{,}77\,\mathrm{kPa}'),
        PhysicalConstant('Stefan-Boltzmann-Konstante', 'σ', r'\sigma', '5.670374419e-8',
                         'W/(m²·K⁴)', r'\mathrm{W/(m^2\cdot K^4)}', DERIVED,
                         'Die Strahlungsleistung eines schwarzen Körpers pro Fläche wächst mit der vierten Potenz seiner absoluten Temperatur.',
                         'Abgestrahlte Leistung pro Fläche bei 300 K',
                         'P/A = σT⁴ ≈ 459,3 W/m²', r'\frac{P}{A}=\sigma T^4\approx459{,}3\,\mathrm{W/m^2}'),
    )),
)


def physical_value(c):
    mantissa, _, exponent = c.number.partition('e')
    integer, point, digits = mantissa.partition('.')
    mantissa = format(int(integer), ',').replace(',', ' ') + point + digits
    exact = c.status in (EXACT, STANDARD)
    plain = c.symbol + (' = ' if exact else ' ≈ ') + mantissa.replace('.', ',')
    tex = c.tex + ('=' if exact else r'\approx ') + mantissa.replace('.', '{,}').replace(' ', r'\,')
    if exponent:
        plain += ' · 10' + exponent.translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
        tex += r'\cdot10^{' + exponent + '}'
    return plain, tex


def physical_constants_html(dark, web=True):
    return constants_table_html('Physikalische Konstanten', PHYSICAL_GROUPS, physical_value,
                                dark, web, with_units=True)

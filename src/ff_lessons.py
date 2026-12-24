"""Lernseiten zu Ein-Bit-Speichern. Tabelle und Versuch nutzen dieselbe Übergangsfunktion."""
from base64 import b64encode
from html import escape
from itertools import product
import re
from typing import Callable, NamedTuple, Optional

from boolean_lessons import lesson_html
from flipflops_fact import FLIPFLOPS, flipflops_html

ROOT = 'flipflops'
RS, JK, D, T = FLIPFLOPS


class Circuit(NamedTuple):
    label: str
    pins: str
    transition: Callable
    initial: int
    # Bei getakteten Schaltungen steht das erste Bit für das Flankenereignis.
    samples: str
    edge: str = '↑'
    asynchronous: str = ''

    @property
    def names(self):
        return ('F' if self.edge else '') + self.pins + 'Q'

    @property
    def start(self):
        return self.samples.split()[0]+str(self.initial)

    def advance(self, code):
        values = dict(zip(self.names, map(int,code), strict=True))
        if self.edge and not values['F'] and not any(values[k] for k in self.asynchronous):
            return values['Q']
        return self.transition(*(values[k] for k in self.pins), values['Q'])

    @property
    def rows(self):
        return tuple((code,self.advance(code)) for code in
                     (''.join(bits) for bits in product('01',repeat=len(self.names))))

    @property
    def sequence(self):
        q = self.initial
        steps = []
        for sample in self.samples.split():
            code = sample+str(q)
            q = self.advance(code)
            steps.append((code,q))
        return steps


class Page(NamedTuple):
    name: str
    meaning: str
    rule: str
    context: str
    note: str
    circuit: Optional[Circuit] = None
    extra: str = ''
    calculation: str = ''

    @property
    def example(self):
        if not self.circuit:
            return self.calculation
        c = self.circuit
        code = c.start
        env = dict(zip(c.names,code))
        expr = self.rule.split(' = ')[1]
        replaced = re.sub('Qₙ|[A-Z]',lambda m: env[m[0][0]],expr)
        result = str(c.advance(code))
        return 'Qₙ₊₁ = ' + (replaced+' = ' if replaced != result else '') + result


BRANCHES, PAGES = {}, {}


def group(slug, title, intro, pages):
    key = 'ff_'+slug
    keys = tuple('ff_'+s for s in pages)
    BRANCHES[key] = keys
    first = next(iter(pages.values()))
    PAGES[key] = first._replace(name=title, meaning=intro)
    PAGES.update(zip(keys, pages.values(),strict=True))


def basic(ff, samples, note):
    return Page(ff.kind+'-Flip-Flop',ff.meaning,'Qₙ₊₁ = '+ff.equation,ff.example,note,
                Circuit(ff.kind,ff.pins,ff.transition,ff.before,samples))


group('types','Grundtypen',
      'Ein Flip-Flop speichert ein Bit. Qₙ ist der bisherige Zustand und Qₙ₊₁ der Zustand nach dem nächsten Schritt. Die vier Grundtypen hier übernehmen ihre Eingaben an der steigenden Taktflanke.', {
    'rs': basic(RS,'110 100 001 100 101 100','Die Gleichung gilt bei einer steigenden Flanke nur für S und R, die nicht beide 1 sind. Ohne Flanke bleibt Q erhalten.'),
    'jk': basic(JK,'111 111 100 101 110 011','Anders als beim RS-Typ ist J = K = 1 zulässig. Zwei aufeinanderfolgende aktive Flanken stellen dann den Ausgangswert wieder her.'),
    'd': basic(D,'11 00 01 10 00 11','Ändere D bei ausgeschalteter Flanke. Der gespeicherte Wert ändert sich erst mit dem nächsten aktiven Takt.'),
    't': basic(T,'11 11 11 11 11 11','Ein vollständiger Ausgangszyklus braucht bei T = 1 zwei Taktperioden.'),
})

group('latches','Latches und Pegelsteuerung',
      'Ein Latch reagiert auf anliegende Pegel. Bei einem transparenten D-Latch folgt Q während der Freigabe den Daten. Ein flankengesteuertes Flip-Flop liest sie nur zum Flankenzeitpunkt ein.', {
    'nor_latch': Page('RS-Latch aus NOR-Gattern',
        'Zwei rückgekoppelte NOR-Gatter speichern ein Bit. Eine 1 an S setzt Q, eine 1 an R löscht Q. Zwei Nullen halten den Zustand.',
        'Qₙ₊₁ = S ∨ (Qₙ ∧ ¬R)', 'Ein kurzer Impuls an S schaltet die Warnleuchte ein. Danach hält das Latch den Zustand auch bei S = R = 0.',
        'S = R = 1 erzwingt zwei niedrige Ausgänge. Die Komplementbeziehung geht verloren und gleichzeitiges Freigeben kann zu einem unbestimmten Endzustand führen.',
        Circuit('RS · NOR','SR',RS.transition,0,'10 00 01 00 10 00','')),
    'nand_latch': Page('RS-Latch aus NAND-Gattern',
        'S und R bezeichnen hier die tatsächlichen Pegel der aktiv niedrigen Eingänge. Eine 0 an S setzt, eine 0 an R löscht. Zwei Einsen halten den Zustand.',
        'Qₙ₊₁ = ¬S ∨ (Qₙ ∧ R)', 'Ein Taster zieht S auf 0, während R auf 1 bleibt. Die gespeicherte 1 bleibt nach dem Loslassen bestehen.',
        'S = R = 0 ist unzulässig. Beide Ausgänge werden dann 1. Die Kreise an den Eingängen kennzeichnen die aktive Null.',
        Circuit('RS · NAND','SR',lambda s,r,q: RS.transition(1-s,1-r,q),0,'01 11 10 11 01 11','')),
    'enabled_rs': Page('RS-Latch mit Freigabe',
        'Bei E = 1 wirken S und R wie beim aktiven High-RS-Latch. Bei E = 0 ist die Eingabestufe gesperrt und der Zustand bleibt gespeichert.',
        'Qₙ₊₁ = (E ∧ S) ∨ (Qₙ ∧ ¬(E ∧ R))','Eine gesetzte Freigabe E lässt das Setzsignal S passieren. Nach dem Sperren hat ein Löschsignal keine Wirkung.',
        'Nur bei E = 1 ist S = R = 1 verboten.',
        Circuit('RS · EN','ESR',lambda e,s,r,q: RS.transition(s,r,q) if e else q,0,'110 001 101 010 110 000','')),
    'd_latch': Page('Transparentes D-Latch',
        'Während E = 1 folgt Q dem Datenpegel D. Bei E = 0 hält das Latch den zuletzt übernommenen Wert.',
        'Qₙ₊₁ = (E ∧ D) ∨ (¬E ∧ Qₙ)','E und D liegen auf 1. Wird E zuerst abgeschaltet, bleibt die 1 gespeichert, auch wenn D anschließend auf 0 fällt.',
        'Der Versuch zeigt jeweils den stabilen Zustand nach einer Pegeländerung. Es ist keine Taktflanke erforderlich.',
        Circuit('D · EN','ED',lambda e,d,q: d if e else q,0,'11 01 00 10 11 01','')),
})

group('clock','Takt und Freigabe',
      'Eine steigende Flanke ist der Wechsel von 0 auf 1, eine fallende der Wechsel von 1 auf 0. Die Freigabe entscheidet zusätzlich, ob der Speicher eine aktive Flanke nutzt.', {
    'fall_d': Page('D-Flip-Flop mit fallender Flanke',
        'Der Datenwert wird ausschließlich beim Übergang von CLK = 1 auf CLK = 0 übernommen.',
        'Qₙ₊₁ = D','D liegt auf 0, der Speicher enthält 1. Die fallende Flanke löscht das gespeicherte Bit.',
        'Der Kreis vor dem Taktdreieck kennzeichnet die fallende Flanke. Eine steigende Flanke wird hier wie „keine aktive Flanke“ behandelt.',
        Circuit('D','D',D.transition,1,'10 01 11 00 10 11','↓')),
    'fall_jk': Page('JK-Flip-Flop mit fallender Flanke',
        'J und K bestimmen die Zustandsänderung an der fallenden Flanke. Sind beide aktiv, wechselt Q genau einmal pro fallender Flanke.',
        'Qₙ₊₁ = '+JK.equation,'Beide Eingänge liegen auf 1. Die fallende Flanke schaltet Q von 0 auf 1.',
        'Ein gleichbleibender niedriger Taktpegel löst keinen weiteren Wechsel aus.',
        Circuit('JK','JK',JK.transition,0,'111 011 111 010 110 101','↓')),
    'enable_d': Page('D-Flip-Flop mit Taktfreigabe',
        'Eine aktive Flanke übernimmt D nur bei E = 1. Bei E = 0 führt der Dateneingang intern den bisherigen Wert zurück.',
        'Qₙ₊₁ = (E ∧ D) ∨ (¬E ∧ Qₙ)','Ein Register enthält 1. Obwohl D = 0 ist, bleibt der Wert beim Takt erhalten, weil E = 0 ist.',
        'Vergleiche das transparente D-Latch. Hier genügt ein aktives E allein nicht.',
        Circuit('D · CE','ED',lambda e,d,q: d if e else q,1,'100 110 011 111 100 110')),
    'master_slave': Page('Master-Slave-Flip-Flop',
        'Zwei D-Latches arbeiten mit gegenphasiger Freigabe. Im gezeigten Modell ist der Master bei hohem Takt transparent. Bei der fallenden Flanke schließt er und der Slave übernimmt seinen Wert.',
        'Qₙ₊₁ = D','Der Master folgt bei hohem Takt einer 1. Mit der fallenden Flanke erscheint die gespeicherte 1 am Slave-Ausgang.',
        'Die Tabelle betrachtet den äußeren Ausgang. D steht für den stabilen Wert unmittelbar vor der fallenden Flanke. Die beiden Freigabephasen dürfen sich nicht überlappen.',
        Circuit('D · MS','D',D.transition,0,'11 00 10 01 11 10','↓'), 'Eₘ = CLK, Eₛ = ¬CLK'),
})

group('control','Setzen und Rücksetzen',
      'Synchrone Steuersignale wirken an der aktiven Flanke. Asynchrone Eingänge können den gespeicherten Wert unabhängig vom Takt erzwingen. In den folgenden Beispielen sind die Steuersignale aktiv High.', {
    'sync_reset': Page('Synchroner Reset',
        'R = 1 hat an der steigenden Flanke Vorrang vor D. Zwischen den Flanken bleibt Q unverändert.',
        'Qₙ₊₁ = ¬R ∧ D','Ein Register speichert 1. Beim nächsten Takt setzt R den Ausgang trotz D = 1 auf 0.',
        'Schalte die Flanke ab und stelle Q auf 1. Der Reset wirkt erst beim nächsten aktiven Takt.',
        Circuit('D · R','RD',lambda r,d,q: (1-r)&d,1,'111 101 011 111 100 101')),
    'clear': Page('Asynchroner Reset (Clear)',
        'R = 1 erzwingt sofort Q = 0. Bei R = 0 gilt wieder die normale D-Funktion. F zeigt an, ob im Schritt eine steigende Flanke auftritt.',
        'Qₙ₊₁ = ¬R ∧ ((F ∧ D) ∨ (¬F ∧ Qₙ))','R löscht eine gespeicherte 1, obwohl keine Taktflanke auftritt.',
        'Nach dem Freigeben des Resets bleibt die 0 bis zur nächsten Übernahme erhalten.',
        Circuit('D · CLR','RD',lambda r,d,q: 0 if r else d,1,'011 001 101 110 000 101','↑','R')),
    'preset': Page('Asynchrones Setzen (Preset)',
        'S = 1 erzwingt Q = 1, unabhängig von D und Takt. Bei S = 0 übernimmt das Flip-Flop D nur an der steigenden Flanke.',
        'Qₙ₊₁ = S ∨ (F ∧ D) ∨ (¬F ∧ Qₙ)','Ein Startsignal setzt das Statusbit ohne Takt, obwohl D = 0 anliegt.',
        'Wird S wieder 0, löscht dies den Speicher nicht. Erst eine aktive Flanke kann die 0 von D übernehmen.',
        Circuit('D · PRE','SD',lambda s,d,q: 1 if s else d,0,'010 000 100 111 001 100','↑','S')),
    'preset_clear': Page('D-Flip-Flop mit Preset und Clear',
        'S setzt und R löscht unabhängig vom Takt. Ist keiner der beiden Eingänge aktiv, wirkt bei einer steigenden Flanke der Datenwert D.',
        'Qₙ₊₁ = S ∨ (¬R ∧ ((F ∧ D) ∨ (¬F ∧ Qₙ)))','R wirkt bei fehlender Taktflanke und D = 1. Der bisherige Wert 1 wird auf 0 zurückgesetzt.',
        'In diesem Modell ist S = R = 1 unzulässig. Reale Bausteine können eine andere Priorität vorgeben. Beim Freigeben sind die Zeitvorgaben des Bausteins einzuhalten.',
        Circuit('D · S/R','SRD',lambda s,r,d,q: None if s and r else (s or ((1-r)&d)),1,'0011 0001 1001 0010 0100 1000','↑','SR')),
})

group('conversion','Umwandlung von Flip-Flops',
      'Die Beschaltung der Eingänge bestimmt, welche Speicherfunktion ein Baustein nachbildet. Für die Gleichwertigkeit müssen alle gültigen Eingaben und beide Ausgangszustände dasselbe Ergebnis liefern.', {
    'jk_as_d': Page('JK als D-Flip-Flop',
        'J erhält die Daten, K deren Gegenwert. Damit wird bei jeder aktiven Flanke entweder gesetzt oder gelöscht.',
        'Qₙ₊₁ = D','Bei D = 1 werden J = 1 und K = 0. Das JK-Flip-Flop speichert eine 1.',
        'Die Kombinationen Halten und Kippen werden bei dieser Beschaltung nie angefordert.',
        Circuit('JK → D','D',lambda d,q: JK.transition(d,1-d,q),0,'11 11 10 01 11 10'), 'J = D, K = ¬D'),
    'jk_as_t': Page('JK als T-Flip-Flop',
        'Das Signal T steuert beide Eingänge gemeinsam. Eine 0 hält den Zustand, eine 1 invertiert ihn an der Flanke.',
        'Qₙ₊₁ = T ⊕ Qₙ','Bei T = 1 liegen J und K auf 1. Das gespeicherte Bit wechselt von 1 auf 0.',
        'Bleibt T dauerhaft aktiv, arbeitet das JK-Flip-Flop als Frequenzteiler.',
        Circuit('JK → T','T',lambda t,q: JK.transition(t,t,q),1,'11 10 11 01 11 10'), 'J = K = T'),
    'd_as_t': Page('D als T-Flip-Flop',
        'Ein XOR vor dem Dateneingang verknüpft den bisherigen Ausgang Q mit der Umschaltanforderung T.',
        'Qₙ₊₁ = T ⊕ Qₙ','T ist aktiv und Q ist 0. Das XOR liefert D = 1, das an der Flanke übernommen wird.',
        'Bei T = 0 führt das XOR den alten Zustand unverändert zurück.',
        Circuit('D → T','T',lambda t,q: D.transition(t^q,q),0,'11 10 11 11 10 11'), 'D = T ⊕ Qₙ'),
    'd_as_jk': Page('D als JK-Flip-Flop',
        'Die kombinatorische Eingangsschaltung berechnet aus J, K und Q den gewünschten Folgezustand und legt ihn an D.',
        'Qₙ₊₁ = '+JK.equation,'J = K = 1 fordert einen Wechsel an. Aus dem alten Zustand 1 entsteht D = 0.',
        'War Q zuvor 0, entscheidet J. War Q zuvor 1, entscheidet der invertierte K-Eingang.',
        Circuit('D → JK','JK',lambda j,k,q: D.transition((j&(1-q))|((1-k)&q),q),1,'111 110 100 101 111 111'), 'D = '+JK.equation),
})

group('applications','Anwendungen',
      'Ein gespeichertes Bit kann einen Takt teilen, einen Fehler merken oder Informationen aus mehreren Takten zusammenfassen. Dazu wird der bisherige Zustand in die Berechnung des nächsten einbezogen.', {
    'divider': Page('Frequenzteiler durch zwei',
        'Der invertierte Ausgang eines D-Flip-Flops ist mit D verbunden. Zwei aktive Flanken ergeben eine vollständige Periode des Ausgangssignals.',
        'Qₙ₊₁ = ¬Qₙ','Ein Eingangstakt von 8 Hz erzeugt 4 Hz am Ausgang. Die erste steigende Flanke wechselt von 0 auf 1.',
        'Die Teilung gilt für einen regelmäßigen Takt. Jeder Schritt mit F = 1 steht für eine neue steigende Flanke.',
        Circuit('D · ÷2','',lambda q: 1-q,0,'1 1 1 1 1 1'), 'D = ¬Qₙ, f_out = f_in / 2'),
    'toggle': Page('Umschalter mit Tastimpuls',
        'Ein entprellter Tastendruck erzeugt einen einzelnen synchronen Impuls P. Jeder Impuls kehrt den Zustand der Anzeige um.',
        'Qₙ₊₁ = P ⊕ Qₙ','Die Anzeige ist aus. Der erste Impuls schaltet sie ein, der zweite wieder aus.',
        'P muss pro Betätigung genau eine aktive Flanke erfassen. Bleibt P über mehrere Flanken 1, kippt der Ausgang mehrfach.',
        Circuit('T · LED','P',T.transition,0,'11 10 10 11 10 11'),'T = P'),
    'alarm': Page('Fehlerspeicher mit Quittierung',
        'Ein Fehler A setzt bei der nächsten Flanke das Alarmbit. Eine Quittierung R löscht es nur dann, wenn der Fehler nicht mehr anliegt.',
        'Qₙ₊₁ = A ∨ (Qₙ ∧ ¬R)','Ein neuer Fehler und die Quittierung treffen gleichzeitig ein. Der Fehler hat Vorrang und die Anzeige bleibt aktiv.',
        'Die feste Priorität unterscheidet diese Schaltung vom RS-Flip-Flop mit verbotener Doppelaktivierung.',
        Circuit('Alarm','AR',lambda a,r,q: a|(q&(1-r)),1,'111 100 101 110 100 101')),
    'parity': Page('Serielle Paritätsprüfung',
        'Bei jeder Flanke wird das Datenbit D mit dem bisherigen Paritätsbit verknüpft. Ausgehend von 0 bedeutet Q = 1 eine ungerade Anzahl gelesener Einsen.',
        'Qₙ₊₁ = D ⊕ Qₙ','Die Folge 1, 0, 1, 1 enthält drei Einsen. Nach dem vierten Takt steht Q auf 1.',
        'Zum Beginn eines neuen Datenworts muss der Paritätsspeicher auf 0 gesetzt werden.',
        Circuit('Parität','D',lambda d,q: d^q,0,'11 10 11 11')),
})

group('timing','Zeitbedingungen',
      'Ein reales Flip-Flop braucht stabile Daten rund um die aktive Flanke. Die Verzögerung bis zum Ausgang und die Laufzeit der nachfolgenden Logik begrenzen die Taktfrequenz.', {
    'setup': Page('Vorbereitungszeit (Setup-Zeit)',
        'Die Daten müssen mindestens die Setup-Zeit vor der aktiven Taktflanke stabil anliegen. t_D ist die letzte Datenänderung vor der Flanke t_C.',
        't_C − t_D ≥ t_setup','Die Daten sind ab 17 ns stabil. Die Flanke kommt bei 20 ns. Gefordert sind mindestens 2 ns.',
        'Die Reserve beträgt 1 ns. Bei einer Verletzung ist der übernommene Wert nicht garantiert.',
        calculation='20 ns − 17 ns = 3 ns ≥ 2 ns'),
    'hold': Page('Haltezeit (Hold-Zeit)',
        'Nach der aktiven Flanke bei t_C müssen die Daten noch mindestens für die Hold-Zeit stabil bleiben. t_D ist hier die nächste Datenänderung.',
        't_D − t_C ≥ t_hold','Die Taktflanke liegt bei 20 ns. Die Daten wechseln bereits bei 21 ns, obwohl 2 ns gefordert sind.',
        'Die Haltezeit wird um 1 ns unterschritten. Eine längere Taktperiode allein behebt diese Verletzung an derselben Flanke nicht.',
        calculation='21 ns − 20 ns = 1 ns < 2 ns'),
    'clock_q': Page('Verzögerung vom Takt zum Ausgang',
        'Die Clock-to-Q-Zeit ist die Zeit zwischen der wirksamen Taktflanke bei t_C und der zugehörigen Ausgangsänderung bei t_Q. Beide Zeitpunkte beziehen sich auf definierte Messpegel.',
        't_CQ = t_Q − t_C','Die steigende Flanke liegt bei 10 ns. Der Ausgang wechselt bei 13 ns.',
        'Für die langsamste zulässige Datenübertragung zählt die maximale Verzögerung, für den frühesten Datenwechsel die minimale.',
        calculation='t_CQ = 13 ns − 10 ns = 3 ns'),
    'fmax': Page('Maximale Taktfrequenz',
        'Zwischen zwei gleich getakteten Registern muss eine Periode für die maximale Clock-to-Q-Zeit, die maximale Logiklaufzeit und die Setup-Zeit ausreichen.',
        'T_min = t_CQ,max + t_Logik,max + t_setup','Für Ausgang, Logik und Setup sind 3 ns, 5 ns und 2 ns angesetzt. Zusammen ergeben sie 10 ns.',
        'Die Rechnung vernachlässigt Taktversatz und Jitter. Eine separate Prüfung der Haltezeit bleibt erforderlich.',
        extra='f_max = 1 / T_min',calculation='f_max = 1 / (3 ns + 5 ns + 2 ns) = 100 MHz'),
})


def ff_overview_html(dark, web=True):
    guide = [(PAGES[g].name, ', '.join(PAGES[k].name for k in children))
             for g, children in BRANCHES.items()]
    return flipflops_html(dark, web, catalog=guide)


_SYMBOLS = {
    'Qₙ₊₁': 'Q_{n+1}', 'Qₙ': 'Q_n', 'Eₘ': 'E_m', 'Eₛ': 'E_s', 'CLK': r'\mathrm{CLK}',
    '∧': r'\land ', '∨': r'\lor ', '¬': r'\neg ', '⊕': r'\oplus ', '≥': r'\geq ',
    '−': '-', ' ns': r'\,\mathrm{ns}', ' MHz': r'\,\mathrm{MHz}', ', ': r',\quad ',
}
for _symbol in ('t_D','t_C','t_Q','t_CQ','t_setup','t_hold','t_CQ,max','t_Logik,max',
                'f_out','f_in','T_min','f_max'):
    _prefix, _suffix = _symbol.split('_')
    _SYMBOLS[_symbol] = _prefix + r'_{\mathrm{' + _suffix + '}}'
_TOKEN = re.compile('|'.join(map(re.escape,sorted(_SYMBOLS,key=len,reverse=True))))


def tex(line):
    source = _TOKEN.sub(lambda m: _SYMBOLS[m[0]],line)
    if ' / ' in source:
        pieces = source.split(' = ')
        for i, piece in enumerate(pieces):
            if ' / ' in piece:
                num, den = piece.split(' / ')
                if den.startswith('(') and den.endswith(')'):
                    den = den[1:-1]
                pieces[i] = r'\frac{' + num + '}{' + den + '}'
        source = ' = '.join(pieces)
    return source


def _svg(title, width, height, ink, parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}"><title>{escape(title)}</title>'
            f'<g font-family="DejaVu Sans,Arial,sans-serif" font-size="15" text-anchor="middle" fill="{ink}">'
            + ''.join(parts)+'</g></svg>')


def _colors(dark):
    return ('#f7eedc','#edcc8f','#516273') if dark else ('#292017','#784b1d','#b9aa94')


def symbol(c,dark):
    ink,accent,_ = _colors(dark)
    code = c.start
    before,after = code[-1],c.advance(code)
    parts = [f'<rect x="101" y="12" width="130" height="154" fill="none" stroke="{ink}" stroke-width="2"/>',
             f'<text x="166" y="34" font-weight="bold">{escape(c.label)}</text>']
    def path(d):
        parts.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="2"/>')

    for i,name in enumerate(c.names[:-1]):
        y = 55+i*30
        low = c.label=='RS · NAND' or (name=='F' and c.edge=='↓')
        path(f'M67 {y} H{91 if low else 101}')
        if low:
            parts.append(f'<circle cx="96" cy="{y}" r="5" stroke="{ink}" stroke-width="2" fill="none"/>')
        if name=='F':
            path(f'M101 {y-8} l11 8 -11 8')
        text = 'CLK' if name=='F' else name
        parts.append(f'<text x="132" y="{y+5}">{text}</text>')
        parts.append(f'<text x="35" y="{y+5}" data-signal="{name}">{name}={code[i]}</text>')
    parts.append(f'<text x="202" y="97">Q</text>')
    path('M231 92 H263')
    parts.append(f'<text x="309" y="67">Qₙ → Qₙ₊₁</text>'
                 f'<text x="309" y="99" fill="{accent}" font-weight="bold" data-signal="Q">{before} → {after}</text>')
    return _svg('Zustandswechsel · '+c.label,362,178,ink,parts)


def waveform(c,dark):
    """Diskrete Abtastwerte nach jedem Schritt, keine maßstäblichen Laufzeiten."""
    ink,accent,line = _colors(dark)
    seq = c.sequence
    columns = len(seq)
    step = 65
    height = 37*len(c.names)+38
    parts = []
    for i in range(columns+1):
        x = 65+i*step
        parts.append(f'<path d="M{x} 25 V{height-5}" stroke="{line}" stroke-dasharray="3 4"/>')
        if i<columns:
            parts.append(f'<text x="{x+32}" y="17">{i+1}</text>')
    for i,name in enumerate(c.names):
        y = 32+i*37
        color = accent if name=='Q' else ink
        parts.append(f'<text x="32" y="{y+15}">{name}</text>')
        path = ''
        for j,(code,after) in enumerate(seq):
            value = after if name=='Q' else int(code[i])
            x = 65+j*step
            level = y+20*(1-value)
            path += (f'M{x} {level}' if not j else f' V{level}') + f' h{step}'
            parts.append(f'<text x="{x+32}" y="{y+15}" fill="{color}" font-size="13">{value}</text>')
        parts.append(f'<path d="{path}" stroke="{color}" stroke-width="2.5" fill="none"/>')
    return _svg('Beispielfolge · '+c.label,75+columns*step,height,ink,parts)


def _picture(svg, web):
    if web:
        return '<div class="scroll mathjax_ignore" align="center">'+svg+'</div>'
    data = b64encode(svg.encode()).decode('ascii')
    return f'<div align="center"><img src="data:image/svg+xml;base64,{data}" alt="Signalwerte des Beispiels"></div>'


def _experiment(c,web,dark):
    parts = ['<h2>Zustandswechsel</h2>']
    if web:
        parts.append(f'<section class="mathjax_ignore" id="logic-demo" data-start="{c.start}" '
                     f'data-names="{c.names}" hidden><p>Wähle die Eingänge. Mit „Schritt ausführen“ '
                     'wird der nächste Wert gespeichert. Ein Klick auf Q setzt einen neuen Startwert.</p>'
                     '<div class="switches"></div><output aria-live="polite"></output>'
                     '<div class="switches"><button type="button" id="ff-step">Schritt ausführen</button>'
                     '<button id="logic-reset" type="button">Beispiel zurücksetzen</button></div>'
                     '<p id="ff-history"></p></section>')
    parts.append(_picture(symbol(c,dark),web))
    if web:
        parts.append('<p>Der Verlauf zeigt die letzten zwölf gespeicherten Werte. '
                     'Die Beispielfolge darüber bleibt zum Vergleich stehen.</p>')
    parts.append('<h2>Zustandstabelle</h2><div class="scroll"><table id="truth" cellspacing="0" cellpadding="5"><thead><tr>')
    parts.extend(f'<th scope="col">{name}</th>' for name in (*c.names[:-1], 'Qₙ', 'Qₙ₊₁'))
    parts.append('</tr></thead><tbody>')
    for code,result in c.rows:
        mark = ' class="selected" aria-current="true"' if code==c.start else ''
        cells = ''.join(f'<td>{x}</td>' for x in code)
        value = result if result is not None else 'verboten'
        parts.append(f'<tr data-input="{code}"{mark}>{cells}<td>{value}</td></tr>')
    parts.append('</tbody></table></div>')
    return ''.join(parts)


def ff_body(key,mathjax=False,dark=False):
    p = PAGES[key]
    c = p.circuit
    def description(text):
        safe = escape(text)
        if not mathjax:
            return safe
        return re.sub(r'\bt_[DCQ]\b',lambda m: r'\('+tex(m[0])+r'\)',safe)

    parts = ['<h2>Definition</h2><p>'+description(p.meaning)+'</p>']
    formulas = []

    def formula(line):
        source = tex(line)
        return r'\['+escape(source)+r'\]' if mathjax else escape(line)

    def equation(line):
        formulas.append(tex(line))
        parts.append('<div class="equation" align="center">'+formula(line)+'</div>')

    if key in BRANCHES:
        parts.append('<h2>Unterknoten im Vergleich</h2><div class="scroll"><table cellspacing="0" cellpadding="6">'
                     '<tr><th>Thema</th><th>Formel</th></tr>')
        for child in BRANCHES[key]:
            item = PAGES[child]
            parts.append('<tr><td>'+escape(item.name)+'</td><td>'+formula(item.rule)+'</td></tr>')
        first = PAGES[BRANCHES[key][0]]
        parts.append('</table></div><h2>'+escape(first.name)+'</h2><p>'+description(first.meaning)+'</p>')
    parts.append('<h2>Mathematische Formel</h2>')
    if c:
        parts.append('<p>Qₙ bezeichnet den bisherigen Wert, Qₙ₊₁ den Folgezustand.</p>')
        if c.edge:
            direction = 'steigende Flanke (0 → 1)' if c.edge=='↑' else 'fallende Flanke (1 → 0)'
            parts.append(f'<p>F = 1 bedeutet eine {direction}. F = 0 bedeutet keine aktive Flanke.</p>')
            if not c.asynchronous:
                parts.append('<p>Die Zustandsgleichung gilt für F = 1. Bei F = 0 bleibt der Zustand erhalten.</p>')
        else:
            parts.append('<p>Jeder Schritt wertet die aktuellen Eingangspegel aus.</p>')
    if p.extra:
        equation(p.extra)
    equation(p.rule)
    parts.append('<h2>Beispiel</h2><p>'+escape(p.context)+'</p>')
    if c:
        equation(', '.join(('Qₙ' if k=='Q' else k)+' = '+v for k,v in zip(c.names,c.start)))
    equation(p.example)
    parts.append('<p class="note">'+escape(p.note)+'</p>')
    if c:
        parts.append('<h2>Beispielfolge</h2><p>Startwert Q = '+str(c.initial)+'. Jede Spalte zeigt '
                     'die Eingaben und den gespeicherten Wert Q nach dem jeweiligen Schritt.</p>')
        parts.append(_picture(waveform(c,dark),mathjax))
        parts.append(_experiment(c,mathjax,dark))
    if mathjax:
        parts.append('<details><summary>TeX für MathJax anzeigen</summary>')
        parts.extend('<pre><code>'+escape(line)+'</code></pre>' for line in formulas)
        parts.append('</details>')
    return ''.join(parts)


def ff_html(key,dark,web=True):
    p = PAGES[key]
    return lesson_html(p.name, bool(p.circuit), lambda use_tex: ff_body(key,use_tex,dark),
                       dark, web, demo='ff_examples.js')

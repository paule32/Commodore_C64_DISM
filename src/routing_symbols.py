"""Gemeinsames Schaltzeichen für Multiplexer und Demultiplexer."""
from html import escape


def symbol_height(count):
    return max(156, 80 + 18 * (count - 1))


def routing_svg(title, data, address, enable, dark, *, demux=False):
    """Trapezsymbol mit den Beispielwerten und hervorgehobenem Datenweg."""
    ink, signal = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')
    h = symbol_height(len(data))
    word_width = len(data[0])
    select_width = (len(data) - 1).bit_length()
    single, multiple = ('D', 'Y') if demux else ('Y', 'D')
    # Nur die Linien spiegeln. Die Schrift bleibt von links nach rechts lesbar.
    transform = ' transform="translate(220 0) scale(-1 1)"' if demux else ''
    left, right, top, bottom = 84, 150, 21, h - 36
    mid = (top + bottom) // 2

    def wire(path, active=False):
        return (f'<path{transform} d="{path}" fill="none" stroke="{signal if active else ink}" '
                f'stroke-width="{2.5 if active else 1.6}"/>')

    def label(x, y, value, active=False, size=13):
        if demux:
            x = 220 - x
        return (f'<text x="{x}" y="{y}" fill="{signal if active else ink}" font-size="{size}" '
                f'font-weight="{"bold" if active else "normal"}">{escape(value)}</text>')

    def bus(x, y):
        return wire(f'M{x-3} {y-5} l6 10' if demux else f'M{x-3} {y+5} l6 -10') + label(x+7, y-5, str(word_width), size=11)

    parts = [wire(f'M{left} {top} L{right} {top+15} V{bottom-15} L{left} {bottom} Z'),
             label(103, 14, 'DEMUX' if demux else 'MUX')]
    for index, value in enumerate(data):
        y = top + 11 + round(index * (bottom - top - 22) / (len(data) - 1))
        active = index == address
        if word_width > 1:
            parts.extend((label(30, y-3, f'{multiple}{index}', active), label(30, y+12, value, active)))
        else:
            parts.append(label(30, y+4, f'{multiple}{index}={value}', active))
        parts.append(wire(f'M59 {y} H{left}', active))
        if active:
            parts.append(wire(f'M{left} {y} H96 L139 {mid} H172', True))
        if word_width > 1:
            parts.append(bus(69, y))
    if word_width > 1:
        parts.extend((bus(159, mid), label(196, mid-3, single, True),
                      label(196, mid+12, data[address], True)))
    else:
        parts.append(label(195, mid+4, single + '=' + data[address], True))
    # Die Auswahlleitungen sind bei mehreren Bits als Bus zusammengefasst.
    parts.append(wire(f'M106 {bottom-5} V{h-16}'))
    if select_width > 1:
        parts.extend((wire(f'M101 {h-21} l10 -6'), label(119, h-20, str(select_width), size=11)))
    parts.append(label(106, h-3, f'S={address:0{select_width}b}'))
    if enable:
        parts.extend((wire('M132 32 V10 H146'), label(169, 14, 'EN=1')))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="{h}" viewBox="0 0 220 {h}">'
            f'<title>{escape(title)}</title><g font-family="DejaVu Sans, Arial, sans-serif" '
            f'text-anchor="middle">{"".join(parts)}</g></svg>')

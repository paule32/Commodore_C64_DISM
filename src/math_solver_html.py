"""Qt-independent rendering of the solver's structured calculation report."""
from html import escape
from agent_0002_mathjax import mathjax_head, WEB_SCROLLBAR_CSS


def message_report(title, text, status='info'):
    return {'title': title, 'status': status,
            'steps': [{'title': '', 'text': text, 'tex': [], 'plain': []}]}


def report_html(report, dark=True, web=True, copy_token="preview"):
    scripts = mathjax_head() if web else ''
    bg, fg, accent, panel = (('#151e2b','#f7eedc','#edcc8f','#1d293b') if dark else
                             ('#f8f6f1','#292017','#784b1d','#efe4d0'))
    title=escape(str(report.get('title','Solver')))
    sections=[]
    for number, step in enumerate(report.get('steps',[]), 1):
        heading=str(step.get('title',''))
        content='<h2>'+str(number)+'. '+escape(heading)+'</h2>' if heading else ''
        content+='<p>'+escape(str(step.get('text','')))+'</p>'
        content+='<div class="formula-group" id="solver-formulas-'+str(number-1)+'">'
        for formula_index,tex in enumerate(step.get('tex',[])):
            plains=step.get('plain',[])
            plain=plains[formula_index] if formula_index<len(plains) else tex
            if scripts:
                content+='<div class="equation">'+r'\['+escape(tex)+r'\]'+'</div>'
            else:
                content+='<pre>'+escape(plain)+'</pre>'
        content+='</div><div class="copy-actions" aria-label="Formeln dieses Schritts kopieren">'
        for kind,label in (('png','Bild'),('unicode','Unicode'),('mathjax','MathJAX')):
            if step.get('tex'):
                url='solver-copy://copy/'+str(copy_token)+'/'+str(number-1)+'/'+kind
                content+='<a role="button" class="copy-button" data-copy-kind="'+kind+'" href="'+escape(url,quote=True)+'">'+label+'</a>&nbsp;'
            else:
                content+='<span class="copy-button disabled" aria-disabled="true" title="Dieser Schritt enthält keine Formel.">'+label+'</span>&nbsp;'
        content+='</div>'
        sections.append('<section>'+content+'</section>')
    fallback = '<p>Textansicht: QtWebEngine oder lokale MathJax-Dateien sind nicht verfügbar.</p>' if not scripts else ''
    return ('<!doctype html><html lang="de"><head><meta charset="utf-8">'
            '<title>'+title+'</title>'+scripts+'<style>'
            'html,body{background:'+bg+';color:'+fg+';}'
            'body{margin:18px;font:10pt/1.5 "Segoe UI",Arial,sans-serif;}'
            'main{max-width:1000px;margin:auto;}h1{font-size:18pt;}h2{font-size:12pt;color:'+accent+';}'
            'p{white-space:pre-wrap;overflow-wrap:anywhere;}'
            '.equation,pre{background:'+panel+';padding:10px;overflow-x:auto;}'
            '.equation,pre{font-size:11pt;} .equation mjx-container{font-size:11pt!important;}'
            '.copy-actions{display:flex;flex-direction:row;gap:6px;align-items:center;margin-top:8px;white-space:nowrap;}'
            '.copy-button{display:inline-block;padding:4px 12px;border:1px solid '+accent+';border-radius:3px;'
            'background:'+panel+';color:'+fg+';text-decoration:none;font:10pt "Segoe UI",Arial,sans-serif;}'
            '.copy-button:focus,.copy-button:hover{outline:2px solid '+accent+';outline-offset:1px;}'
            '.copy-button.disabled{opacity:.5;}'
            'pre{white-space:pre-wrap;}section{margin-bottom:20px;}'
            + (WEB_SCROLLBAR_CSS if web else '')+'</style></head><body><main><h1>'+title+'</h1>'+fallback+
            ''.join(sections)+'</main></body></html>')

"""Bounded, non-evaluating TeX to readable Unicode approximation for copying."""
import re

SYMBOLS=dict(zip(
    'alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi omicron pi varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega'.split(),
    'α β γ δ ε ε ζ η θ ϑ ι κ λ μ ν ξ ο π ϖ ρ ϱ σ ς τ υ ϕ φ χ ψ ω'.split()))
SYMBOLS.update(dict(zip('Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega'.split(),'Γ Δ Θ Λ Ξ Π Σ Υ Φ Ψ Ω'.split())))
SYMBOLS.update({'cdot':'·','times':'×','div':'÷','le':'≤','leq':'≤','ge':'≥','geq':'≥',
 'ne':'≠','neq':'≠','equiv':'≡','approx':'≈','sim':'∼','to':'→','rightarrow':'→','Rightarrow':'⇒',
 'leftarrow':'←','Leftarrow':'⇐','leftrightarrow':'↔','Leftrightarrow':'⇔','mapsto':'↦',
 'in':'∈','notin':'∉','subset':'⊂','subseteq':'⊆','supset':'⊃','supseteq':'⊇','cup':'∪','cap':'∩',
 'land':'∧','wedge':'∧','lor':'∨','vee':'∨','neg':'¬','forall':'∀','exists':'∃','infty':'∞',
 'emptyset':'∅','varnothing':'∅','partial':'∂','nabla':'∇','sum':'∑','prod':'∏','int':'∫',
 'iint':'∬','oint':'∮','pm':'±','mp':'∓','ldots':'…','cdots':'⋯','dots':'…','vdots':'⋮','ddots':'⋱',
 'lvert':'|','rvert':'|','vert':'|','mid':' | ','lVert':'‖','rVert':'‖','Vert':'‖',
 'langle':'⟨','rangle':'⟩','lfloor':'⌊','rfloor':'⌋','lceil':'⌈','rceil':'⌉',
 'top':'⊤','bot':'⊥','perp':'⊥','circ':'∘','degree':'°','ell':'ℓ','hbar':'ℏ',
 'det':'det','sin':'sin','cos':'cos','tan':'tan','exp':'exp','log':'log','ln':'ln','lim':'lim',
 'min':'min','max':'max','Re':'Re','Im':'Im'})
SUPER=dict(zip('0123456789+-=()in','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁱⁿ'))
SUB=dict(zip('0123456789+-=()aehijklmnoprstuvx','₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ'))
FRACTIONS={'1/2':'½','1/3':'⅓','2/3':'⅔','1/4':'¼','3/4':'¾','1/5':'⅕','2/5':'⅖','3/5':'⅗','4/5':'⅘',
 '1/6':'⅙','5/6':'⅚','1/8':'⅛','3/8':'⅜','5/8':'⅝','7/8':'⅞'}


def tex_to_unicode(tex):
    text=str(tex)
    if len(text)>170000:raise ValueError('Formel zu groß.')
    text=re.sub(r'\\begin\{(?:[pbBvV]?matrix|array|aligned|cases)\}(?:\{[lcr|]+\})?', '[',text)
    text=re.sub(r'\\end\{(?:[pbBvV]?matrix|array|aligned|cases)\}', ']',text)
    text=text.replace(r'\[','').replace(r'\]','').replace(r'\(','').replace(r'\)','')
    i=0
    def group(depth):
        nonlocal i
        if depth>64:raise ValueError('Formel zu tief verschachtelt.')
        if i<len(text) and text[i]=='{':
            i+=1;value=parse(depth+1,True)
            if i<len(text) and text[i]=='}':i+=1
            return value
        if i<len(text) and text[i]=='\\':return command(depth+1)
        if i<len(text):value=text[i];i+=1;return value
        return ''
    def command(depth):
        nonlocal i
        i+=1
        if i>=len(text):return ''
        if text[i]=='\\':i+=1;return '\n'
        if not text[i].isalpha():
            c=text[i];i+=1
            return ' ' if c in ',;: !' else c
        start=i
        while i<len(text) and text[i].isalpha():i+=1
        name=text[start:i]
        while i<len(text) and text[i]==' ':i+=1
        if name in ('left','right','big','Big','bigg','Bigg','limits','nolimits','displaystyle','textstyle'):
            if i<len(text) and text[i]=='.':i+=1
            return ''
        if name in ('frac','dfrac','tfrac'):
            a=group(depth);b=group(depth)
            return FRACTIONS.get(a+'/'+b,'('+a+')/('+b+')')
        if name=='sqrt':
            order=''
            if i<len(text) and text[i]=='[':
                end=text.find(']',i+1)
                if end>=0:order=text[i+1:end];i=end+1
            value=group(depth)
            return (''.join(SUPER.get(c,c) for c in order) if order else '')+'√('+value+')'
        if name in ('mathrm','mathbf','mathit','mathsf','mathtt','operatorname','text','textrm','mathcal','mathbb'):
            value=group(depth)
            return {'R':'ℝ','C':'ℂ','N':'ℕ','Z':'ℤ','Q':'ℚ','P':'ℙ'}.get(value,value) if name=='mathbb' else value
        if name in ('overline','bar'):return ''.join(c+'\u0305' for c in group(depth))
        if name in ('hat','widehat'):return ''.join(c+'\u0302' for c in group(depth))
        if name in ('vec','overrightarrow'):return group(depth)+'⃗'
        if name in ('quad','qquad','enspace'):return ' '
        return SYMBOLS.get(name,name)
    def parse(depth,stop=False):
        nonlocal i
        result=[]
        while i<len(text) and not (stop and text[i]=='}'):
            c=text[i]
            if c=='\\':result.append(command(depth))
            elif c=='{':result.append(group(depth))
            elif c in '^_':
                i+=1;value=group(depth);table=SUPER if c=='^' else SUB
                result.append(''.join(table[v] for v in value) if value and all(v in table for v in value) else c+'('+value+')')
            else:
                i+=1;result.append(' ' if c=='&' else '−' if c=='-' else c)
        return ''.join(result)
    return re.sub(r'[ \t]+',' ',parse(0)).strip()


def step_formula_text(step,kind):
    tex=step.get('tex',[])
    if not isinstance(tex,(list,tuple)):return ''
    values=[str(value) for value in tex if str(value).strip()]
    if kind=='mathjax':return '\n\n'.join(r'\['+value+r'\]' for value in values)
    return '\n'.join(tex_to_unicode(value) for value in values)

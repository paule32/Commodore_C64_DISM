"""Single calculation in a disposable process; JSON files also work in windowed EXEs."""
import json
from pathlib import Path
import sys

WORKER_FLAG = '--d64-math-solver-worker'


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == [WORKER_FLAG]:
        args.pop(0)
    if len(args)!=2:
        return 2
    request_path,result_path=map(Path,args)
    try:
        # Unix test/dev hosts: additional process memory cap. Windows is bounded
        # by input limits and the GUI's hard process deadline/cancellation.
        try:
            import resource
            resource.setrlimit(resource.RLIMIT_AS,(768*1024*1024,768*1024*1024))
        except (ImportError,ValueError,OSError):
            pass
        if request_path.stat().st_size>32768:
            raise ValueError('request too large')
        request=json.loads(request_path.read_text(encoding='utf-8'))
        from math_solver_engine import solve_task
        result=solve_task(request['text'],request['mode'],request['variable'],request['domain'],order=request.get('order',1),lower=request.get('lower'),upper=request.get('upper'),dependent=request.get('dependent','y'),initial=request.get('initial',''),coordinate_depth=request.get('coordinate_depth',4),coordinate_budget=request.get('coordinate_budget',96))
    except ImportError:
        result={'title':'Solver', 'status':'error','steps':[{'title':'SymPy fehlt','text':
                'Bitte die Solver-Abhängigkeit installieren: python -m pip install -r requirements_solver.txt',
                'tex':[],'plain':[]}]}
    except Exception:
        result={'title':'Solver','status':'error','steps':[{'title':'Berechnung fehlgeschlagen',
                'text':'Die Anfrage konnte nicht verarbeitet werden. Bitte Eingabe und Installation prüfen.',
                'tex':[],'plain':[]}]}
    data=json.dumps(result,ensure_ascii=True)
    if len(data)>600000:
        data=json.dumps({'title':'Solver','status':'unsolved','steps':[{'title':'Ergebnis zu umfangreich',
                         'text':'Bitte die Aufgabe vereinfachen.','tex':[],'plain':[]}]})
    result_path.write_text(data,encoding='utf-8')
    return 0


if __name__=='__main__':
    raise SystemExit(main())

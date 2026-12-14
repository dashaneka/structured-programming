import sys, io, contextlib, json, traceback, linecache, ast
import numpy as np

class Output(io.StringIO):
    def write(self, text):
        if self.tell()+len(text)>32000:
            raise ValueError("Output too long. Print a smaller slice.")
        return super().write(text)

def execute(data):
    out = Output()
    ns = {'__name__':'__main__'}
    result = dict(arrays=[], error='', version=np.__version__)
    src = data['code']
    linecache.cache['main.py'] = (len(src),None,src.splitlines(True),'main.py')
    original = sys.stdin
    try:
        sys.stdin = io.StringIO(data.get('stdin',''))
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            tree = ast.parse(src,'main.py')
            last = tree.body.pop() if tree.body and isinstance(tree.body[-1],ast.Expr) else None
            exec(compile(tree,'main.py','exec'),ns)
            if last:
                val = eval(compile(ast.Expression(last.value),'main.py','eval'),ns)
                if val is not None:
                    print(val)
                    if isinstance(val,np.ndarray) and not any(v is val for v in ns.values()):
                        ns['_'] = val
            for name,a in reversed(list(ns.items())):
                if isinstance(a,np.ndarray) and 1<=a.ndim<=2 and len(result['arrays'])<12:
                    view = a[None,:] if a.ndim==1 else a
                    cells = [[str(x)[:24] for x in row] for row in view[:12,:12]]
                    result['arrays'].append(dict(name=name[:80],shape=list(a.shape),dtype=str(a.dtype)[:40],cells=cells))
    except BaseException as e:
        tb=None if isinstance(e,SyntaxError) else e.__traceback__.tb_next
        result['error']=''.join(traceback.format_exception(type(e),e,tb,limit=6))[-4000:]
    finally:
        sys.stdin=original
    result['output']=out.getvalue()
    return result

if __name__=='__main__':
    print(json.dumps(execute(json.load(sys.stdin))))

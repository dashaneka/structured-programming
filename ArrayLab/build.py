from pathlib import Path
import json,runner
s=Path('page.html').read_text()
demo=runner.execute({'code':s.split("'Reshape':`")[1].split('`')[0]})
demo.pop('version')
Path('ArrayLab.html').write_text(s.replace('/*PRISM*/',Path('prism.js').read_text()).replace('/*DEMO*/',json.dumps(demo)).replace('/*RUNNER*/',json.dumps(Path('runner.py').read_text().split("if __name__==")[0])))

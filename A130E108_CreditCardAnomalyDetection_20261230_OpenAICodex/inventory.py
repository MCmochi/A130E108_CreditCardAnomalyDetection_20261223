import sys,sysconfig,shutil,platform,importlib.metadata as md
from pathlib import Path
def report():
    scripts=Path(sysconfig.get_path('scripts'))
    items={}
    for d in md.distributions():
        name=d.metadata['Name']
        if not name or name.lower() in items: continue
        exe=[]
        for ep in d.entry_points:
            if ep.group not in ('console_scripts','gui_scripts'): continue
            path=scripts/(ep.name+('.exe' if sys.platform=='win32' else ''))
            exe.append(str(path) if path.exists() else shutil.which(ep.name) or ep.name+'（找不到）')
        items[name.lower()]=(name,d.version,str(d.locate_file('')),', '.join(exe) or '無獨立入口')
    lines=['# Python 套件盤點','',platform.platform(),'',f'Python {platform.python_version()}，共 {len(items)} 個可見套件。','',f'執行檔 `{sys.executable}`', '',f'指令目錄 `{scripts}`','','套件位置為安裝根目錄。無獨立入口者由 Python 載入。只列出目前直譯器可見的環境。','','|套件|版本|安裝目錄|指令執行檔|','|---|---|---|---|']
    for k in sorted(items): lines.append('| '+' | '.join(items[k])+' |')
    return '\n'.join(lines)+'\n'
if __name__=='__main__':
    out=Path(sys.argv[1] if len(sys.argv)>1 else 'MyPythonPackages.md')
    out.write_text(report(),encoding='utf-8')
    print(out.resolve())

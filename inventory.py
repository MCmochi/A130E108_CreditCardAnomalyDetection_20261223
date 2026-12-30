"""Inventory the current Python without importing installed packages."""
import importlib.metadata as md
import platform,sys,sysconfig,shutil
from pathlib import Path
def report():
    scripts=Path(sysconfig.get_path('scripts'))
    items={}
    for d in md.distributions():
        name=d.metadata['Name']
        if not name or name.lower() in items:continue
        root=Path(d.locate_file(''))
        locations=set()
        for path in d.files or []:
            top=path.parts[0]
            if top.startswith('.') or top.endswith(('.dist-info','.egg-info','.data')) or top=='__pycache__':continue
            p=root/top
            if p.is_dir() or (p.is_file() and p.suffix in ('.py','.pyd','.so')):locations.add(str(p))
        entries=[]
        for ep in d.entry_points:
            if ep.group not in ('console_scripts','gui_scripts'):continue
            script=ep.name+('.exe' if sys.platform=='win32' else '')
            if Path(script).name!=script:continue
            options=[scripts/script]+[Path(d.locate_file(f)).resolve() for f in d.files or [] if f.name==script]
            exe=next((str(p) for p in options if p.is_file()),None) or shutil.which(ep.name)
            entries.append(exe or ep.name+'（未找到入口）')
        items[name.lower()]=[name,d.version,'<br>'.join(sorted(locations)) or str(root),'<br>'.join(entries) or '由 Python 載入']
    lines=['# Python 套件盤點','',platform.platform(),'',f'Python {platform.python_version()}，共 {len(items)} 個可見套件。','',f'直譯器 `{sys.executable}`', '',f'指令目錄 `{scripts}`','','目前直譯器可見的套件如下。路徑依發行套件檔案記錄取得，缺少記錄時列出安裝根目錄。一般函式庫沒有獨立執行檔。','','|套件|版本|模組目錄或檔案|命令列或圖形介面入口|','|---|---|---|---|']
    for key in sorted(items):lines.append('| '+' | '.join(items[key])+' |')
    return '\n'.join(lines)+'\n'
if __name__=='__main__':
    out=Path(sys.argv[1] if len(sys.argv)>1 else 'MyPythonPackages.md')
    out.write_text(report(),encoding='utf8')
    print(out.resolve())

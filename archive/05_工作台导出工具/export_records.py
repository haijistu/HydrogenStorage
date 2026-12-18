"""Read-only exporter for the starter workbench. Python 3.8+."""
from pathlib import Path
from contextlib import closing
from datetime import datetime
import sqlite3,json,zipfile,sys
STAGES=['文献理解','综述构建','科学发现','建模与实验','论文写作','评审']
def export(location):
    root=Path(location).resolve()
    db=next((p/'data'/'workbench.sqlite3' for p in (root,root.parent) if (p/'data'/'workbench.sqlite3').is_file()),None)
    if not db:
        raise FileNotFoundError('请把整个 05_工作台导出工具 文件夹复制到 workbench.py 所在目录。请先在工作台保存草稿。')
    with closing(sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)) as con:
        rev,body=con.execute('SELECT id, body FROM revisions ORDER BY id DESC LIMIT 1').fetchone()
    state=json.loads(body)
    if len(state['stages'])!=6:raise ValueError('工作台版本不同，本工具仅支持六阶段入门版。')
    info=['# '+state['title'],'',state['question'],'','数据版本 '+str(rev),'']
    out=db.parent.parent/'exports'
    out.mkdir(exist_ok=True)
    filename=out/('六阶段记录_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f')+'.zip')
    with zipfile.ZipFile(filename,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for i,(title,stage) in enumerate(zip(STAGES,state['stages']),1):
            text=stage['report']
            status='已审核' if stage['approved'] else ('草稿' if text.strip() else '未保存内容')
            info.append(f'- {i} {title}（{status}）')
            if text.strip():z.writestr(f'阶段报告/{i:02}_{title}.md',text.encode('utf8'))
        attachments=[root/'paper.docx',root/'paper.pdf']
        for item in attachments:
            if item.is_file():z.write(item,'论文/'+item.name)
        info+=['','附带论文文件数 '+str(sum(x.is_file() for x in attachments))+'。文稿来自手工放入的文件，请自行核对 PDF 与 Word 版本。']
        z.writestr('任务与状态.md','\n'.join(info))
        z.writestr('本次保存快照.json',json.dumps(dict(state,revision=rev),ensure_ascii=False,indent=2))
    return filename
if __name__=='__main__':
    try: print('已导出到',export(Path(__file__).parent))
    except Exception as err:
        print('导出未完成。',err)
        sys.exit(1)

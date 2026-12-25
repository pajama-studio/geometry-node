"""Build the portable buyer guide from the same table as the add-on."""
from catalogue import *
from html import escape as e
def link(url,label,extra=''):
    return '<a href="'+e(url)+'" '+extra+'>'+e(label)+'</a>'
def guide():
    cards=json.loads((KIT/'Catalogue.json').read_text(encoding='utf-8'))['roles']
    rows=[];sections=[];groupOpts=[];bygroup=[]
    for i,a in enumerate(cards):
        if i%10==0:
            teamNo=1+i//10
            groupOpts.append('<option value="%d">%02d · %s</option>'%(teamNo,teamNo,e(a['team'])))
            board='Guide/Team-%02d.jpg'%teamNo
            bygroup.append(f'<a href="{board}"><span>{teamNo:02d}</span>{e(a["team"])} ↗</a>')
        query=' '.join([f'{i+1:03d}',a['person'],a['job'],a['team'],a['kit'],a['moment'],a['hair'],a['uniform'],a['swatch'],a['grip']])
        rows.append(f'''<article class="person" data-team="{teamNo}" data-grip="{a['fit']}" data-keys="{e(query.casefold())}">
          <a class="photo" href="{a['icon']}"><img loading="lazy" width="414" height="657" src="{a['icon']}" alt="{e(a['person'])}, {e(a['job'].lower())} holding {e(a['kit'].lower())}"></a>
          <div class="body"><p class="cap">{i+1:03d} · {e(a['person'])}</p><h3>{e(a['job'])}</h3>
          <p class="tool">{e(a['kit'])} · {e(a['grip'])}</p>
          <p class="micro"><b>{e(a['moment'])}.</b> {e(a['note'])}</p>
          <p class="timing">Frame {a['frame']} &nbsp; / &nbsp; {a['stride_m']:.3f} m per walk</p>
          <div class="actions">{link(a['model'],'Actor','download')} {link(a['prop'],'Prop','download')} {link(a['filename'],'Team')} {link(a['motion_file'],'Motion')}</div></div>
        </article>''')
    template=(KITDIR/'guide.template.html').read_text()
    for token,s in [('%STYLE%',(KITDIR/'guide.css').read_text()),('%SCRIPT%',(KITDIR/'guide.js').read_text()),('%ROLES%','\n'.join(rows)),('%OPTIONS%','\n'.join(groupOpts)),('%BOARDS%','\n'.join(bygroup))]:
        assert token in template
        template=template.replace(token,s)
    (KIT/'START.html').write_text(template,encoding='utf-8')
    print('Guide created with',len(rows),'cast entries and',len(bygroup),'teams')
if __name__=='__main__':guide()


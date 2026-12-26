"""Write index.html (the catalogue) and example.html (a whole screen).

    python3 build-catalogue.py

Both pages share the same sample markup, so it lives here once.
"""
import html
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONTS='''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Montserrat:wght@600&display=swap">'''
MARK='<svg viewBox="18 2.34 64 85.66" aria-hidden="true"><path d="M22 88V36L50 8L78 36V88M22 64L50 36L78 64" fill="none" stroke="currentColor" stroke-width="8"/></svg>'
ICONS={'home':'M4 10.5 12 4l8 6.5V20h-5v-6H9v6H4z','people':'M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7ZM2.5 20a6.5 6.5 0 0 1 13 0M16 4.3a3.5 3.5 0 0 1 0 6.4M18 14.2a6.5 6.5 0 0 1 3.5 5.8','file':'M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6','search':'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14ZM16 16l4.5 4.5','plus':'M12 5v14M5 12h14','x':'M6 6l12 12M18 6 6 18','check':'M5 12.5 10 17l9-10','chevron':'M6 9l6 6 6-6','filter':'M4 6h16M7 12h10M10 18h4','warning':'M12 4l9 16H3zM12 10v4M12 17h.01','clock':'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18ZM12 7v5l3 2','more':'M6 12h.01M12 12h.01M18 12h.01','copy':'M9 9h11v11H9zM5 15H4V4h11v1','settings':'M4 8h10M18 8h2M4 16h2M10 16h10M16 6v4M8 14v4','logout':'M9 4H5v16h4M14 16l4-4-4-4M18 12H9','theme':'M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z','box':'M4 8l8-4 8 4v8l-8 4-8-4zM4 8l8 4 8-4M12 12v8','type':'M5 6V5h14v1M12 5v14M9 19h6','cursor':'M6 4l12 8-5.5 1.5L10 19z','chart':'M5 20V10M12 20V4M19 20v-7','edit':'M5 19h4L19 9l-4-4L5 15z','layers':'M12 4l8 4-8 4-8-4zM4 12l8 4 8-4M4 16l8 4 8-4','layout':'M4 5h16v14H4zM9 5v14','drop':'M12 4s6 6 6 10a6 6 0 0 1-12 0c0-4 6-10 6-10Z','play':'M7 5l11 7-11 7z','arrow':'M5 12h14M13 6l6 6-6 6'}
SPRITE='<svg width="0" height="0" style="position:absolute" aria-hidden="true">\n'+'\n'.join(f'  <symbol id="i-{k}" viewBox="0 0 24 24"><path d="{v}" fill="none" stroke="currentColor" stroke-width="{2.6 if k=="more" else 1.7}" stroke-linecap="round" stroke-linejoin="round"/></symbol>' for k,v in ICONS.items())+'\n</svg>'
def ic(n,c='',s=16): return f'<svg{" class=%r"%c if c else ""} width="{s}" height="{s}" aria-hidden="true"><use href="#i-{n}"/></svg>'.replace("'",'"')
def bi(n): return ic(n,'evh-btn__icon')

COLUMNS='''<ol class="evh-columns">
  <li style="--v:.74"><b>$18.5k</b><i></i><span>Jul</span></li>
  <li style="--v:.45"><b>$11.3k</b><i></i><span>Aug</span></li>
  <li style="--v:1"><b>$25.1k</b><i></i><span>Sep</span></li>
  <li style="--v:.27"><b>$6.8k</b><i></i><span>Oct</span></li>
  <li style="--v:.11"><b>$2.7k</b><i></i><span>Nov</span></li>
  <li class="is-now" style="--v:.36"><b>$9k</b><i></i><span>Dec</span></li>
  <li class="is-planned" style="--v:.44"><b>$11k</b><i></i><span>Jan</span></li>
</ol>'''
METRICS='''<div class="evh-metrics">
  <div class="evh-metric"><span class="evh-metric__value">$80,867</span><span class="evh-metric__meta">56% of $143,800 contracted</span><span class="evh-metric__label">Collected</span></div>
  <div class="evh-metric"><span class="evh-metric__value">$62,933</span><span class="evh-metric__meta evh-metric__meta--bad">$10,967 late</span><span class="evh-metric__label">Outstanding</span></div>
  <div class="evh-metric"><span class="evh-metric__value">3</span><span class="evh-metric__meta">of 9 projects</span><span class="evh-metric__label">In delivery</span></div>
</div>'''
ROWS='''<section class="evh-panel">
  <div class="evh-panel__head"><h3 class="evh-panel__title">Needs attention <small>3</small></h3></div>
  <ul class="evh-rows">
    <li class="evh-row"><div class="evh-row__main"><b><a class="evh-row__link" href="#">Late payment</a></b><small>Fleet tracker, installment 2 of 5</small></div><div class="evh-row__end"><span class="evh-tag evh-tag--danger">49 days late</span></div></li>
    <li class="evh-row"><div class="evh-row__main"><b><a class="evh-row__link" href="#">Awaiting signature</a></b><small>Web redesign, Grace Hopper</small></div><div class="evh-row__end"><small>today</small></div></li>
    <li class="evh-row"><div class="evh-row__main"><b><a class="evh-row__link" href="#">Blocked work</a></b><small>Client invitations</small></div><div class="evh-row__end"><small>Jan 7</small></div></li>
  </ul>
</section>'''
def tr(n,c,s,st,v,p): return f'''        <tr><td><b><a class="evh-row__link" href="#">{n}</a></b><small>{c}</small></td><td data-label="Status"><span class="evh-status" data-status="{s}"><span class="evh-status__dot"></span>{st}</span></td><td class="is-num" data-label="Value">{v}</td><td data-label="Collected"><div class="evh-progress evh-progress--inline"><div class="evh-progress__track"><div class="evh-progress__bar" style="width:{p}%"></div></div><span class="evh-progress__value">{p}%</span></div></td></tr>'''
TABLE='''<section class="evh-panel">
  <div class="evh-tabs" role="tablist">
    <button class="evh-tab is-active" role="tab" aria-selected="true">All <small>9</small></button>
    <button class="evh-tab" role="tab" aria-selected="false">In delivery <small>4</small></button>
    <button class="evh-tab" role="tab" aria-selected="false">Drafts <small>1</small></button>
  </div>
  <div class="evh-toolbar">
    <label class="evh-searchbox"><svg aria-hidden="true"><use href="#i-search"/></svg><input class="evh-input" type="search" placeholder="Search projects" aria-label="Search projects"></label>
    <div class="evh-segment" role="group" aria-label="Rep"><button aria-pressed="true">All reps</button><button aria-pressed="false">Ana</button><button aria-pressed="false">Beto</button></div>
  </div>
  <div class="evh-table-wrap">
    <table class="evh-table">
      <thead><tr><th>Project</th><th>Status</th><th class="is-num">Value</th><th>Collected</th></tr></thead>
      <tbody>
'''+'\n'.join([tr('Client portal','Acme Corp, US','in-progress','In progress','$18,000',50),tr('Mobile app','Acme Corp, US','ready','Ready','$25,000',0),tr('Online store','Cerro Verde Coffee, GT','on-hold','On hold','$14,000',50)])+'''
      </tbody>
    </table>
  </div>
</section>'''
BARS='''<ul class="evh-bars">
  <li><span class="evh-status" data-status="in-progress"><span class="evh-status__dot"></span>Active</span><span class="evh-bars__track"><i style="--v:1"></i></span><b>$91.5k</b></li>
  <li><span class="evh-status" data-status="ready"><span class="evh-status__dot"></span>Signed</span><span class="evh-bars__track"><i style="--v:.27"></i></span><b>$25k</b></li>
  <li><span class="evh-status" data-status="on-hold"><span class="evh-status__dot"></span>On hold</span><span class="evh-bars__track"><i style="--v:.15"></i></span><b>$14k</b></li>
</ul>'''
def panel(title,note,body): return f'''<section class="evh-panel">
  <div class="evh-panel__head"><h3 class="evh-panel__title">{title}</h3><span class="evh-panel__note">{note}</span></div>
  <div class="evh-panel__body">
{body}
  </div>
</section>'''
def av(t,m=''): return f'<span class="evh-avatar{m}">{t}</span>'
MENU=f'''<ul class="evh-menu" role="menu">
      <li><button class="evh-menu__item" role="menuitem"><span class="evh-menu__icon">{ic('settings')}</span><span class="evh-menu__text">Settings</span></button></li>
      <li><hr class="evh-menu__separator"></li>
      <li><button class="evh-menu__item" role="menuitem"><span class="evh-menu__icon">{ic('logout')}</span><span class="evh-menu__text">Sign out</span></button></li>
    </ul>'''
def opt(a,b,sel=0): return f'''    <button class="evh-option{" is-selected" if sel else ""}" type="button"><span class="evh-option__text"><span>{a}</span><span class="evh-option__description">{b}</span></span>{ic('check','evh-option__check') if sel else ''}</button>'''
def picker(label,opts): return f'''<div class="evh-dropdown" data-dropdown style="width:20rem;max-width:100%">
  <button class="evh-picker evh-picker--empty" type="button" aria-expanded="false"><span class="evh-picker__label">{label}</span>{ic('chevron','evh-picker__caret')}</button>
  <div class="evh-popover evh-popover--wide">
    <input class="evh-search" type="search" placeholder="Search" aria-label="Search" style="padding-inline:10px">
    <hr class="evh-menu__separator">
{opts}
  </div>
</div>'''
def st(s,n,sw=0):
    t='button' if sw else 'span'
    return f'<{t} class="evh-status{" evh-status--switchable" if sw else ""}" data-status="{s}"><span class="evh-status__dot"></span>{n}</{t}>'
STAT=[('draft','Draft'),('ready','Ready'),('in-progress','In progress'),('review','Review'),('blocked','Blocked'),('on-hold','On hold'),('done','Done'),('cancelled','Cancelled')]
def loader(m): return f'''<span class="evh-loader{m}" role="status" aria-label="Loading">
  <svg viewBox="0 0 160 40"><circle class="evh-loader__pill" cx="20" cy="20" r="16"/><circle class="evh-loader__pill" cx="80" cy="20" r="16"/><circle class="evh-loader__pill" cx="140" cy="20" r="16"/></svg>
</span>'''
def dlg(id,center,icon,danger,title,msg,acts,stack=0): return f'''<dialog class="evh-modal{' evh-modal--center' if center else ''}" id="{id}" aria-labelledby="{id}-title">
  <span class="evh-modal__icon{' evh-modal__icon--danger' if danger else ''}">{ic(icon,'',22)}</span>
  <h3 class="evh-modal__title" id="{id}-title">{title}</h3>
  <p class="evh-modal__message">{msg}</p>
  <div class="evh-modal__actions{' evh-modal__actions--stacked' if stack else ''}">
{acts}
  </div>
</dialog>'''

# (id, icon, en title, es title, en intro, es intro, [(name, markup, block?, note en, note es)])
S=[
('layout','layout','Layout','Estructura','The page, the navigation and the content share one plane. This catalogue is built with the same shell.','La página, la navegación y el contenido comparten un solo plano. Este catálogo usa la misma estructura.',[
 ('Page header',f'''<header class="evh-page-head">
  <div>
    <p class="evh-page-head__path"><a href="#">Clients</a> <span>Acme Corp</span></p>
    <h1 class="evh-title">Client portal</h1>
    <p class="evh-subtitle">Project led by Ana Ruiz</p>
  </div>
  <div class="evh-actions">
    <button class="evh-btn">Edit project</button>
    <button class="evh-btn evh-btn--primary">{bi('plus')}Draft contract</button>
  </div>
</header>''',1,'',''),
 ('Metrics',METRICS,1,'Three per screen at most: a number, one line that explains it, and its name.','Tres por pantalla como máximo: un número, una línea que lo explica y su nombre.'),
 ('Grid with aside','''<div class="evh-grid evh-grid--aside">
  <div class="evh-card">Main content</div>
  <div class="evh-card">Aside</div>
</div>''',1,'<code>--2</code> and <code>--3</code> make equal columns. All of them become one column under 960px.','<code>--2</code> y <code>--3</code> hacen columnas iguales. Todas pasan a una sola columna por debajo de 960px.'),
]),
('type','type','Type','Tipografía','Hierarchy comes from size and ink. Titles are light, and nothing goes under 11px.','La jerarquía sale del tamaño y de la tinta. Los títulos son ligeros y nada baja de 11px.',[
 ('Titles','''<h1 class="evh-title">Saturday, December 26</h1>
<h2 class="evh-heading">Client portal</h2>
<h3 class="evh-subheading">Phases and payments</h3>''',1,'',''),
 ('Text','''<p class="evh-text">Body text for paragraphs that people read from start to end.</p>
<p class="evh-subtitle">The line under a page title</p>
<span class="evh-label">Next payment</span> <span class="evh-muted">updated 2 days ago</span>''',1,'',''),
]),
('actions','cursor','Actions','Acciones','One solid button per view: the main action. The rest are an outline.','Un botón sólido por vista: la acción principal. Los demás son un contorno.',[
 ('Button',f'''<button class="evh-btn evh-btn--primary">{bi('plus')}New project</button>
<button class="evh-btn">Edit project</button>
<button class="evh-btn evh-btn--ghost">Cancel</button>
<button class="evh-btn evh-btn--link">See all</button>
<button class="evh-btn evh-btn--danger">Delete</button>
<button class="evh-btn evh-btn--sm">Mark paid</button>
<button class="evh-btn evh-btn--icon" aria-label="More actions">{bi('more')}</button>
<button class="evh-btn evh-btn--primary" disabled>Save</button>''',0,'',''),
 ('Segment','''<div class="evh-segment" role="group" aria-label="Language">
  <button aria-pressed="true">English</button>
  <button aria-pressed="false">Español</button>
</div>''',0,'For two to four values. With more, use a select.','Para dos a cuatro valores. Si hay más, usa un select.'),
 ('Dropdown button',f'''<div class="evh-dropdown" data-dropdown>
  <button class="evh-dropdown-btn" type="button" aria-haspopup="menu" aria-expanded="false">
    {av('AR',' evh-avatar--primary')}
    <span class="evh-dropdown-btn__content"><span class="evh-dropdown-btn__label">Ana</span><span class="evh-label">Sales</span></span>
    {ic('chevron','evh-dropdown-btn__chevron')}
  </button>
  <div class="evh-popover">
    {MENU}
  </div>
</div>''',0,'It opens when your code adds <code>.is-open</code> to <code>.evh-dropdown</code>. The system has no JavaScript.','Se abre cuando tu código agrega <code>.is-open</code> a <code>.evh-dropdown</code>. El sistema no trae JavaScript.'),
]),
('surfaces','box','Surfaces','Superficies','A component is a faint tint on the page. No border and no shadow.','Un componente es un tinte leve sobre la página. Sin borde y sin sombra.',[
 ('Panel with rows',ROWS,1,'With <code>.evh-row__link</code> the whole row opens the link.','Con <code>.evh-row__link</code> toda la fila abre el enlace.'),
 ('Panel with body and footer','''<section class="evh-panel">
  <div class="evh-panel__head"><h3 class="evh-panel__title">Contract</h3><button class="evh-btn evh-btn--sm">Edit</button></div>
  <div class="evh-panel__body">
    <dl class="evh-facts">
      <div><dt>Sent to</dt><dd>Grace Hopper</dd></div>
      <div><dt>Issued</dt><dd>Dec 26, 2026</dd></div>
    </dl>
  </div>
  <div class="evh-panel__foot"><span>Valid for 15 days</span><button class="evh-btn evh-btn--link">Open</button></div>
</section>''',1,'',''),
 ('Card','''<div class="evh-grid evh-grid--2">
  <div class="evh-card"><h3 class="evh-subheading">Static</h3><p class="evh-text">Groups content without a title bar.</p></div>
  <a class="evh-card evh-card--interactive" href="#surfaces"><h3 class="evh-subheading">Interactive</h3><p class="evh-text">The whole card is the link.</p></a>
</div>''',1,'<code>.evh-table-card</code> from 1.0 still works and looks the same.','<code>.evh-table-card</code> de la 1.0 sigue funcionando y se ve igual.'),
 ('Note',f'''<div class="evh-stack">
  <div class="evh-note evh-note--info">{ic('clock')}<div class="evh-note__body"><b>Payment pending</b>The deposit of $12,500 starts the project.</div><button class="evh-btn evh-btn--primary">Pay now</button></div>
  <div class="evh-note evh-note--warn"><div class="evh-note__body"><b>This draft has no dates</b>Add them before you send it.</div></div>
  <div class="evh-note evh-note--danger"><div class="evh-note__body"><b>The payment failed</b>The bank rejected the card. Try another one.</div></div>
</div>''',1,'',''),
 ('Empty','''<section class="evh-panel">
  <div class="evh-panel__head"><h3 class="evh-panel__title">Quotes</h3></div>
  <div class="evh-empty"><b>No quotes yet</b>A quote becomes a contract when the client accepts it.<button class="evh-btn evh-btn--sm">New quote</button></div>
</section>''',1,'',''),
 ('Copyable code',f'''<div class="evh-code"><output>EVH-VPQ78N</output><button class="evh-btn evh-btn--ghost evh-btn--sm">{bi('copy')}Copy</button></div>''',1,'',''),
 ('Divider','''<hr class="evh-divider">''',1,'',''),
]),
('data','chart','Data','Datos','Gold marks only the current value of a chart. The rest is ink.','El dorado marca solo el valor actual de un gráfico. Lo demás es tinta.',[
 ('Table with tabs and filters',TABLE,1,'On a phone each row becomes a block. <code>data-label</code> gives each cell its name.','En el teléfono cada fila pasa a ser un bloque. <code>data-label</code> le da nombre a cada celda.'),
 ('Columns',panel('Collected by month','outlined: scheduled',COLUMNS),1,'Each <code>&lt;li&gt;</code> sets <code>--v</code> from 0 to 1.','Cada <code>&lt;li&gt;</code> define <code>--v</code> de 0 a 1.'),
 ('Bars',panel('Pipeline by status','value of every project',BARS),1,'',''),
 ('Steps','''<div class="evh-card">
  <ol class="evh-steps">
    <li class="is-done">Draft</li><li class="is-done">Issued</li><li class="is-done">Signed</li><li class="is-active" aria-current="step">Active</li><li>Delivered</li>
  </ol>
</div>''',1,'',''),
 ('Timeline','''<div class="evh-card">
  <ol class="evh-timeline">
    <li><b>Signed to active</b><small>Dec 26, advance payment received</small></li>
    <li class="is-done"><b>Issued to signed</b><small>Dec 20</small></li>
    <li class="is-done"><b>Draft to issued</b><small>Dec 18</small></li>
  </ol>
</div>''',1,'',''),
 ('Progress','''<div class="evh-card">
  <div class="evh-progress">
    <div class="evh-progress__header"><span class="evh-progress__label">Collected</span><span class="evh-progress__value">64%</span></div>
    <div class="evh-progress__track"><div class="evh-progress__bar" style="width:64%"></div></div>
  </div>
</div>''',1,'',''),
 ('Meter','''<div class="evh-card">
  <div class="evh-meter">
    <div class="evh-meter__legend">
      <span class="evh-meter__item"><span class="evh-dot evh-dot--success"></span><span class="evh-meter__item-label">Done</span><span class="evh-meter__item-value">42</span></span>
      <span class="evh-meter__item"><span class="evh-dot evh-dot--warn"></span><span class="evh-meter__item-label">In progress</span><span class="evh-meter__item-value">18</span></span>
      <span class="evh-meter__item"><span class="evh-dot evh-dot--danger"></span><span class="evh-meter__item-label">Blocked</span><span class="evh-meter__item-value">6</span></span>
    </div>
    <div class="evh-status-meter">
      <div class="evh-status-meter__seg" data-status="done" style="width:64%"></div>
      <div class="evh-status-meter__seg" data-status="in-progress" style="width:27%"></div>
      <div class="evh-status-meter__seg" data-status="blocked" style="width:9%"></div>
    </div>
  </div>
</div>''',1,'',''),
 ('Small stats','''<div class="evh-card">
  <div class="evh-stats">
    <div class="evh-stat"><div class="evh-stat__value">142</div><div class="evh-stat__label">Active tasks</div></div>
    <div class="evh-stat"><div class="evh-stat__value">37</div><div class="evh-stat__label">In review</div></div>
    <div class="evh-stat evh-stat--muted"><div class="evh-stat__value">6</div><div class="evh-stat__label">Blocked</div></div>
  </div>
</div>''',1,'',''),
]),
('status','drop','Status','Estado','The dot takes the color and the word stays in ink, so every status reads the same.','El punto lleva el color y la palabra queda en tinta, así todos los estados se leen igual.',[
 ('Status','\n'.join(st(*s) for s in STAT)+'\n'+st('in-progress','In progress',1),0,'The last one is a button that opens a menu.','El último es un botón que abre un menú.'),
 ('Tag','\n'.join(f'<span class="evh-tag evh-tag--{a}">{b}</span>' for a,b in [('primary','Signer'),('success','Paid'),('info','Sent'),('warn','Expires soon'),('danger','49 days late'),('secondary','In review'),('muted','Individual')]),0,'',''),
 ('Task label','''<span class="evh-task-label" style="--evh-label-color:#6f93bc">backend</span>
<span class="evh-task-label" style="--evh-label-color:#9a8fc4">frontend</span>
<span class="evh-task-label evh-task-label--md" style="--evh-label-color:#5aad8f">infra</span>''',0,'A person picks the color, so it paints the dot and never the text.','El color lo elige una persona, por eso pinta el punto y nunca el texto.'),
 ('Dots and activity','''<span class="evh-dot"></span>
<span class="evh-dot evh-dot--primary"></span>
<span class="evh-dot evh-dot--success"></span>
<span class="evh-dot evh-dot--warn"></span>
<span class="evh-dot evh-dot--danger"></span>
<span class="evh-activity-dot is-loading"><span class="evh-dot evh-dot--xs evh-dot--primary"></span></span> <span class="evh-muted">refreshing</span>''',0,'',''),
 ('Loader',loader(' evh-loader--sm')+'\n'+loader(''),0,'The product puts its own SVG. The system animates its <code>.evh-loader__pill</code> shapes.','El producto pone su propio SVG. El sistema anima sus formas <code>.evh-loader__pill</code>.'),
]),
('people','people','People','Personas','An outline and initials. A photo or a color per person is optional.','Un contorno y las iniciales. La foto o un color por persona son opcionales.',[
 ('Avatar','\n'.join([av('AR',' evh-avatar--xs'),av('AR'),av('CM',' evh-avatar--primary'),av('AC',' evh-avatar--square'),av('BM<span class="evh-avatar__status evh-avatar__status--online"></span>',' evh-avatar--lg'),av('RG',' evh-avatar--lg evh-avatar--ring')]),0,'',''),
 ('Avatar group',f'<div class="evh-avatar-group">{av("AR")}{av("BM")}{av("CM")}{av("+5"," evh-avatar--count")}</div>',0,'',''),
 ('Member chips',f'''<div class="evh-member-chips">
  <span class="evh-member-chip">{av('AR',' evh-avatar--xs')}<span class="evh-member-chip__name">Ana Ruiz</span><button class="evh-member-chip__remove" aria-label="Remove Ana Ruiz">{ic('x','',12)}</button></span>
  <span class="evh-member-chip">{av('BM',' evh-avatar--xs')}<span class="evh-member-chip__name">Beto Martínez</span><button class="evh-member-chip__remove" aria-label="Remove Beto Martínez">{ic('x','',12)}</button></span>
  <button class="evh-member-chip evh-member-chip--add">{ic('plus','',12)}<span class="evh-member-chip__name">Add person</span></button>
</div>''',0,'',''),
 ('Member picker',picker('Assign to a person',opt('Ana Ruiz','ana@example.com',1)+'\n'+opt('Beto Martínez','beto@example.com')),0,'',''),
 ('User menu',f'''<div class="evh-dropdown" data-dropdown>
  <button class="evh-user-btn" type="button" aria-haspopup="menu" aria-expanded="false">{av('CM',' evh-avatar--primary')}<span class="evh-dropdown-btn__label">Carla</span>{ic('chevron','evh-dropdown-btn__chevron')}</button>
  <div class="evh-popover">
    {MENU}
  </div>
</div>''',0,'',''),
]),
('input','edit','Input','Entrada','A field keeps its outline, because it shows where to write.','Un campo conserva su contorno, porque indica dónde escribir.',[
 ('Fields','''<div class="evh-grid evh-grid--2">
  <label class="evh-field"><span class="evh-field__label">Project name</span><input class="evh-input" type="text" value="Client portal"></label>
  <label class="evh-field"><span class="evh-field__label">Company</span><select class="evh-select"><option>Choose a company</option><option>Acme Corp</option></select></label>
  <label class="evh-field"><span class="evh-field__label">Amount</span><input class="evh-input" type="text" value="abc" aria-invalid="true" aria-describedby="amount-error"><span class="evh-field__error" id="amount-error">Write a number, for example 12500.</span></label>
  <label class="evh-field"><span class="evh-field__label">Valid until</span><input class="evh-input" type="date"><span class="evh-field__help">Empty, the quote does not expire.</span></label>
</div>
<label class="evh-field" style="margin-top:16px"><span class="evh-field__label">Summary</span><textarea class="evh-input"></textarea></label>
<label class="evh-check" style="margin-top:16px"><input type="checkbox" checked>Add sales tax</label>''',1,'',''),
 ('Form in sections','''<div class="evh-card">
  <section class="evh-form-section">
    <div><h3 class="evh-subheading">Client</h3><p class="evh-label">Who signs the contract</p></div>
    <div class="evh-form-section__fields"><label class="evh-field is-full"><span class="evh-field__label">Company</span><input class="evh-input" type="text"></label></div>
  </section>
  <section class="evh-form-section">
    <div><h3 class="evh-subheading">Money</h3><p class="evh-label">Before tax</p></div>
    <div class="evh-form-section__fields"><label class="evh-field"><span class="evh-field__label">Total amount</span><input class="evh-input" type="text"></label><label class="evh-field"><span class="evh-field__label">Currency</span><input class="evh-input" type="text" value="USD"></label></div>
  </section>
</div>''',1,'',''),
 ('Option picker',picker('Choose a goal',opt('Onboarding rework','12 tasks')+'\n'+opt('Billing migration','18 tasks',1)),0,'',''),
 ('Filters',f'''<button class="evh-filter-btn" type="button">{ic('filter','',14)}Filters <span class="evh-filter-badge">2</span></button>
<div class="evh-filter-pills">
  <button class="evh-filter-pill"><span class="evh-filter-pill__label">Status: in progress</span>{ic('x','evh-filter-pill__remove',12)}</button>
  <button class="evh-filter-pill"><span class="evh-filter-pill__label">Rep: Ana</span>{ic('x','evh-filter-pill__remove',12)}</button>
  <button class="evh-filter-clear">Clear all</button>
</div>''',0,'',''),
 ('Date range','''<input class="evh-daterange" type="text" placeholder="No dates" aria-label="Empty range">
<input class="evh-daterange" type="text" value="2026-12-01 to 2026-12-31" aria-label="Range">''',0,'An empty range has a dashed outline.','Un rango vacío lleva contorno punteado.'),
]),
('overlays','layers','Overlays','Capas','What covers the page keeps a frame. Dialogs are a native dialog element.','Lo que tapa la página conserva un marco. Los diálogos son el elemento nativo dialog.',[
 ('Menu',f'''<button class="evh-btn evh-popover__anchor" popovertarget="menu-demo">Open menu{bi('chevron')}</button>
<div class="evh-popover" id="menu-demo" popover>
  <ul class="evh-menu" role="menu">
    <li><button class="evh-menu__item" role="menuitem">View project</button></li>
    <li><button class="evh-menu__item" role="menuitem">Edit project</button></li>
    <li><hr class="evh-menu__separator"></li>
    <li><button class="evh-menu__item evh-menu__item--danger" role="menuitem">Cancel project</button></li>
  </ul>
</div>''',0,'It uses the native <code>popover</code> attribute, so it needs no JavaScript. With several on one page, give each pair its own <code>anchor-name</code>.','Usa el atributo nativo <code>popover</code>, así que no necesita JavaScript. Si hay varios en una página, dale a cada par su propio <code>anchor-name</code>.'),
 ('Confirm dialog','<button class="evh-btn evh-btn--danger" data-open-dialog="dlg-confirm">Delete project</button>\n'+dlg('dlg-confirm',0,'warning',1,'Delete Client portal?','Its phases and quotes are deleted too. This cannot be undone.','    <button class="evh-btn" data-close-dialog>Keep it</button>\n    <button class="evh-btn evh-btn--danger evh-btn--solid" data-close-dialog>Delete project</button>'),0,'',''),
 ('Unsaved changes','<button class="evh-btn" data-open-dialog="dlg-unsaved">Close with changes</button>\n'+dlg('dlg-unsaved',1,'warning',0,'Save your changes?','You edited this project and did not save it.','    <button class="evh-btn evh-btn--primary" data-close-dialog>Save changes</button>\n    <button class="evh-btn evh-btn--danger" data-close-dialog>Discard changes</button>\n    <button class="evh-btn evh-btn--ghost" data-close-dialog>Keep editing</button>',1),0,'',''),
 ('Toast','''<div class="evh-stack" style="align-items:flex-start;gap:8px">
  <div class="evh-toast" role="status">Project saved</div>
  <div class="evh-toast evh-toast--danger" role="alert">The file is larger than 10 MB</div>
</div>''',0,'In a product they go inside <code>.evh-toasts</code>, fixed to the corner.','En un producto van dentro de <code>.evh-toasts</code>, fijos en la esquina.'),
 ('Tooltip','''<span class="evh-tooltip"><button class="evh-btn">Top</button><span class="evh-tooltip__content" role="tooltip">Start date</span></span>
<span class="evh-tooltip evh-tooltip--bottom"><button class="evh-btn">Bottom</button><span class="evh-tooltip__content" role="tooltip">End date</span></span>
<span class="evh-tooltip evh-tooltip--right"><button class="evh-btn">Right</button><span class="evh-tooltip__content" role="tooltip">For an icon rail</span></span>''',0,'',''),
]),
]
def T(en,es,tag='span',attrs=''): return f'<{tag}{attrs} data-es="{html.escape(es,quote=True)}">{en}</{tag}>'
def section(s):
    id,_,en,es,ien,ies,demos=s
    out=[f'    <section class="cat-section" id="{id}">\n      '+T(en,es,'h2',' class="evh-heading"')+'\n      '+T(ien,ies,'p',' class="evh-text cat-intro"')]
    for n,m,b,nen,nes in demos:
        out.append(f'      <article class="cat-demo" data-name="{n}">\n        <div class="cat-demo__preview{" is-block" if b else ""}">\n{m}\n        </div>'+('\n        '+T(nen,nes,'p',' class="cat-demo__note"') if nen else '')+'\n      </article>')
    out.append('    </section>'); return '\n'.join(out)
nav='\n'.join(f'      <li><a class="evh-nav__item" href="#{s[0]}">{ic(s[1],"",20)}{T(s[2],s[3],"span"," class=%sevh-nav__label%s"%(chr(34),chr(34)))}</a></li>' for s in [('start','play','Start','Inicio')]+S+[('tokens','settings','Tokens','Tokens')])
VER='2.0.0'
CDN=f'https://cdn.jsdelivr.net/gh/cafadev/evoheim-design-system@v{VER}/evoheim.css'
start=html.escape(f'''<!doctype html>
<html lang="en">
<head>
  <link rel="stylesheet" href="{CDN}">
</head>
<body class="evh-base">
  <button class="evh-btn evh-btn--primary">New project</button>
</body>
</html>''')
rules=[('One plane','Un solo plano','The page and the navigation share it. One hairline divides them.','La página y la navegación lo comparten. Una línea fina las separa.'),
('A faint tint per component','Un tinte leve por componente','It alone sets the limits. No borders and no shadows.','Él solo marca los límites. Sin bordes y sin sombras.'),
('One solid button per view','Un botón sólido por vista','The main action. Everything else is an outline.','La acción principal. Todo lo demás es un contorno.'),
('Gold is Evoheim','El dorado es Evoheim','For the logo, the focus ring and the current value of a chart.','Para el logo, el anillo de foco y el valor actual de un gráfico.')]
rows='\n'.join(f'        <li class="evh-row"><div class="evh-row__main">{T(a,b,"b")}{T(c,d,"small")}</div></li>' for a,b,c,d in rules)
index=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Evoheim Design System</title>
<meta name="description" content="Evoheim's design system: one stylesheet, no build, no JavaScript.">
<!-- Written by build-catalogue.py. Edit that file, not this one. -->
<script>try{{var t=localStorage.getItem('evh-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{FONTS}
<link rel="stylesheet" href="evoheim.css">
<style>
  /* The catalogue's own layout. Not part of the system. */
  html {{ scroll-padding-top: 24px; }}
  .cat-section {{ display: flex; flex-direction: column; gap: 32px; padding-top: 40px; }}
  .cat-section > .evh-heading {{ font-size: var(--evh-text-2xl); font-weight: 300; letter-spacing: -.025em; }}
  .cat-intro {{ max-width: 64ch; margin-top: -22px; }}
  .cat-demo {{ min-width: 0; }}
  .cat-demo__bar {{ display: flex; align-items: center; justify-content: space-between; min-height: 36px; margin-bottom: 8px; }}
  .cat-demo__preview {{ display: flex; flex-wrap: wrap; align-items: center; gap: 14px 18px; }}
  .cat-demo__preview.is-block {{ display: block; }}
  .cat-demo__note {{ max-width: 72ch; margin: 12px 0 0; color: var(--evh-text-body); font-size: var(--evh-text-sm); }}
  .cat-code summary {{ width: fit-content; padding: 12px 0 0; color: var(--evh-text-subtle); font-size: var(--evh-text-sm); cursor: pointer; }}
  .cat-code summary:hover {{ color: var(--evh-text-heading); }}
  .cat-code pre, .cat-pre {{ margin: 8px 0 0; padding: 16px 20px; overflow: auto; border-radius: var(--evh-radius-lg); background: var(--evh-tint); color: var(--evh-text-body); font: 400 12px/1.6 var(--evh-font-mono); }}
  code {{ color: var(--evh-text-heading); font-family: var(--evh-font-mono); font-size: .94em; }}
  .cat-swatches {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 230px), 1fr)); gap: 14px; }}
  .cat-swatch {{ display: flex; align-items: center; gap: 12px; }}
  .cat-swatch i {{ flex: none; width: 36px; height: 36px; border: 1px solid var(--evh-border-strong); border-radius: 6px; }}
  .cat-end {{ margin-top: 56px; padding-top: 20px; border-top: 1px solid var(--evh-border); }}
  .cat-end a {{ color: var(--evh-text-heading); }}
</style>
</head>
<body class="evh-base">
{SPRITE}
<div class="evh-shell">
  <nav class="evh-nav" aria-label="Sections">
    <a class="evh-brand" href="#start">{MARK}<b>EVOHEIM</b></a>
    <ul class="evh-nav__list">
{nav}
    </ul>
  </nav>
  <main class="evh-page">
    <a class="evh-brand" href="#start">{MARK}<b>EVOHEIM</b></a>
    <header class="evh-page-head" id="start">
      <div>
        <h1 class="evh-title">Design system</h1>
        {T('One stylesheet for every Evoheim product. No build and no JavaScript.','Una hoja de estilos para todos los productos de Evoheim. Sin build y sin JavaScript.','p',' class="evh-subtitle"')}
      </div>
      <div class="evh-actions">
        <div class="evh-segment" id="lang" role="group" aria-label="Language / Idioma"><button data-lang="en" aria-pressed="true">English</button><button data-lang="es" aria-pressed="false">Español</button></div>
        <button class="evh-btn evh-btn--sm" id="theme" type="button">{ic('theme')}{T('Theme','Tema')}</button>
        <a class="evh-btn evh-btn--primary evh-btn--sm" href="example.html">{T('Open the example screen','Abrir la pantalla de ejemplo')}</a>
      </div>
    </header>
    <div class="evh-grid evh-grid--2">
      <section class="evh-panel">
        <div class="evh-panel__head">{T('Four rules','Cuatro reglas','h2',' class="evh-panel__title"')}</div>
        <ul class="evh-rows">
{rows}
        </ul>
      </section>
      <section class="evh-panel">
        <div class="evh-panel__head">{T('Start a project','Empezar un proyecto','h2',' class="evh-panel__title"')}</div>
        <div class="evh-panel__body evh-stack">
          {T('Add the link with a fixed version. For a whole page, copy <code>example.html</code>.','Agrega el enlace con una versión fija. Para una página completa, copia <code>example.html</code>.','p',' class="evh-text"')}
          <pre class="cat-pre" style="margin:0;padding:0;background:none">{start}</pre>
        </div>
      </section>
    </div>

{chr(10).join(section(s) for s in S)}

    <section class="cat-section" id="tokens">
      <h2 class="evh-heading">Tokens</h2>
      {T('Use these names in your own CSS, never a raw color. Each one works in both themes.','Usa estos nombres en tu propio CSS, nunca un color directo. Cada uno funciona en los dos temas.','p',' class="evh-text cat-intro"')}
      <div class="cat-swatches" id="swatches"></div>
    </section>

    <p class="evh-muted cat-end">{T('Designed and maintained by','Diseñado y mantenido por')} <a href="https://evoheim.com/en/nearshore-software-development/">Evoheim</a>{T(', nearshore software development for product teams.',', desarrollo de software nearshore para equipos de producto.')}</p>
  </main>
</div>
<script>
// The catalogue's own behavior. The system has no JavaScript.
const root = document.documentElement
const $$ = (s, el = document) => [...el.querySelectorAll(s)]
const save = (k, v) => {{ try {{ localStorage.setItem(k, v) }} catch (e) {{}} }}
const load = (k) => {{ try {{ return localStorage.getItem(k) }} catch (e) {{ return null }} }}
const UI = {{ en: {{ copy: 'Copy', copied: 'Copied', markup: 'Markup' }}, es: {{ copy: 'Copiar', copied: 'Copiado', markup: 'Código' }} }}
let lang = 'en'

document.getElementById('theme').addEventListener('click', () => {{
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches
  root.dataset.theme = dark ? 'light' : 'dark'
  save('evh-theme', root.dataset.theme)
}})

// The snippet is the preview's own markup, so they cannot disagree.
for (const demo of $$('.cat-demo')) {{
  const markup = demo.querySelector('.cat-demo__preview').innerHTML.trim()
  const bar = document.createElement('div')
  bar.className = 'cat-demo__bar'
  bar.innerHTML = '<h3 class="evh-subheading"></h3><button class="evh-btn evh-btn--ghost evh-btn--sm" type="button" data-ui="copy"></button>'
  bar.firstChild.textContent = demo.dataset.name
  bar.lastChild.addEventListener('click', async (e) => {{
    await navigator.clipboard.writeText(markup)
    e.target.textContent = UI[lang].copied
    setTimeout(() => {{ e.target.textContent = UI[lang].copy }}, 1200)
  }})
  demo.prepend(bar)
  const code = document.createElement('details')
  code.className = 'cat-code'
  code.innerHTML = '<summary data-ui="markup"></summary><pre></pre>'
  code.lastChild.textContent = markup
  demo.append(code)
}}

for (const el of $$('[data-es]')) el.dataset.en = el.innerHTML
function setLang(next) {{
  lang = next
  root.lang = next
  for (const el of $$('[data-es]')) el.innerHTML = el.dataset[next]
  for (const el of $$('[data-ui]')) el.textContent = UI[next][el.dataset.ui]
  for (const b of $$('#lang button')) b.setAttribute('aria-pressed', String(b.dataset.lang === next))
  save('evh-lang', next)
}}
document.getElementById('lang').addEventListener('click', (e) => {{ if (e.target.dataset.lang) setLang(e.target.dataset.lang) }})
setLang(load('evh-lang') === 'es' ? 'es' : 'en')

document.addEventListener('click', (e) => {{
  if (e.target.closest('.cat-demo a[href="#"]')) e.preventDefault()
  const opener = e.target.closest('[data-open-dialog]')
  if (opener) document.getElementById(opener.dataset.openDialog).showModal()
  e.target.closest('[data-close-dialog]')?.closest('dialog').close()
  const pressed = e.target.closest('.cat-demo .evh-segment button')
  if (pressed) for (const b of pressed.parentElement.children) b.setAttribute('aria-pressed', String(b === pressed))
  const trigger = e.target.closest('[data-dropdown] > button')
  for (const d of $$('[data-dropdown]')) {{
    const open = trigger?.parentElement === d ? !d.classList.contains('is-open') : d.classList.contains('is-open') && d.contains(e.target)
    d.classList.toggle('is-open', open)
    d.querySelector('button').setAttribute('aria-expanded', String(open))
  }}
}})

const spy = new IntersectionObserver((seen) => {{
  for (const s of seen) if (s.isIntersecting) for (const a of $$('.evh-nav__item')) a.toggleAttribute('aria-current', a.hash === '#' + s.target.id)
}}, {{ rootMargin: '-10% 0px -80%' }})
for (const s of $$('#start, .cat-section')) spy.observe(s)

document.getElementById('swatches').innerHTML = ['page', 'tint', 'track', 'surface', 'border', 'border-strong', 'text-heading', 'text-body', 'text-subtle', 'accent', 'success', 'success-ink', 'error', 'error-ink', 'info', 'info-ink', 'warning', 'warning-ink']
  .map((t) => `<div class="cat-swatch"><i style="background:var(--evh-${{t}})"></i><code>--evh-${{t}}</code></div>`).join('')
</script>
</body>
</html>
'''
(HERE / 'index.html').write_text(index)
ex_nav='\n'.join(f'      <li><a class="evh-nav__item" href="#"{" aria-current=%spage%s"%(chr(34),chr(34)) if i==1 else ""}>{ic(a,"",20)}<span class="evh-nav__label">{b}</span>{c}</a></li>' for i,(a,b,c) in enumerate([('search','Search',''),('home','Dashboard',''),('people','Clients','<span class="evh-nav__count">7</span>'),('file','Contracts','<span class="evh-nav__count evh-nav__count--alert">1</span>')]))
example=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dashboard · Evoheim example</title>
<!-- A whole screen to copy into a new project. In the project, link the CDN version of evoheim.css. -->
<script>try{{var t=localStorage.getItem('evh-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{FONTS}
<link rel="stylesheet" href="evoheim.css">
</head>
<body class="evh-base">
{SPRITE}
<div class="evh-shell">
  <nav class="evh-nav" aria-label="Main">
    <a class="evh-brand" href="index.html">{MARK}<b>EVOHEIM</b></a>
    <ul class="evh-nav__list">
{ex_nav}
    </ul>
    <div class="evh-nav__foot">
      <a class="evh-nav__item" href="#">{av('CM',' evh-avatar--xs evh-avatar--primary')}<span class="evh-nav__label">Carla</span></a>
      <button class="evh-nav__item" id="theme" type="button" aria-label="Change theme">{ic('theme','',20)}</button>
    </div>
  </nav>
  <main class="evh-page">
    <a class="evh-brand" href="index.html">{MARK}<b>EVOHEIM</b></a>
    <header class="evh-page-head">
      <h1 class="evh-title">Saturday, December 26</h1>
      <button class="evh-btn evh-btn--primary">{bi('plus')}New project</button>
    </header>
{METRICS}
<div class="evh-grid evh-grid--aside evh-grid--stretch">
{panel('Collected by month','outlined: scheduled',COLUMNS)}
{ROWS}
</div>
{TABLE}
  </main>
</div>
<script>
document.getElementById('theme').addEventListener('click', () => {{
  const root = document.documentElement
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches
  root.dataset.theme = dark ? 'light' : 'dark'
  try {{ localStorage.setItem('evh-theme', root.dataset.theme) }} catch (e) {{}}
}})
</script>
</body>
</html>
'''
(HERE / 'example.html').write_text(example)

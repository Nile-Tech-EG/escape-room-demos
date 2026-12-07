import os, shutil, re, sys, json

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, 'alexandria')   # the Alexandria bundle: index.html + live/
OUT = os.path.join(BASE, 'build')        # per-venue builds are written here
ART = BASE                               # venue art lives at <BASE>/<venue>/art/

VENUES = {
 'trapped': dict(
   name='Trapped Egypt', city='الشيخ زايد · القاهرة',
   tel='+201200004434', wa='201200004434',
   address='كورت يارد مول، الشيخ زايد', hours='يوميًا ٣:٣٠ عصرًا – ١٢ بالليل',
   domain='trapped-egypt.surge.sh', logo='trapped/art/logo.png', code='TRP',
   rooms=[
     ('curfew','حظر تجول','رعب ونجاة',175,2,6,'أمامكم أقل من ساعة لاتخاذ القرار: الخروج والمواجهة، أو القتال من أجل أرواحكم أو انتظار الموت حتى يهبط فوق رؤوسكم.'),
     ('hide','Hide','رعب',175,2,6,'Stay quiet and find it, because if you make a sound, I will find you.'),
     ('nightmare','Nightmare','رعب',200,2,6,'Solve the puzzles. Maybe, just maybe, you will escape before the dream turns to hell.'),
     ('ripper','Jack the Ripper','جريمة ورعب',200,2,6,'Their fears, their madness, their screams linger. Reconstruct their story, solve the chain of terror, or you stay forever.'),
     ('panic','Panic Room','غرفة ضغط',175,2,6,''),
     ('gate','البوابة','رعب',200,2,6,'دلوقتي البوابة قدامكم. تفتحوها هتموتوا، متفتحوها كمان هتموتوا. بس فيه لحظة واحدة تقدروا تعدوا منها بأمان.'),
     ('mansion','Haunted Mansion','رعب',200,2,6,'أنا محبوس هنا معاكم. لو عايزين تهربوا، لازم تلاقوا الكود اللي هيفتح الباب.'),
     ('room666','غرفة ٦٦٦','رعب وألغاز',175,2,6,''),
     ('madih','الشيخ مديح','رعب وحكاية',220,2,6,'ورث الضريح، وفتح كتاب ملعون، ونفذ الوصايا… لحد ما اتحبست روحه هنا. معاكم ساعة واحدة تاخدوا فيها قراركم.'),
   ]),
 'paradox': dict(
   name='Paradox Escape', city='القاهرة الجديدة · ون جولدن سكوير',
   tel='+201050802800', wa='201050802800',
   address='ون جولدن سكوير، القاهرة الجديدة', hours='يوميًا ٤ عصرًا – ١ بعد منتصف الليل',
   domain='paradox-escape-demo.surge.sh', logo='paradox/art/logo.png', code='PDX',
   rooms=[
     ('sabrina','Sabrina','رعب · مطاردة',275,4,8,'Dr. Sabrina vanished from the school one day and never came back. Three students went to her house to check on her and found her cursed. The note that breaks the curse is locked in her school lab, and you have one hour to bring it back.'),
     ('marionettes','Marionettes','رعب · إنقاذ',275,4,8,'The theatre’s fame never came from the puppeteer’s skill. Every puppet was once a visitor like you. Get in, save the last victim before the show ends, and get out without being seen.'),
     ('alcatraz','Alcatraz','رعب · سجن',300,4,10,'John Anglin rebuilt the prison that broke him and fills it with his own victims. No one has escaped his grip yet. You have sixty minutes to prove him wrong.'),
     ('rose','Rose','رعب · أسرار',275,4,8,'The house still remembers the girl with the red rose. After the night of the fire only whispers were left, and each bloom hides a secret with a price.'),
   ]),
}

POS = {
 'trapped': {'curfew':'p-tr','hide':'p-bl','nightmare':'p-br','ripper':'p-mr','panic':'p-br',
             'gate':'p-tl','mansion':'p-tr','room666':'p-tr','madih':'p-tr'},
 'paradox': {'sabrina':'p-bl','marionettes':'p-tl','alcatraz':'p-tr','rose':'p-br'},
}

EXTRA_CSS = """
/* ---------- price pill: per-room placement, never over poster text or a face ---------- */
.price-tag.p-tl{top:6px;left:6px;right:auto;transform:none}
.price-tag.p-tr{top:6px;right:6px;left:auto;transform:none}
.price-tag.p-bl{top:auto;bottom:28px;left:6px;right:auto;transform:none}
.price-tag.p-br{top:auto;bottom:28px;right:6px;left:auto;transform:none}
.price-tag.p-ml{top:50%;left:6px;right:auto;transform:translateY(-50%)}
.price-tag.p-mr{top:50%;right:6px;left:auto;transform:translateY(-50%)}
/* ---------- venue cards: their own poster, no drawn door ---------- */
.door .art{transition:transform 1.7s cubic-bezier(.25,.6,.18,1),filter 1.3s ease}
.door.advance .art{transform:translateZ(82px) scale(1.18);filter:brightness(.62)}
.door .sill{background:linear-gradient(180deg,#0000,#0a0604e6 42%)}
.hero-art{aspect-ratio:auto;display:block;height:auto}
.hero-img{position:static;width:100%;height:auto;display:block}
.door-logo{width:70%;height:auto;aspect-ratio:auto;object-fit:contain;padding:7px 9px;border-radius:9px;
  background:#f4e7d2;filter:none;box-shadow:0 0 0 2px #e8c27473,0 0 26px #ffc9783d,0 8px 20px #000c}
"""

def build(key, v):
    out = os.path.join(OUT, key)
    if os.path.isdir(out): shutil.rmtree(out)
    os.makedirs(os.path.join(out,'live','audio'), exist_ok=True)
    for f in ['eye.jpg','wall-bg.jpg']:
        shutil.copy(os.path.join(SRC,'live',f), os.path.join(out,'live',f))
    for f in ['door-open.mp3','music.mp3']:
        shutil.copy(os.path.join(SRC,'live','audio',f), os.path.join(out,'live','audio',f))
    shutil.copy(os.path.join(ART, v['logo']), os.path.join(out,'live','logo.png'))
    for r in v['rooms']:
        shutil.copy(os.path.join(ART, key, 'art', r[0]+'.jpg'), os.path.join(out,'live','base-'+r[0]+'.jpg'))

    html = open(os.path.join(SRC,'index.html'), encoding='utf-8').read()
    n = len(v['rooms'])

    reps = [
      ('<title>Doors Egypt · الإسكندرية</title>', '<title>%s · %s</title>' % (v['name'], v['city'])),
      ('<img class="door-logo" src="live/logo.jpg" alt="Doors Egypt" />',
       '<img class="door-logo" src="live/logo.png" alt="%s" />' % v['name']),
      ('<div style="flex:1"><b>Doors Egypt</b><span>احجز غرفتك من موبايلك</span></div>',
       '<div style="flex:1"><b>%s</b><span>%s · احجز غرفتك من موبايلك</span></div>' % (v['name'], v['city'])),
      ('<p class="notice">نموذج تجريبي: الأسعار والمواعيد هنا أمثلة للعرض، مش أسعار ولا مواعيد Doors Egypt الحقيقية.</p>',
       '<p class="notice">نموذج تجريبي: المواعيد هنا أمثلة للعرض، والسعر معروض كنموذج — مش حجز حقيقي ولا تأكيد ميعاد عند %s.</p>' % v['name']),
      ('    <img class="poster" src="live/poster.jpg" alt="Doors Egypt — الأربع غرف" />\n', ''),
      ('<p class="cf-lead">٤ غرف · ٦٠ دقيقة · ٧ شارع النهضة، كفر عبده، رشدي</p>',
       '<p class="cf-lead">%d غرف · ٦٠ دقيقة · %s</p>' % (n, v['address'])),
      ('<p>٧ شارع النهضة، كفر عبده، رشدي، الإسكندرية<br/>تليفون: 01069000073</p>',
       '<p>%s<br/>%s<br/>تليفون: %s</p>' % (v['address'], v['hours'], v['tel'].replace('+20','0'))),
      ('مفيش أي ميعاد محجوز فعليًا عند Doors Egypt.', 'مفيش أي ميعاد محجوز فعليًا عند %s.' % v['name']),
      ('<p class="foot">Doors Egypt · نموذج تجريبي من إعداد إنسلنت</p>',
       '<p class="foot">%s · نموذج تجريبي من إعداد إنسلنت</p>' % v['name']),
      ("""      <div class="step"><div class="step-label"><b>3</b> عدد الأفراد</div>
        <div class="players"><button class="pbtn" id="minus">−</button><span class="pcount" id="pcount">4</span><button class="pbtn" id="plus">+</button>
          <span style="font-size:12px;color:#ffffff8c">من 2 لـ 6</span></div></div>""",
       """      <div class="step"><div class="step-label"><b>3</b> عدد الأفراد</div>
        <div class="players"><button class="pbtn" id="minus">−</button><span class="pcount" id="pcount">4</span><button class="pbtn" id="plus">+</button>
          <span style="font-size:12px;color:#ffffff8c" id="plabel">من 2 لـ 6</span></div></div>"""),
      ('.foot{margin:14px 0 0;font-size:11px;line-height:1.7;color:#ffffff73;text-align:center}',
       '.foot{margin:14px 0 0;font-size:11px;line-height:1.7;color:#ffffff73;text-align:center}' + EXTRA_CSS),
    ]
    for old,new in reps:
        assert old in html, 'MISS: ' + old[:70]
        html = html.replace(old,new,1)

    # phones
    html = html.replace('https://wa.me/201069000073', 'https://wa.me/'+v['wa'])
    html = html.replace('tel:+201069000073', 'tel:'+v['tel'])
    assert '201069000073' not in html and '01069000073' not in html

    html = html.replace("const code = 'DRS-'", "const code = '%s-'" % v['code'])
    assert 'DRS-' not in html

    # drop the old client's invented character SVGs (dead code, never rendered)
    html = re.sub(r"const ART = \{.*?\n\};\n\nconst HAND = `.*?`;\n\n(?=/\* ---------- data)", "", html, count=1, flags=re.S)
    assert 'const ART' not in html and 'const HAND' not in html

    # ROOMS array
    rooms_js = 'const ROOMS = [\n'
    for (rid,name,kind,price,mn,mx,tag) in v['rooms']:
        rooms_js += '  { id:%s, name:%s, kind:%s, price:%d, min:%d, max:%d, tag:%s },\n' % (
            json.dumps(rid, ensure_ascii=False), json.dumps(name, ensure_ascii=False),
            json.dumps(kind, ensure_ascii=False), price, mn, mx, json.dumps(tag, ensure_ascii=False))
    rooms_js += '];'
    html = re.sub(r"const ROOMS = \[.*?\n\];", rooms_js, html, count=1, flags=re.S)
    assert "id:'area51'" not in html

    focus = 'const FOCUS = { %s };' % ', '.join('%s:[50,46]' % r[0] for r in v['rooms'])
    html = re.sub(r"const FOCUS = \{[^}]*\};", focus, html, count=1)
    hinge = 'const HINGE = { %s };' % ', '.join('%s:0' % r[0] for r in v['rooms'])
    html = re.sub(r"const HINGE = \{[^}]*\};", hinge, html, count=1)
    assert 'area51' not in html and 'zodiac' not in html and 'mummy' not in html

    pill_js = 'const PILL = %s;' % json.dumps(POS[key])
    html = html.replace("const HINGE = {", pill_js + "\nconst HINGE = {", 1)

    grid_js = """grid.innerHTML = ROOMS.map(r=>`
  <div class="cell">
  <button class="door" data-id="${r.id}" aria-label="اطرق باب ${r.name}" style="--ox:${FOCUS[r.id][0]}%;--oy:${FOCUS[r.id][1]}%">
    <img class="art" src="live/base-${r.id}.jpg" alt="${r.name}" />
    <span class="price-tag ${PILL[r.id]||''}">${r.price} ج.م</span>
    <span class="sill">${r.name}</span>
  </button>
  </div>`).join('');"""
    html = re.sub(r"grid\.innerHTML = ROOMS\.map\(r=>`.*?\)\.join\(''\);", lambda m: grid_js, html, count=1, flags=re.S)
    assert 'leaf3d' not in html.split('/* ---------- build corridor')[1][:2000]

    # room screen: hero = their poster, facts from data, per-room players
    old_open = """function openRoom(id){
  current = ROOMS.find(r=>r.id===id) || ROOMS[0];
  document.getElementById('roomImg').src = 'live/hero-'+current.id+'.jpg';
  document.getElementById('roomKind').textContent = current.kind;
  document.getElementById('roomName').textContent = current.name;
  document.getElementById('roomTag').textContent = current.tag;
  document.getElementById('roomPrice').innerHTML = `${current.price} ج.م للفرد <small>(سعر تجريبي)</small>`;
  document.getElementById('roomFacts').innerHTML = current.facts.map(f=>`<span>${f}</span>`).join('');"""
    new_open = """function openRoom(id){
  current = ROOMS.find(r=>r.id===id) || ROOMS[0];
  document.getElementById('roomImg').src = 'live/base-'+current.id+'.jpg';
  document.getElementById('roomKind').textContent = current.kind;
  document.getElementById('roomName').textContent = current.name;
  const tg = document.getElementById('roomTag');
  tg.textContent = current.tag || '';
  tg.style.display = current.tag ? '' : 'none';
  document.getElementById('roomPrice').innerHTML = `${current.price} ج.م للفرد <small>(سعر تجريبي)</small>`;
  document.getElementById('roomFacts').innerHTML = ['60 دقيقة', `من ${current.min} لـ ${current.max} أفراد`].map(f=>`<span>${f}</span>`).join('');
  document.getElementById('plabel').textContent = `من ${current.min} لـ ${current.max}`;
  state.players = current.min;"""
    assert old_open in html
    html = html.replace(old_open, new_open, 1)

    html = html.replace("document.getElementById('plus').addEventListener('click',()=>{ state.players=Math.min(6,state.players+1); paintSummary(); });",
                        "document.getElementById('plus').addEventListener('click',()=>{ state.players=Math.min(current.max,state.players+1); paintSummary(); });")
    html = html.replace("document.getElementById('minus').addEventListener('click',()=>{ state.players=Math.max(2,state.players-1); paintSummary(); });",
                        "document.getElementById('minus').addEventListener('click',()=>{ state.players=Math.max(current.min,state.players-1); paintSummary(); });")

    open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(html)
    open(os.path.join(out,'CNAME'),'w').write(v['domain'] + '\n')
    print(key, 'built', len(html), 'bytes', n, 'rooms', sum(os.path.getsize(os.path.join(dp,f)) for dp,_,fs in os.walk(out) for f in fs)//1024, 'KB')

for k,v in VENUES.items():
    build(k,v)

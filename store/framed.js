const {chromium}=require('playwright');const fs=require('fs');
const C={he:["היום במבט אחד","לוח עברי ולועזי","התאריכים הקרובים ותזכורות","יומן פרטי, רק בטלפון","המנהג שלך, ההגדרות שלך"],
en:["Your day at a glance","Hebrew & civil calendar","Upcoming dates & reminders","A private journal, on your phone","Your custom, your settings"],
fr:["La journée en un coup d’œil","Calendrier hébraïque et civil","Dates à venir et rappels","Un carnet privé, sur le téléphone","Votre coutume, vos réglages"],
es:["El día de un vistazo","Calendario hebreo y civil","Próximas fechas y recordatorios","Un diario privado, en el teléfono","Su costumbre, sus ajustes"]};
const S={he:["חינם · פרטי · בלי פרסומות","נידה, שבעה נקיים, ליל טבילה ועונות","בנוסח דיסקרטי, בלי מילה מזהה","בלי חשבון ובלי שרת","ספרדי, אשכנזי או חב״ד"],
en:["Free · Private · No ads","Niddah days, seven clean days, mikvah night, onot","Discreet wording, nothing identifying","No account, no server","Sephardi, Ashkenazi or Chabad"],
fr:["Gratuit · Privé · Sans publicité","Nidda, sept jours propres, soir du mikvé, onot","Formulation discrète, rien d’identifiable","Sans compte, sans serveur","Séfarade, ashkénaze ou ‘Habad"],
es:["Gratis · Privado · Sin publicidad","Nidá, siete días limpios, noche de la mikve, onot","Texto discreto, nada que lo identifique","Sin cuenta, sin servidor","Sefardí, ashkenazí o Jabad"]};
const src=(l,i)=>l==='es'?`/tmp/claude-0/s/321560850611/scratchpad/es/play-${i}.png`:`/home/user/maayan/store/screenshots/${l}/play-phone/`+fs.readdirSync(`/home/user/maayan/store/screenshots/${l}/play-phone`).sort()[i-1];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const F=fs.readdirSync('/home/user/maayan/fonts').filter(f=>/rubik/i.test(f)).map(f=>`@font-face{font-family:R;src:url(file:///home/user/maayan/fonts/${f});font-weight:300 900${/hebrew/i.test(f)?';unicode-range:U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F':''}}`).join('');
for(const l of Object.keys(C))for(let i=1;i<=5;i++){
fs.writeFileSync("t.html",`<meta charset=utf8><style>${F}
body{margin:0;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(160deg,#e2457f 0%,#b8206f 48%,#7a2590 100%);font-family:R,sans-serif;color:#fff;text-align:center;direction:${l==='he'?'rtl':'ltr'}}
h1{margin:0;padding:120px 70px 0;font-size:${C[l][i-1].length>26?72:84}px;font-weight:800;line-height:1.12;letter-spacing:-.5px}
p{margin:26px 70px 0;font-size:40px;font-weight:500;opacity:.92;line-height:1.3}
.ph{position:absolute;left:120px;top:470px;width:840px;border-radius:64px 64px 0 0;overflow:hidden;box-shadow:0 40px 90px rgba(40,0,50,.45);border:12px solid rgba(255,255,255,.28);border-bottom:0;box-sizing:border-box}
img{display:block;width:100%}</style><h1>${C[l][i-1]}</h1><p>${S[l][i-1]}</p><div class=ph><img src="file://${src(l,i)}"></div>`);await p.goto("file://"+process.cwd()+"/t.html");await p.waitForLoadState("networkidle");await p.evaluate(()=>document.fonts.ready);
await p.waitForTimeout(350);await p.screenshot({path:`${l}-${i}.png`})}
await b.close()})()

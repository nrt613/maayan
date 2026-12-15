#!/usr/bin/env node
/* דף הצגה כללי של מעיין (לא לרב מסוים): present/haskama/maayan-daf.pdf (שני עמודי A4).
 * הרצה:  node present/haskama/screens.js he   (צילומי מסך עדכניים)
 *        node present/haskama/build.js        (haskama.html ו-maayan-daf.pdf; עם --png גם תצוגה מקדימה)
 * המספרים (בדיקות, השוואות, עמודים) נכונים ליום הבנייה; לעדכן אם המנוע או המסמכים השתנו.
 */
"use strict";
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");
const DIR = __dirname;

const ic = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
const I = {
  offline: ic('<path d="M12 20h.01"/><path d="M8.5 16.429a5 5 0 0 1 7 0"/><path d="M5 12.859a10 10 0 0 1 5.17-2.69"/><path d="M19 12.859a10 10 0 0 0-2.007-1.523"/><path d="M2 8.82a15 15 0 0 1 4.177-2.643"/><path d="M22 8.82a15 15 0 0 0-11.288-3.764"/><path d="m2 2 20 20"/>'),
  phone: ic('<rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/>'),
  scale: ic('<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>'),
  book: ic('<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>'),
  bell: ic('<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>'),
  hide: ic('<path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"/><path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68"/><path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61"/><line x1="2" x2="22" y1="2" y2="22"/>'),
  search: ic('<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>'),
  file: ic('<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>'),
  heart: ic('<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>'),
  globe: ic('<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>'),
  check: ic('<path d="M20 6 9 17l-5-5"/>'),
};

const SITE = "https://nrt613.github.io/maayan/";
// פרטי קשר: ברירת מחדל בלי שם וטלפון (המאגר ציבורי). לעותק אישי: HASKAMA_SIGN="שם|טלפון|מייל" HASKAMA_OUT=/path/file.pdf
const SIGN = (process.env.HASKAMA_SIGN || "ליצירת קשר|natan.taieb@gmail.com").split("|");
const OUT_PDF = process.env.HASKAMA_OUT || path.join(DIR, "maayan-daf.pdf");
const link = (href, text) => `<a href="${href}" dir="ltr">${text || href.replace(/^https:\/\//, "")}</a>`;

const need = [
  ["לא כולם בקיאים", "ציבורים רחבים מבקשים לשמור על טהרת המשפחה, ואינם בקיאים בפרטי ההלכות."],
  ["ההלכות מרובות בפרטים", "הפסק טהרה, בדיקות, שבעה נקיים, ליל טבילה ועונות פרישה, וכל אחד מהם בזמנו."],
  ["נדרש ליווי", "כלי שמראה לאישה בכל יום היכן היא עומדת ומה עליה לעשות עכשיו, ומפנה אותה לרב בכל ספק."],
];

const steps = [
  ["nid", "ראייה", "האישה רושמת, והשעה קובעת אם העונה יום או לילה."],
  ["nid", "ימי המתנה", "היום המוקדם להפסק, ארבעה או חמישה ימים לפי המנהג."],
  ["cln", "הפסק טהרה", "תזכורת לפני השקיעה. מעיין אינה רושמת הפסק מעצמה."],
  ["cln", "שבעה נקיים", "״יום 5 מתוך 7״, ובדיקת בוקר וערב בכל יום."],
  ["mik", "ליל טבילה", "המועד, בצאת הכוכבים, ורשימת הכנות לטבילה."],
  ["sep", "עונות פרישה", "עונה בינונית, עונת החודש, הפלגה ואור זרוע, לפי המנהג."],
];

const shots = [
  ["today", "מסך ״היום״", "איפה היא עומדת, ומה הצעד הבא"],
  ["calendar", "לוח עברי", "כל המחזור בתמונה אחת"],
  ["method", "״המנהג שלי״", "נבחר בכניסה הראשונה"],
  ["dates", "מועדים ותזכורות", "כל מועד, עם השעה שלו"],
];

const caution = [
  "<b>אינה פוסקת הלכה.</b> במקום של ספק היא אינה מכריעה בשקט: היא כותבת ״יש לשאול רב״, ומציינת מה היא עושה בינתיים.",
  "<b>אינה רושמת דבר מעצמה.</b> הפסק טהרה ובדיקה נרשמים רק בידי האישה, ושבעה נקיים נספרים רק מהפסק שנרשם.",
  "<b>אינה מחשבת בלי מנהג.</b> עד שהאישה בוחרת את מנהגה, אין שום חישוב. וכל הגדרה ניתנת לשינוי ״לפי הוראת הרב״.",
  "<b>מקרבת אל הרב.</b> ״דוח לבירור״ מסכם למורה ההוראה את הרישומים, המועדים והשאלות, כדי שהשאלה תגיע אליו מדויקת.",
];

const plus = [
  ["offline", "בלי אינטרנט כלל", "האפליקציה המותקנת אינה מתחברת לרשת; באנדרואיד אין לה אפילו הרשאת אינטרנט."],
  ["phone", "היומן נשאר במכשיר בלבד", "בלי הרשמה, בלי חשבון ובלי שרת. אף אחד, גם לא מפתחי האפליקציה, אינו יכול לראות את הרישומים."],
  ["book", "לפי המנהג של כל בית", "ספרדי (מרן הרב עובדיה יוסף זצ״ל או הבן איש חי), אשכנזי (רגיל או כרתי ופלתי) וחב״ד."],
  ["bell", "תזכורת לפני הזמן, לא אחריו", "לפי השקיעה וצאת הכוכבים במקומה: הפסק ובדיקת ערב שעה לפני השקיעה, עונת לילה לפני השקיעה."],
  ["hide", "צניעות ופרטיות", "נוסח התזכורת הוא ״תזכורת אישית״ בלבד. נעילה בקוד או בטביעת אצבע, וכפתור להסתרת היומן."],
  ["search", "שקיפות", "ליד כל מועד כתוב הכלל שעליו הוא נשען, כך שהאישה ומורה ההוראה יודעים מניין הוא בא."],
  ["heart", "חינם, ובלי פרסומות", "בלי תשלום, בלי רכישות ובלי שום פרסומת. אין במסך דבר מלבד היומן."],
  ["globe", "ארבע שפות", "עברית, אנגלית, צרפתית וספרדית, לקהילות בארץ ובתפוצות."],
];

const html = `<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<title>מעיין · יומן טהרת המשפחה</title>
<style>
@font-face{font-family:"Rubik";src:url("../../fonts/rubik-hebrew.woff2") format("woff2");font-weight:300 900;unicode-range:U+0307-0308,U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F}
@font-face{font-family:"Rubik";src:url("../../fonts/rubik-latin.woff2") format("woff2");font-weight:300 900;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212,U+FEFF,U+FFFD}
@font-face{font-family:"Frank";src:url("fonts/frank-ruhl-libre-hebrew-500-normal.woff2") format("woff2");font-weight:500}
@font-face{font-family:"Frank";src:url("fonts/frank-ruhl-libre-hebrew-700-normal.woff2") format("woff2");font-weight:700}
@font-face{font-family:"Frank";src:url("fonts/frank-ruhl-libre-hebrew-900-normal.woff2") format("woff2");font-weight:900}
@page{size:A4;margin:0}
:root{
  --paper:#fdfbf8;--surface:#fff;--line:#eadfe4;--ink:#231a20;--muted:#665b64;--faint:#958a93;
  --accent:#b8336a;--deep:#7c1f47;--plum:#3a1028;--soft:#fbeef3;--gold:#b08a4a;
  --nid:#e5484d;--cln:#7a6cf2;--mik:#14a39e;--sep:#d9901f;
}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;background:#cfc6cb;font-family:"Rubik",system-ui,sans-serif;color:var(--ink);font-size:10.4pt;line-height:1.5}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;background:var(--paper);padding:11mm 15mm 13mm;margin:0 auto 8mm;break-after:page;display:flex;flex-direction:column}
@media print{body{background:none}.page{margin:0}}
.page::before{content:"";position:absolute;inset:5.5mm;border:.35mm solid var(--gold);opacity:.45;border-radius:2mm;pointer-events:none}
p{margin:0;text-wrap:pretty}
b{font-weight:600}
a{color:var(--deep);text-decoration:none;unicode-bidi:isolate}
h2{font-family:"Frank","Rubik",serif;font-weight:700;font-size:17pt;line-height:1.2;margin:0 0 3mm;color:var(--plum);display:flex;align-items:center;gap:3mm}
h2::after{content:"";flex:1;height:.3mm;background:linear-gradient(to left,var(--gold),transparent);opacity:.6}
.bsd{position:absolute;top:8.5mm;right:15mm;font-family:"Frank",serif;font-size:10pt;color:var(--muted)}
.foot{position:absolute;bottom:7.5mm;left:15mm;right:15mm;display:flex;justify-content:space-between;font-size:7.6pt;color:var(--faint)}

/* שער */
.mast{display:flex;align-items:center;gap:7mm;margin:4mm 0 4.5mm}
.mast img{width:25mm;height:25mm;border-radius:6mm;box-shadow:0 2mm 6mm rgb(184 51 106 / .28)}
.mast h1{font-family:"Frank",serif;font-weight:900;font-size:43pt;line-height:1;margin:0;color:var(--accent)}
.mast .sub{font-family:"Frank",serif;font-weight:500;font-size:16pt;margin-top:1.5mm;color:var(--plum)}
.mast .to{margin-inline-start:auto;text-align:left;font-size:9pt;color:var(--muted);line-height:1.6}
.mast .to b{display:block;font-family:"Frank",serif;font-size:11.5pt;color:var(--plum);font-weight:700}
.lead{font-size:11.6pt;line-height:1.6;padding:3.6mm 5mm;background:var(--soft);border-radius:3mm;border-inline-start:1.1mm solid var(--accent)}
.sec{margin-top:5.2mm}
.p2 .sec{margin-top:6mm}
.p2 h2{margin-bottom:2.2mm;font-size:15.5pt}

.need{display:grid;grid-template-columns:repeat(3,1fr);gap:3.5mm}
.need div{background:var(--surface);border:.25mm solid var(--line);border-radius:3mm;padding:3mm 3.6mm}
.need b{display:block;font-size:11pt;color:var(--deep);margin-bottom:.8mm}
.need span{font-size:9.4pt;color:var(--muted);line-height:1.45;display:block}
.aim{margin-top:3mm;font-size:10.8pt;text-align:center;color:var(--plum)}

.path{display:grid;grid-template-columns:repeat(6,1fr);gap:2.4mm;list-style:none;margin:0;padding:0}
.path li{background:var(--surface);border-radius:2.6mm;border:.25mm solid var(--line);border-top:1.2mm solid var(--c);padding:2.2mm 2.4mm 2.6mm}
.path .no{font-size:7.6pt;font-weight:700;color:var(--c)}
.path b{display:block;font-size:10.4pt;line-height:1.25;margin:.2mm 0 1mm}
.path span{font-size:8.3pt;line-height:1.4;color:var(--muted);display:block}
.nid{--c:var(--nid)}.cln{--c:var(--cln)}.mik{--c:var(--mik)}.sep{--c:var(--sep)}

.shots{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm;margin-top:auto;padding-top:5mm}
.shot{text-align:center}
.shot .ph{border:1.1mm solid #2a2026;border-radius:5.2mm;overflow:hidden;box-shadow:0 2.5mm 7mm rgb(60 20 40 / .20);background:#fff;line-height:0}
.shot img{width:100%;display:block}
.shot b{display:block;margin-top:2.6mm;font-size:10.2pt;color:var(--plum)}
.shot span{font-size:8.6pt;color:var(--muted)}

/* עמוד 2 */
.caution{background:linear-gradient(135deg,#8e2452,#5a1638);color:#fff;border-radius:4mm;padding:4mm 6mm 4.4mm;margin-top:1mm}
.caution h3{font-family:"Frank",serif;font-size:16pt;font-weight:700;margin:0 0 2.2mm;display:flex;align-items:center;gap:2.6mm}
.caution h3 svg{width:6.4mm;height:6.4mm;color:#f3d9a4}
.caution .why{font-size:9.8pt;opacity:.86;margin-bottom:2.6mm}
.caution ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:2mm 7mm}
.caution li{position:relative;padding-inline-start:5.4mm;font-size:9.5pt;line-height:1.45}
.caution li svg{position:absolute;right:0;top:.9mm;width:3.6mm;height:3.6mm;color:#f3d9a4;stroke-width:3}
.caution li b{color:#fff;font-weight:600}

.intro{font-size:10.2pt;color:var(--muted);margin:-1.4mm 0 3mm}
.plus{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm 4mm}
.plus div{display:grid;grid-template-columns:9.4mm 1fr;gap:3mm;align-items:start;background:var(--surface);border:.25mm solid var(--line);border-radius:3mm;padding:2.2mm 3.2mm}
.plus svg{width:9.4mm;height:9.4mm;padding:2.1mm;border-radius:2.6mm;background:var(--soft);color:var(--accent)}
.plus b{display:block;font-size:10.8pt;color:var(--plum);line-height:1.3}
.plus span{display:block;font-size:9pt;color:var(--muted);line-height:1.4;margin-top:.3mm}

.nums{display:grid;grid-template-columns:1fr 1.35fr 1fr;gap:4mm;text-align:center}
.nums div{padding:0 3mm;border-inline-start:.25mm solid var(--line);display:flex;align-items:center;gap:3mm;text-align:start}
.nums div:first-child{border:0}
.nums b{display:block;font-family:"Frank",serif;font-weight:700;font-size:17pt;line-height:1.1;color:var(--accent);white-space:nowrap}
.nums span{font-size:8.8pt;color:var(--muted);line-height:1.35;display:block}

.links{display:grid;grid-template-columns:1fr 24mm;gap:6mm;align-items:center;background:var(--surface);border:.25mm solid var(--line);border-radius:3mm;padding:2.8mm 5mm}
.links table{border-collapse:collapse;width:100%}
.links td{padding:.6mm 0;font-size:9.2pt;vertical-align:baseline}
.links td:first-child{color:var(--ink);font-weight:500;white-space:nowrap;padding-inline-end:4mm}
.links td:last-child{text-align:left;font-size:8.6pt}
.links .note{font-size:8.2pt;color:var(--faint);margin-top:1.4mm}
.qr{text-align:center;font-size:7.6pt;color:var(--muted);line-height:1.35}
.qr svg,.qr img{width:22mm;height:22mm;display:block;margin:0 auto 1.2mm}

.ask{margin-top:6.5mm;display:grid;grid-template-columns:1fr auto;gap:8mm;align-items:center;border:.4mm solid var(--gold);border-radius:3mm;padding:4.2mm 6mm;background:#fffdf7}
.ask p{font-size:11pt;line-height:1.6}
.ask .sig{text-align:left;font-size:9pt;color:var(--muted);line-height:1.6;white-space:nowrap}
.ask .sig b{font-family:"Frank",serif;font-size:12pt;color:var(--plum);display:block}
</style>
</head>
<body>

<section class="page">
  <div class="bsd">בס״ד</div>
  <header class="mast">
    <img src="../../brand/out/icon-512.png" alt="">
    <div>
      <h1>מעיין</h1>
      <div class="sub">יומן טהרת המשפחה · פשוט, פרטי ומדויק</div>
    </div>
    <div class="to"><b>דף הצגה</b>כסלו תשפ״ז</div>
  </header>

  <p class="lead"><b>מעיין</b> היא אפליקציה חינמית שמלווה את האישה בשמירת טהרת המשפחה, שלב אחר שלב. בכל יום היא מראה לה היכן היא עומדת ומה עליה לעשות עכשיו, מחשבת את המועדים לפי מנהגה, ומזכירה לה בזמן. האפליקציה המותקנת פועלת <b>בלי אינטרנט כלל</b>, והיומן נשאר רק במכשיר של האישה. <b>היא אינה באה במקום מורה ההוראה, אלא מפנה אליו.</b></p>

  <div class="sec">
    <h2>הצורך</h2>
    <div class="need">${need.map(n => `<div><b>${n[0]}</b><span>${n[1]}</span></div>`).join("")}</div>
    <p class="aim">מעיין מלווה את האישה לאורך כל התהליך, <b>שלב אחר שלב, בשפתה ולפי מנהגה.</b></p>
  </div>

  <div class="sec">
    <h2>מה מעיין עושה</h2>
    <ol class="path">${steps.map((s, i) => `<li class="${s[0]}"><span class="no">${i + 1}</span><b>${s[1]}</b><span>${s[2]}</span></li>`).join("")}</ol>
  </div>

  <div class="shots">${shots.map(s => `<figure class="shot" style="margin:0"><div class="ph"><img src="screens/${s[0]}.png" alt=""></div><b>${s[1]}</b><span>${s[2]}</span></figure>`).join("")}</div>
  <div class="foot"><span>מעיין · יומן טהרת המשפחה</span><span>1 / 2</span></div>
</section>

<section class="page p2">
  <div class="caution">
    <h3>${I.scale}כלי עזר, לא פוסק</h3>
    <ul>${caution.map(c => `<li>${I.check}${c}</li>`).join("")}</ul>
  </div>

  <div class="sec">
    <h2>מה מייחד את מעיין</h2>
    <div class="plus">${plus.map(p => `<div>${I[p[0]]}<p><b>${p[1]}</b><span>${p[2]}</span></p></div>`).join("")}</div>
  </div>

  <div class="sec">
    <h2>דיוק שנבדק</h2>
    <div class="nums">
      <div><b>146</b><span>בדיקות קבועות של החישוב, וכולן עוברות</span></div>
      <div><b>181,229</b><span>השוואות של הלוח וזמני השמש מול חישוב עצמאי, בלי כישלון</span></div>
      <div><b>99</b><span>עמודי מפרט: כל כלל, לפי כל מנהג, לבדיקת תלמידי חכמים</span></div>
    </div>
  </div>

  <div class="sec">
    <h2>לעיון ולניסיון</h2>
    <div class="links">
      <div>
        <table>
          <tr><td>לניסיון מיידי, בכל טלפון ומחשב</td><td>${link(SITE)}</td></tr>
          <tr><td>התקנה באנדרואיד</td><td>${link("https://github.com/nrt613/maayan/releases/latest")}</td></tr>
          <tr><td>התקנה במחשב, בלי אינטרנט</td><td>${link(SITE + "download/Maayan-Setup.exe")}</td></tr>
          <tr><td>מדיניות הפרטיות</td><td>${link(SITE + "privacy.html")}</td></tr>
        </table>
        <p class="note">אפשר להתחיל ב״יומן לדוגמה״, בלי להזין דבר. ב-Google Play האפליקציה בבדיקה סגורה, וב-App Store בהכנה. המפרט ההלכתי המלא יימסר ברצון לכל רב שיבקש לבדוק.</p>
      </div>
      <a class="qr" href="${SITE}">${fs.readFileSync(path.join(DIR, "qr.svg"), "utf8")}לסריקה:<br>האפליקציה</a>
    </div>
  </div>

  <div class="ask">
    <p>מעיין היא כלי עזר לרישום ולתכנון, ואינה באה במקום מורה הוראה. <b>היא חינמית, בלי פרסומות ובלי רכישות, ונבנתה לזיכוי הרבים.</b></p>
    <div class="sig"><b>${SIGN[0]}</b>${SIGN.slice(1).join("<br>")}</div>
  </div>
  <div class="foot"><span>מעיין · יומן טהרת המשפחה</span><span>2 / 2</span></div>
</section>

</body>
</html>
`;

(async () => {
  // עותק אישי (HASKAMA_SIGN) לא נכתב לתיקיית המאגר, כדי שפרטים אישיים לא ייכנסו ל-git
  const out = path.join(DIR, process.env.HASKAMA_SIGN ? ".haskama-personal.html" : "haskama.html");
  fs.writeFileSync(out, html);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await page.goto("file://" + out);
  await page.evaluate(() => document.fonts.ready);
  // כל עמוד חייב להיכנס בדף אחד בלי גלישה
  const over = await page.evaluate(() => [...document.querySelectorAll(".page")].map(p => {
    const b = p.getBoundingClientRect(), foot = p.querySelector(".foot").getBoundingClientRect();
    let max = 0; p.querySelectorAll(":scope > *:not(.foot):not(.bsd)").forEach(e => { max = Math.max(max, e.getBoundingClientRect().bottom); });
    return { scroll: p.scrollHeight - p.clientHeight, gapToFootPx: Math.round(foot.top - max), h: Math.round(b.height) };
  }));
  console.log("fit:", JSON.stringify(over));
  if (over.some(o => o.scroll > 1 || o.gapToFootPx < 4)) console.warn("אזהרה: תוכן גולש מהעמוד");
  await page.pdf({ path: OUT_PDF, format: "A4", printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  if (process.argv.includes("--png")) {
    const pages = await page.$$(".page");
    for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: path.join(process.argv[process.argv.indexOf("--png") + 1] || DIR, `preview-${i + 1}.png`) });
  }
  await browser.close();
  if (process.env.HASKAMA_SIGN) fs.unlinkSync(out);
  console.log("ok", OUT_PDF);
})().catch(e => { console.error(e); process.exit(1); });

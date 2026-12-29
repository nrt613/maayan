#!/usr/bin/env python3
"""Builds the public site pages v/<lang>/index.html, the topic pages v/<lang>/<slug>/index.html (texts in v/topics.py) and /sitemap.xml. Run: python3 v/build.py"""
import html, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from topics import SLUGS, TS, T as TOPICS
PHONE = "972586667780"; PHONE_SHOW = "058-666-7780"; MAIL = "natan.taieb@gmail.com"
BASE = "https://nrt613.github.io/maayan"

L = {
"he": dict(dir="rtl", name="מעיין", title="מעיין – יומן טהרת המשפחה",
  desc="חינם, פרטי, בלי פרסומות. הכול נשאר בטלפון.",
  nav=["מה יש במעיין", "פרטיות", "שאלות", "יצירת קשר"], get="להורדה בחינם",
  h1="יומן טהרת המשפחה, פרטי לגמרי", lede="מעיין רושמת, מחשבת ומזכירה: הפסק טהרה, שבעה נקיים, ליל הטבילה ועונות הפרישה. בחינם, בלי פרסומות, והכול נשאר בטלפון שלך.",
  store="Google Play לאנדרואיד", iphone="באייפון: נפתח בספארי ומתווסף למסך הבית",
  f_h="מה יש במעיין",
  feats=[("היום במבט אחד", "איזה יום בשבעה הנקיים, מה הבדיקה הבאה ומתי. בלי לספור ובלי לחשב לבד."),
         ("לוח עברי ולועזי", "ימי הראייה, השבעה הנקיים, ליל הטבילה ועונות הפרישה מסומנים על לוח אחד."),
         ("תזכורות דיסקרטיות", "לבדיקות, להפסק טהרה ולעונות. ההתראה נקראת ״תזכורת אישית״, בלי אף מילה מזהה.")],
  more_h="ועוד",
  more=["עונת החודש, הפלגה ועונה בינונית, לפי המנהג שבוחרים: ספרדי, אשכנזי או חב״ד", "אפשר לשנות כל הגדרה לפי הוראת הרב",
        "זמני שקיעה וצאת הכוכבים לפי המקום שלך, כולל נסיעות", "נעילה בקוד, בטביעת אצבע או בזיהוי פנים",
        "רשימת הכנות לטבילה", "גיבוי מוצפן בסיסמה והעברה לטלפון אחר", "וידג׳ט דיסקרטי למסך הבית באנדרואיד", "עברית, אנגלית, צרפתית וספרדית"],
  v_h="דקה אחת על מעיין", v_alt="הסרטון לא מתנגן? פתיחה במסך מלא",
  p_h="היומן שלך נשאר אצלך", p="אין חשבון ואין שרת. מעיין לא שולחת מידע לאף אחד, לא מגבה לענן ולא מציגה פרסומות. אפשר למחוק את כל הנתונים בלחיצה אחת.",
  r_h="מעיין אינה פוסקת הלכה", r="מעיין היא כלי עזר לרישום ולתכנון. במקום של ספק היא מסמנת ״יש לשאול רב״ ואינה מכריעה. בכל שאלה פונים לרב. ההתראות תלויות בהגדרות הטלפון ועלולות להתעכב, ולכן אין להסתמך עליהן לבדן.",
  q_h="שאלות נפוצות",
  faq=[("זה באמת בחינם?", "כן. אין תשלום, אין רכישות בתוך האפליקציה ואין פרסומות."),
       ("יש גרסה לאייפון?", "כן, דרך הדפדפן: פותחים את מעיין בספארי, לוחצים על כפתור השיתוף ובוחרים ״הוספה למסך הבית״. כפתור ההורדה בדף הזה מראה את השלבים."),
       ("באילו שפות?", "עברית, אנגלית, צרפתית וספרדית."),
       ("מי רואה את מה שאני רושמת?", "אף אחד. הרישומים נשמרים רק בטלפון שלך, ואפשר לנעול את האפליקציה בקוד."),
       ("מה קורה כשמחליפים טלפון?", "יוצרים באפליקציה קובץ גיבוי מוצפן בסיסמה, ופותחים אותו בטלפון החדש."),
       ("מצאתי טעות או שחסר משהו", "נשמח לשמוע. אפשר לכתוב בטופס שבתחתית הדף.")],
  s_h="רוצה לספר על מעיין?", s="בלניות, מדריכות כלות וכל מי שמלווה נשים: אפשר לשלוח את הדף הזה בלחיצה.",
  s_btn="שיתוף בוואטסאפ", s_copy="העתקת הקישור", copied="הקישור הועתק", s_text="מעיין – יומן טהרת המשפחה. חינם, פרטי, בלי פרסומות:",
  c_h="יצירת קשר", c="הערה, שאלה, הצעה לתיקון או רצון לעזור בהפצה. כותבים כאן, וההודעה נפתחת מוכנה בוואטסאפ או במייל.",
  c_name="שם (לא חובה)", c_topic="נושא", topics=["הערה או הצעה לתיקון", "שאלה על האפליקציה", "רוצה לעזור בהפצה", "אחר"],
  c_msg="ההודעה", c_wa="שליחה בוואטסאפ", c_mail="שליחה במייל", c_need="כדאי לכתוב כמה מילים לפני השליחה.", c_direct="או ישירות:", owner="נתן טאייב",
  foot_priv="מדיניות פרטיות", foot_app="פתיחת מעיין בדפדפן", pre="מעיין"),
"fr": dict(dir="ltr", name="Maayan", title="Maayan – Pureté familiale",
  desc="Application gratuite, sans publicité. Tout reste sur le téléphone.",
  nav=["Fonctions", "Confidentialité", "Questions", "Contact"], get="Télécharger gratuitement",
  h1="Le carnet de pureté familiale, entièrement privé", lede="Maayan note, calcule et rappelle : hefsek tahara, sept jours propres, soir du mikvé et onot de séparation. Gratuit, sans publicité, et tout reste sur votre téléphone.",
  store="Google Play pour Android", iphone="Sur iPhone : s’ouvre dans Safari et s’ajoute à l’écran d’accueil",
  f_h="Ce que fait Maayan",
  feats=[("La journée en un coup d’œil", "Le jour en cours des sept jours propres, la prochaine bedika et son heure. Sans compter ni calculer soi-même."),
         ("Calendrier hébraïque et civil", "Les jours de niddah, les sept jours propres, le soir du mikvé et les onot de séparation sur un seul calendrier."),
         ("Rappels discrets", "Pour les bedikot, le hefsek tahara et les onot. La notification s’intitule « Rappel personnel », sans aucun mot révélateur.")],
  more_h="Et aussi",
  more=["Veset ha’hodech, haflaga et ona beinonit, selon la coutume choisie : séfarade, ashkénaze ou ‘Habad", "Chaque réglage peut être modifié selon la décision de votre Rav",
        "Heures du coucher du soleil et de la sortie des étoiles selon votre lieu, voyages compris", "Verrouillage par code, empreinte ou reconnaissance faciale",
        "Liste de préparation au mikvé", "Sauvegarde chiffrée par mot de passe et transfert vers un autre téléphone", "Widget discret pour l’écran d’accueil sur Android", "Français, hébreu, anglais et espagnol"],
  v_h="Maayan en une minute", v_alt="La vidéo ne démarre pas ? L’ouvrir en plein écran",
  p_h="Votre carnet reste chez vous", p="Pas de compte, pas de serveur. Maayan n’envoie aucune information à personne, ne sauvegarde rien dans le cloud et n’affiche aucune publicité. Toutes les données s’effacent en un geste.",
  r_h="Maayan ne remplace pas un Rav", r="Maayan est un outil de suivi et de planification. En cas de doute, l’application indique « Demander à un Rav » et ne tranche pas. Pour toute question, on consulte un Rav. Les notifications dépendent des réglages du téléphone et peuvent être retardées : il ne faut pas s’y fier uniquement.",
  q_h="Questions fréquentes",
  faq=[("Est-ce vraiment gratuit ?", "Oui. Aucun paiement, aucun achat dans l’application, aucune publicité."),
       ("Existe-t-il une version iPhone ?", "Oui, par le navigateur : on ouvre Maayan dans Safari, on touche le bouton Partager, puis « Sur l’écran d’accueil ». Le bouton de téléchargement de cette page montre les étapes."),
       ("En quelles langues ?", "Français, hébreu, anglais et espagnol."),
       ("Qui voit ce que je note ?", "Personne. Les données restent uniquement sur votre téléphone, et l’application peut être verrouillée par un code."),
       ("Et si je change de téléphone ?", "On crée dans l’application un fichier de sauvegarde chiffré par mot de passe, puis on l’ouvre sur le nouveau téléphone."),
       ("J’ai trouvé une erreur ou il manque quelque chose", "Écrivez-nous avec le formulaire en bas de page.")],
  s_h="Faire connaître Maayan", s="Responsables de mikvé, madrikhot kala et toute personne qui accompagne des femmes : cette page se partage en un geste.",
  s_btn="Partager sur WhatsApp", s_copy="Copier le lien", copied="Lien copié", s_text="Maayan – carnet de pureté familiale. Gratuit, privé, sans publicité :",
  c_h="Contact", c="Une remarque, une question, une correction à proposer ou l’envie d’aider à faire connaître l’application. Écrivez ici : le message s’ouvre, prêt à envoyer, dans WhatsApp ou par e-mail.",
  c_name="Nom (facultatif)", c_topic="Sujet", topics=["Remarque ou correction", "Question sur l’application", "Je souhaite aider à la diffuser", "Autre"],
  c_msg="Message", c_wa="Envoyer par WhatsApp", c_mail="Envoyer par e-mail", c_need="Écrivez quelques mots avant d’envoyer.", c_direct="Ou directement :", owner="Natan Taieb",
  foot_priv="Politique de confidentialité", foot_app="Ouvrir Maayan dans le navigateur", pre="Maayan"),
"en": dict(dir="ltr", name="Maayan", title="Maayan – Taharat HaMishpacha diary",
  desc="Free, private, no ads. Everything stays on your phone.",
  nav=["Features", "Privacy", "Questions", "Contact"], get="Download free",
  h1="A family-purity diary that stays completely private", lede="Maayan logs, calculates and reminds: hefsek tahara, the seven clean days, mikveh night and onot perisha. Free, with no ads, and everything stays on your phone.",
  store="Google Play for Android", iphone="On iPhone: opens in Safari and is added to the Home Screen",
  f_h="What Maayan does",
  feats=[("Today at a glance", "Which of the seven clean days it is, the next bedikah and its time. No counting or calculating by hand."),
         ("Hebrew and civil calendar", "Niddah days, the seven clean days, mikveh night and onot perisha, all marked on one calendar."),
         ("Discreet reminders", "For bedikot, hefsek tahara and onot. The notification reads “Personal reminder”, with no identifying word.")],
  more_h="Also included",
  more=["Veset hachodesh, haflagah and onah beinonit, following the custom you choose: Sephardi, Ashkenazi or Chabad", "Any setting can be adjusted per your rabbi's ruling",
        "Sunset and nightfall for your location, including trips", "Lock with a PIN, fingerprint or face recognition",
        "Mikveh preparation checklist", "Password-encrypted backup and transfer to a new phone", "Discreet home-screen widget on Android", "English, Hebrew, French and Spanish"],
  v_h="Maayan in one minute", v_alt="Video not playing? Open it full screen",
  p_h="Your diary stays with you", p="No account and no server. Maayan sends nothing to anyone, is not backed up to the cloud and shows no ads. You can delete all your data with one tap.",
  r_h="Maayan does not issue halachic rulings", r="Maayan is a tool for keeping records and planning. Where there is doubt it shows “Ask a rabbi” and does not decide. For any question, consult a rabbi. Notifications depend on your phone's settings and may be delayed, so do not rely on them alone.",
  q_h="Common questions",
  faq=[("Is it really free?", "Yes. No payment, no in-app purchases and no ads."),
       ("Is there an iPhone version?", "Yes, through the browser: open Maayan in Safari, tap the Share button and choose “Add to Home Screen”. The download button on this page shows the steps."),
       ("Which languages?", "English, Hebrew, French and Spanish."),
       ("Who can see what I log?", "No one. Your records are kept only on your phone, and the app can be locked with a PIN."),
       ("What if I change phones?", "Create a password-encrypted backup file in the app and open it on the new phone."),
       ("I found a mistake or something is missing", "Please write to us with the form at the bottom of this page.")],
  s_h="Help others find Maayan", s="Mikveh attendants, kallah teachers and anyone who guides women: this page can be shared in one tap.",
  s_btn="Share on WhatsApp", s_copy="Copy link", copied="Link copied", s_text="Maayan – a taharat hamishpacha diary. Free, private, no ads:",
  c_h="Contact", c="A comment, a question, a correction to suggest or an offer to help spread the word. Write here and the message opens, ready to send, in WhatsApp or email.",
  c_name="Name (optional)", c_topic="Subject", topics=["Comment or correction", "Question about the app", "I would like to help share it", "Other"],
  c_msg="Message", c_wa="Send by WhatsApp", c_mail="Send by email", c_need="Please write a few words before sending.", c_direct="Or directly:", owner="Natan Taieb",
  foot_priv="Privacy policy", foot_app="Open Maayan in the browser", pre="Maayan"),
"es": dict(dir="ltr", name="Maayan", title="Maayan – Diario de pureza familiar",
  desc="Gratis, privado, sin publicidad. Todo queda en el teléfono.",
  nav=["Funciones", "Privacidad", "Preguntas", "Contacto"], get="Descargar gratis",
  h1="El diario de pureza familiar, totalmente privado", lede="Maayan anota, calcula y recuerda: hefsek tahará, siete días limpios, noche de la mikve y onot de separación. Gratis, sin publicidad, y todo queda en su teléfono.",
  store="Google Play para Android", iphone="En iPhone: se abre en Safari y se añade a la pantalla de inicio",
  f_h="Qué hace Maayan",
  feats=[("El día de un vistazo", "Qué día de los siete días limpios es, cuál es la próxima bedicá y a qué hora. Sin contar ni calcular a mano."),
         ("Calendario hebreo y civil", "Los días de nidá, los siete días limpios, la noche de la mikve y las onot de separación, en un solo calendario."),
         ("Recordatorios discretos", "Para las bedicot, el hefsek tahará y las onot. La notificación se llama «Recordatorio personal», sin ninguna palabra que la identifique.")],
  more_h="Y además",
  more=["Veset hajódesh, haflagá y oná beinonit, según la costumbre elegida: sefardí, ashkenazí o Jabad", "Cada ajuste se puede cambiar según la indicación de su Rav",
        "Horas de la puesta del sol y de la salida de las estrellas según su lugar, también en viajes", "Bloqueo con código, huella o reconocimiento facial",
        "Lista de preparación para la mikve", "Copia de seguridad cifrada con contraseña y traspaso a otro teléfono", "Widget discreto para la pantalla de inicio en Android", "Español, hebreo, inglés y francés"],
  v_h="Maayan en un minuto", v_alt="¿El vídeo no se reproduce? Abrirlo en pantalla completa",
  p_h="Su diario se queda con usted", p="Sin cuenta y sin servidor. Maayan no envía información a nadie, no guarda nada en la nube y no muestra publicidad. Todos los datos se pueden borrar con un toque.",
  r_h="Maayan no sustituye a un Rav", r="Maayan es una herramienta de registro y planificación. En caso de duda, la aplicación indica «Consultar a un Rav» y no decide. Ante cualquier pregunta se consulta a un Rav. Las notificaciones dependen de los ajustes del teléfono y pueden retrasarse: no hay que confiar solo en ellas.",
  q_h="Preguntas frecuentes",
  faq=[("¿De verdad es gratis?", "Sí. Sin pagos, sin compras dentro de la aplicación y sin publicidad."),
       ("¿Hay versión para iPhone?", "Sí, por el navegador: se abre Maayan en Safari, se toca el botón Compartir y se elige «Añadir a pantalla de inicio». El botón de descarga de esta página muestra los pasos."),
       ("¿En qué idiomas?", "Español, hebreo, inglés y francés."),
       ("¿Quién ve lo que anoto?", "Nadie. Los datos quedan solo en su teléfono, y la aplicación se puede bloquear con un código."),
       ("¿Y si cambio de teléfono?", "Se crea en la aplicación un archivo de copia de seguridad cifrado con contraseña y se abre en el teléfono nuevo."),
       ("Encontré un error o falta algo", "Escríbanos con el formulario al final de la página.")],
  s_h="Dar a conocer Maayan", s="Encargadas de mikve, madrijot de novias y toda persona que acompaña a mujeres: esta página se comparte con un toque.",
  s_btn="Compartir por WhatsApp", s_copy="Copiar el enlace", copied="Enlace copiado", s_text="Maayan – diario de pureza familiar. Gratis, privado, sin publicidad:",
  c_h="Contacto", c="Un comentario, una pregunta, una corrección o el deseo de ayudar a difundir la aplicación. Escriba aquí: el mensaje se abre, listo para enviar, en WhatsApp o por correo.",
  c_name="Nombre (opcional)", c_topic="Asunto", topics=["Comentario o corrección", "Pregunta sobre la aplicación", "Quiero ayudar a difundirla", "Otro"],
  c_msg="Mensaje", c_wa="Enviar por WhatsApp", c_mail="Enviar por correo", c_need="Escriba unas palabras antes de enviar.", c_direct="O directamente:", owner="Natan Taieb",
  foot_priv="Política de privacidad", foot_app="Abrir Maayan en el navegador", pre="Maayan"),
}
XFAQ = {
"he": [("מעיין היא גם לוח וסתות?", "כן. מעיין מחשבת ומציגה את עונות הפרישה: עונת החודש, הפלגה ועונה בינונית, לפי המנהג שבוחרים. כל הגדרה אפשר לשנות לפי הוראת הרב."),
       ("מעיין מחשבת שבעה נקיים וליל טבילה?", "כן. אחרי רישום הפסק טהרה, מעיין מציגה את היום הנוכחי בשבעה הנקיים, מזכירה את הבדיקות ומסמנת את ליל הטבילה בלוח."),
       ("לאיזה מנהג מעיין מתאימה?", "בכניסה הראשונה בוחרים מנהג: ספרדי, אשכנזי או חב״ד. במקום של ספק מעיין מפנה לשאול רב."),
       ("מעיין מתאימה לכלה לפני החתונה?", "כן. אפשר להתחיל להשתמש בה כבר בתקופת ההדרכה, ויש בה גם רשימת הכנות לטבילה.")],
"fr": [("Maayan calcule-t-elle les onot (veset) ?", "Oui. Maayan calcule et affiche les onot de séparation : veset ha’hodech, haflaga et ona beinonit, selon la coutume choisie. Chaque réglage peut être modifié selon la décision de votre Rav."),
       ("Maayan calcule-t-elle les sept jours propres et le soir du mikvé ?", "Oui. Après le hefsek tahara, Maayan indique le jour en cours des sept jours propres, rappelle les bedikot et marque le soir du mikvé sur le calendrier."),
       ("Pour quelle coutume ?", "À la première ouverture, on choisit sa coutume : séfarade, ashkénaze ou ‘Habad. En cas de doute, Maayan renvoie vers un Rav."),
       ("Maayan convient-elle à une kala avant le mariage ?", "Oui. On peut commencer à l’utiliser pendant la préparation au mariage, et elle contient aussi une liste de préparation au mikvé.")],
"en": [("Is Maayan also a veset (onot) calculator?", "Yes. Maayan calculates and shows the onot perisha: veset hachodesh, haflagah and onah beinonit, following the custom you choose. Any setting can be adjusted per your rabbi's ruling."),
       ("Does Maayan count the seven clean days and mikvah night?", "Yes. After a hefsek tahara, Maayan shows which of the seven clean days it is, reminds you of the bedikot and marks mikvah night on the calendar."),
       ("Which customs does Maayan follow?", "On first use you choose your custom: Sephardi, Ashkenazi or Chabad. Where there is doubt, Maayan directs you to ask a rabbi."),
       ("Is Maayan suitable for a kallah before her wedding?", "Yes. It can be used from the kallah-class stage, and it also includes a mikvah preparation checklist.")],
"es": [("¿Maayan calcula también las onot (veset)?", "Sí. Maayan calcula y muestra las onot de separación: veset hajódesh, haflagá y oná beinonit, según la costumbre elegida. Cada ajuste se puede cambiar según la indicación de su Rav."),
       ("¿Maayan cuenta los siete días limpios y la noche de la mikve?", "Sí. Después del hefsek tahará, Maayan muestra qué día de los siete días limpios es, recuerda las bedicot y marca la noche de la mikve en el calendario."),
       ("¿Para qué costumbre?", "Al abrirla por primera vez se elige la costumbre: sefardí, ashkenazí o Jabad. En caso de duda, Maayan remite a un Rav."),
       ("¿Maayan sirve para una novia antes de la boda?", "Sí. Se puede empezar a usar durante la preparación para la boda, y también incluye una lista de preparación para la mikve.")],
}
RAV = {'he': 'הרב אברהם גלדנדר עבר על מעיין ועל החישובים שלה ואישר אותה.', 'en': 'Rav Avraham Geldander has reviewed Maayan and its calculations and approves it.', 'fr': 'Le Rav Avraham Geldander a examiné Maayan et ses calculs et l’approuve.', 'es': 'El Rav Avraham Geldander ha revisado Maayan y sus cálculos y la aprueba.'}
for _l in L: L[_l]["rav"] = RAV[_l]
for _l in L: L[_l]["faq"] = L[_l]["faq"][:-1] + XFAQ[_l] + L[_l]["faq"][-1:]

NAMES = {"he": "עברית", "fr": "Français", "en": "English", "es": "Español"}
e = html.escape

CSS = r'''
/* Direction: "the spring". Brand plum on tinted paper; the one loud element is the hero, where the phone rises out of water rings. Everything after it is quiet. */
@font-face{font-family:Rubik;src:url("../../fonts/rubik-hebrew.woff2") format("woff2");font-weight:300 900;font-display:swap;unicode-range:U+0590-05FF,U+200C-2010,U+20AA,U+FB1D-FB4F}
@font-face{font-family:Rubik;src:url("../../fonts/rubik-latin.woff2") format("woff2");font-weight:300 900;font-display:swap;unicode-range:U+0000-00FF,U+2000-206F}
:root{--paper:oklch(98% 0.008 350);--band:oklch(95.5% 0.018 350);--ink:oklch(24% 0.05 340);--mute:oklch(45% 0.04 340);--line:oklch(88% 0.02 350);
 --plum:#8e2452;--deep:#7a2590;--grad:linear-gradient(135deg,#e2457f,#b8206f 55%,#7a2590);--on:#fff;--onmute:oklch(95% 0.03 350);
 --r-s:10px;--r-m:18px;--r-l:36px;--z-bar:10}
*{box-sizing:border-box}
html{scroll-behavior:smooth;overflow-x:hidden}
body{margin:0;font-family:Rubik,system-ui,sans-serif;font-weight:400;font-size:17px;line-height:1.7;color:var(--ink);background:var(--paper)}
[dir=ltr] body,body[dir=ltr]{line-height:1.6}
img,video{max-width:100%;display:block}
a{color:var(--plum)}
h1,h2,h3{margin:0;line-height:1.15;font-weight:800;text-wrap:balance}
h1{font-size:clamp(2.2rem,8.5vw,3.9rem)}
h2{font-size:clamp(1.7rem,5.5vw,2.5rem)}
h3{font-size:1.3rem}
p{margin:0}
.wrap{max-width:1080px;margin-inline:auto;padding-inline:20px}
:focus-visible{outline:3px solid var(--plum);outline-offset:3px;border-radius:4px}
.hero :focus-visible,.video :focus-visible{outline-color:var(--on)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:12px 26px;border-radius:var(--r-m);font:inherit;font-weight:700;font-size:1.08rem;text-decoration:none;border:2px solid transparent;cursor:pointer;transition:transform .15s ease-out}
.btn:active{transform:scale(.97)}
.btn.light{background:var(--on);color:var(--plum)}
.btn.dark{background:var(--grad);color:var(--on)}
.btn.line{background:transparent;color:var(--plum);border-color:var(--plum)}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn{transition:none}}

.bar{position:sticky;top:0;z-index:var(--z-bar);background:var(--paper);border-bottom:1px solid var(--line)}
.bar .wrap{display:flex;align-items:center;gap:14px;min-height:60px}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:1.25rem;color:var(--plum);text-decoration:none;margin-inline-end:auto}
.brand img{width:36px;height:36px;border-radius:9px}
.bar nav{display:none;gap:22px}
.bar nav a{color:var(--ink);text-decoration:none;font-weight:500}
.bar .btn{min-height:44px;padding:8px 16px;font-size:1rem}
.langs{display:flex;gap:2px}
.langs a{min-width:44px;min-height:44px;display:inline-flex;align-items:center;justify-content:center;color:var(--mute);text-decoration:none;font-size:.9rem;font-weight:500}
.langs a[aria-current]{color:var(--plum);font-weight:800}
@media (min-width:900px){.bar nav{display:flex}}
@media (max-width:420px){.bar .btn{display:none}}

.hero{background:var(--grad);color:var(--on);overflow:hidden;position:relative}
.hero .wrap{display:grid;gap:36px;padding-block:52px 0;position:relative}
.hero p.ravline{margin-top:14px;font-weight:600;font-size:1rem;color:var(--on);max-width:32em;padding-inline-start:12px;border-inline-start:3px solid rgba(255,255,255,.55)}
.hero p.lede{font-size:1.15rem;color:var(--onmute);max-width:32em;margin-top:18px}
.cta{margin-top:26px;display:flex;flex-direction:column;gap:10px;align-items:flex-start}
.cta small{color:var(--onmute);font-size:.92rem;line-height:1.5}
.stage{position:relative;display:flex;justify-content:center;min-height:380px}
.rings{position:absolute;inset-inline:-40%;bottom:-150px;height:420px;pointer-events:none}
.rings i{position:absolute;left:50%;top:50%;border:1.5px solid rgb(255 255 255 / .28);border-radius:50%;transform:translate(-50%,-50%)}
.rings i:nth-child(1){width:42%;height:22%}.rings i:nth-child(2){width:62%;height:38%}.rings i:nth-child(3){width:82%;height:58%}.rings i:nth-child(4){width:104%;height:82%}
.phone{position:relative;width:min(270px,70vw);border-radius:var(--r-l) var(--r-l) 0 0;border:9px solid #2a1030;border-bottom:0;overflow:hidden;background:#fff;margin-bottom:-2px}
.phone img{width:100%;height:auto;aspect-ratio:600/900;object-fit:cover;object-position:top}
@media (min-width:860px){.hero .wrap{grid-template-columns:1.15fr .85fr;align-items:end;padding-block:84px 0}.hero .copy{padding-bottom:84px}.stage{min-height:480px}.phone{width:310px}}

section{padding-block:60px}
@media (min-width:860px){section{padding-block:104px}}
.feat{display:grid;gap:26px;align-items:center;padding-block:28px}
.feat .shot{justify-self:center;width:min(250px,66vw);border-radius:28px;border:7px solid var(--ink);overflow:hidden;background:#fff}
.feat .shot img{width:100%;height:auto;aspect-ratio:600/1000;object-fit:cover;object-position:top}
.feat p{color:var(--mute);margin-top:10px;max-width:30em;font-size:1.08rem}
@media (min-width:760px){.feat{grid-template-columns:1fr 1fr;gap:64px;padding-block:44px}.feat:nth-of-type(even) .shot{order:2}}
.more{margin-top:44px;border-top:2px solid var(--ink);padding-top:26px}
.more ul{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:0 44px}
.more li{padding-block:13px;border-bottom:1px solid var(--line)}
@media (min-width:760px){.more ul{grid-template-columns:1fr 1fr}}

.video{background:var(--grad);color:var(--on)}
.video .wrap{display:grid;gap:28px;justify-items:center;text-align:center}
.video video{width:min(330px,82vw);aspect-ratio:9/16;border-radius:var(--r-m);background:#7a2590}

.vlink{color:var(--on);font-size:1rem;padding-block:10px}
.vbox{position:relative;display:grid}
.vplay{position:absolute;inset:0;display:grid;place-items:center;background:none;border:0;cursor:pointer;border-radius:var(--r-m)}
.vplay span{width:84px;height:84px;border-radius:50%;background:rgba(255,255,255,.94);box-shadow:0 8px 28px rgba(0,0,0,.28);display:grid;place-items:center}
.vplay span::after{content:"";margin-inline-start:6px;border-style:solid;border-width:16px 0 16px 26px;border-color:transparent transparent transparent #b8206f}
[dir=rtl] .vplay span::after{margin-inline-start:0;margin-inline-end:-6px}
.vbox.on .vplay{display:none}
.vbox.bad+.vlink{font-weight:700;text-decoration:underline;font-size:1.1rem}
.privacy{background:var(--band)}
.privacy h2{font-size:clamp(2rem,7.5vw,3.5rem);color:var(--plum);max-width:14em}
.privacy p{font-size:1.2rem;max-width:34em;margin-top:20px}
.rav{border-inline-start:5px solid var(--plum);padding-inline-start:20px;margin-top:52px;max-width:40em}
.rav h3{margin-bottom:8px}
.rav p{color:var(--mute);font-size:1rem}

.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;font-weight:700;font-size:1.1rem;padding-block:18px;min-height:52px;list-style:none;display:flex;justify-content:space-between;gap:16px;align-items:center}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-size:1.5rem;font-weight:400;color:var(--plum);line-height:1}
.faq details[open] summary::after{content:"–"}
.faq details p{padding-bottom:20px;color:var(--mute);max-width:38em}
.faq h2{margin-bottom:18px}

.share{background:var(--band)}
.share p{max-width:34em;margin-top:12px}
.row{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px;align-items:center}
.status{color:var(--mute);font-size:.95rem}

.contact .wrap{display:grid;gap:30px}
.contact p.intro{color:var(--mute);margin-top:12px;max-width:34em}
form{display:grid;gap:16px;max-width:560px}
label{display:grid;gap:6px;font-weight:500}
input,select,textarea{font:inherit;color:var(--ink);background:#fff;border:1.5px solid var(--line);border-radius:var(--r-s);padding:12px 14px;min-height:50px;width:100%}
textarea{min-height:150px;resize:vertical}
.err{color:oklch(45% 0.17 25);font-weight:500;min-height:1.5em}
.direct{color:var(--mute);font-size:1rem}
.direct a{display:inline-block;padding-block:8px;margin-inline-end:14px}
@media (min-width:860px){.contact .wrap{grid-template-columns:.8fr 1.2fr;gap:64px}}

footer{border-top:1px solid var(--line);padding-block:30px 44px;color:var(--mute);font-size:.95rem}
footer .wrap{display:flex;flex-wrap:wrap;gap:8px 26px;align-items:center}
footer a{color:var(--mute);padding-block:10px}

/* Topic pages (v/<lang>/<slug>/) and the list of links to them on the landing page. Quiet: same paper, same type, no new colours. */
.topics ul{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:0 44px}
.topics li{padding-block:14px;border-bottom:1px solid var(--line)}
.topics li a{display:inline-block;font-weight:700;font-size:1.1rem;padding-block:6px}
.topics li span{display:block;color:var(--mute);font-size:1rem}
.topics .back{display:inline-block;margin-top:22px;padding-block:10px;font-weight:500}
@media (min-width:760px){.topics ul{grid-template-columns:1fr 1fr}}
.hero.thero .wrap{display:block;padding-block:40px 48px}
.thero h1{font-size:clamp(1.9rem,7vw,3.1rem);max-width:17em}
.crumb{font-size:.95rem;color:var(--onmute);margin-bottom:14px}
.crumb a{color:var(--on);display:inline-block;padding-block:10px}
.art .wrap{max-width:780px}
.art h2{font-size:clamp(1.4rem,4.8vw,1.9rem);margin-top:48px}
.art h2:first-child{margin-top:0}
.art p,.art ol,.art ul{margin:14px 0 0;max-width:38em}
.art ol,.art ul{padding-inline-start:1.35em}
.art li{margin-top:8px}
.art li::marker{color:var(--plum);font-weight:700}
.art+.faq{padding-top:0}
.faq.tfaq .wrap,.topics.rel .wrap{max-width:780px}
.end{background:var(--band)}
.end .wrap{max-width:780px}
.end p{max-width:34em;margin-top:12px}
.end small{display:block;color:var(--mute);font-size:.92rem;line-height:1.5;margin-top:12px}
@media (min-width:860px){.thero.hero .wrap{padding-block:64px 72px}.art,.tfaq,.rel,.end{padding-block:76px}}
'''

JS = r'''
(function(){var b=document.querySelector('.vbox');if(!b)return;var v=b.querySelector('video'),k=b.querySelector('.vplay');
function bad(){b.classList.add('on','bad')}
k.addEventListener('click',function(){b.classList.add('on');var p=v.play();if(p&&p.catch)p.catch(function(){v.muted=true;var q=v.play();if(q&&q.catch)q.catch(bad)})});
v.addEventListener('play',function(){b.classList.add('on')});
v.addEventListener('error',bad);var s=v.querySelector('source');if(s)s.addEventListener('error',bad);})();

(function(){
var C=__CFG__,$=function(i){return document.getElementById(i)};
var s=new URLSearchParams(location.search).get("s");
if(s&&/^[a-z0-9_-]{1,24}$/i.test(s))document.querySelectorAll("a[data-get]").forEach(function(a){a.href+="&s="+s});
$("wa-share").href="https://wa.me/?text="+encodeURIComponent(C.share+" "+C.url);
$("copy").addEventListener("click",function(){
  var done=function(){$("copied").textContent=C.copied};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(C.url).then(done,function(){$("copied").textContent=C.url});
  else $("copied").textContent=C.url;
});
function body(){
  var m=$("f-msg").value.trim(); if(!m){$("f-err").textContent=C.need;$("f-msg").focus();return null}
  $("f-err").textContent="";
  var n=$("f-name").value.trim();
  return C.pre+" – "+$("f-topic").value+"\n\n"+m+(n?"\n\n"+n:"");
}
$("send-wa").addEventListener("click",function(){var b=body();if(b)window.open("https://wa.me/"+C.phone+"?text="+encodeURIComponent(b),"_blank","noopener")});
$("send-mail").addEventListener("click",function(){var b=body();if(b)location.href="mailto:"+C.mail+"?subject="+encodeURIComponent(C.pre+" – "+$("f-topic").value)+"&body="+encodeURIComponent(b)});
$("form").addEventListener("submit",function(ev){ev.preventDefault()});
})();
'''

SEO = {
"he": ("מעיין – אפליקציה לטהרת המשפחה: שבעה נקיים, ליל טבילה ועונות | חינם",
       "אפליקציה חינמית לטהרת המשפחה: רישום הפסק טהרה ובדיקות, חישוב שבעה נקיים וליל הטבילה, עונות פרישה ותזכורות דיסקרטיות. פרטית, בלי פרסומות, והכול נשאר בטלפון.",
       ["אפליקציה לטהרת המשפחה", "לוח טהרת המשפחה", "חישוב שבעה נקיים", "ליל טבילה", "עונות פרישה", "לוח וסתות"]),
"fr": ("Maayan – application gratuite de pureté familiale (nidda, mikvé)",
       "Application gratuite de taharat hamichpa’ha : hefsek tahara, sept jours propres, soir du mikvé, onot de séparation et rappels discrets. Privée, sans publicité, tout reste sur le téléphone.",
       ["application pureté familiale", "calendrier nidda", "calendrier mikvé", "taharat hamichpa’ha", "sept jours propres"]),
"en": ("Maayan – free taharat hamishpacha app: niddah and mikvah calendar",
       "Free taharat hamishpacha (family purity) app: hefsek tahara, seven clean days, mikvah night, onot perisha and discreet reminders. Private, no ads, everything stays on your phone.",
       ["taharat hamishpacha app", "niddah calendar", "mikvah calendar", "family purity app", "seven clean days"]),
"es": ("Maayan – aplicación gratuita de pureza familiar (nidá, mikve)",
       "Aplicación gratuita de taharat hamishpajá: hefsek tahará, siete días limpios, noche de la mikve, onot de separación y recordatorios discretos. Privada, sin publicidad, todo queda en el teléfono.",
       ["aplicación pureza familiar", "calendario de nidá", "calendario mikve", "taharat hamishpajá", "siete días limpios"]),
}
KW = {"he": ["אפליקציה לטהרת המשפחה", "אפליקציית טהרת המשפחה", "לוח טהרת המשפחה", "יומן טהרת המשפחה", "לוח טהרה", "לוח וסתות", "חישוב וסתות", "מחשבון וסת", "עונות פרישה", "עונת החודש", "הפלגה", "עונה בינונית", "חישוב שבעה נקיים", "שבעה נקיים", "הפסק טהרה", "בדיקות", "ליל טבילה", "מחשבון ליל טבילה", "לוח מקווה", "מקווה", "נידה", "הלכות נידה", "תזכורת הפסק טהרה", "אפליקציה לכלה", "אפליקציה חינמית", "מעיין אפליקציה", "מנהג ספרדי", "מנהג אשכנזי", "חב״ד", "לוח מקווה חינם", "מעקב טהרה", "חישוב ליל טבילה", "זמני היום", "רשימת הכנות לטבילה"], "fr": ["application pureté familiale", "application taharat hamichpa’ha", "taharat hamichpa’ha", "pureté familiale", "calendrier nidda", "nidda", "niddah", "calendrier mikvé", "mikvé", "mikve", "calcul sept jours propres", "sept jours propres", "hefsek tahara", "bedikot", "soir du mikvé", "onot de séparation", "veset", "calendrier juif femme", "application juive gratuite", "application pour kala", "séfarade", "ashkénaze", "‘Habad", "Maayan application", "suivi mikvé", "dates du mikvé", "rappel mikvé", "liste de préparation au mikvé", "zmanim"], "en": ["taharat hamishpacha app", "taharas hamishpacha app", "family purity app", "niddah app", "niddah calendar", "nidda calendar", "mikvah calendar", "mikveh calendar", "mikvah app", "mikveh tracker", "seven clean days calculator", "shiva nekiim", "hefsek tahara", "bedikot", "bedikah reminder", "mikvah night", "onot perisha", "veset calculator", "onah beinonit", "haflagah", "Jewish period tracker", "kallah app", "free Jewish app", "Sephardi", "Ashkenazi", "Chabad", "Maayan app", "mikvah tracker", "mikveh calendar app", "mikvah dates", "mikvah night calculator", "mikvah reminder", "taharat hamishpachah", "vestos", "onot perishah", "zmanim", "mikvah preparation checklist", "Jewish family purity"], "es": ["aplicación pureza familiar", "aplicación taharat hamishpajá", "taharat hamishpajá", "pureza familiar", "calendario de nidá", "nidá", "nida", "calendario mikve", "mikve", "mikvé", "cálculo siete días limpios", "siete días limpios", "hefsek tahará", "bedicot", "noche de la mikve", "onot de separación", "veset", "calendario judío mujer", "aplicación judía gratis", "aplicación para novia", "sefardí", "ashkenazí", "Jabad", "Maayan aplicación", "seguimiento mikve", "fechas de la mikve", "recordatorio mikve", "lista de preparación para la mikve", "zmanim"]}
PLAY = "https://play.google.com/store/apps/details?id=io.github.nrt613.maayan"

def seo_head(lang, t, url):
    title, desc, kw = SEO[lang]
    kw = KW[lang]
    alts = "".join(f'<link rel="alternate" hreflang="{k}" href="{BASE}/v/{k}/">' for k in L) + f'<link rel="alternate" hreflang="x-default" href="{BASE}/v/en/">'
    app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": t["name"], "alternateName": ["Maayan", "מעיין"], "description": desc,
           "applicationCategory": "LifestyleApplication", "operatingSystem": "Android, iOS", "inLanguage": list(L), "url": url, "installUrl": PLAY,
           "image": f"{BASE}/v/media/card-{lang}.jpg", "screenshot": [f"{BASE}/v/media/shot-{lang}-{i}.jpg" for i in (1, 2, 3)], "keywords": ", ".join(kw),
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    ld = "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace("<", "\\u003c") + "</script>" for x in (app, faq))
    return f'<title>{e(title)}</title>\n<meta name="description" content="{e(desc)}">\n<meta name="keywords" content="{e(", ".join(kw))}">\n<link rel="canonical" href="{url}">\n{alts}\n{ld}'

def ld_json(*objs):
    return "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace("<", "\\u003c") + "</script>" for x in objs)

def topic_links(lang, up, skip=None):
    """List items linking to the topic pages of one language. up is the path from the current page to v/<lang>/."""
    return "".join(f'<li><a href="{up}{s}/">{e(TOPICS[lang][s]["link"][0])}</a><span>{e(TOPICS[lang][s]["link"][1])}</span></li>' for s in SLUGS if s != skip)

def block(b):
    if isinstance(b, str): return f"<p>{e(b)}</p>"
    if isinstance(b, tuple): return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in b[1]) + "</ul>"
    return "<ol>" + "".join(f"<li>{e(x)}</li>" for x in b) + "</ol>"

TOPIC_JS = r'''(function(){var s=new URLSearchParams(location.search).get("s");
if(s&&/^[a-z0-9_-]{1,24}$/i.test(s))document.querySelectorAll("a[data-get]").forEach(function(a){a.href+="&s="+s});})();'''

def topic_page(lang, slug):
    t, p, ts = L[lang], TOPICS[lang][slug], TS[lang]
    url, home = f"{BASE}/v/{lang}/{slug}/", f"{BASE}/v/{lang}/"
    get = f'../../../get/?l={lang}'
    langs = "".join(f'<a href="../../{k}/{slug}/" lang="{k}"{" aria-current=\"page\"" if k==lang else ""}>{n}</a>' for k, n in NAMES.items())
    alts = "".join(f'<link rel="alternate" hreflang="{k}" href="{BASE}/v/{k}/{slug}/">' for k in L) + f'<link rel="alternate" hreflang="x-default" href="{BASE}/v/en/{slug}/">'
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": ts["home"], "item": home},
        {"@type": "ListItem", "position": 2, "name": p["link"][0], "item": url}]}
    body = "".join(f"<h2>{e(h)}</h2>" + "".join(block(b) for b in blocks) for h, blocks in p["sections"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    return f'''<!doctype html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="canonical" href="{url}">
{alts}
{ld_json(faq_ld, crumb_ld)}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{e(t["name"])}">
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/v/media/card-{lang}.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../../../icons/icon-192.png">
<style>{CSS.replace("../../fonts/", "../../../fonts/")}</style>
</head>
<body dir="{t["dir"]}">
<div class="bar"><div class="wrap">
  <a class="brand" href="../"><img src="../../../icons/icon-192.png" alt="" width="36" height="36">{e(t["name"])}</a>
  <div class="langs">{langs}</div>
  <a class="btn dark" data-get href="{get}">{e(t["get"])}</a>
</div></div>
<main id="top">
<section class="hero thero" style="padding-block:0"><div class="wrap">
  <nav class="crumb" aria-label="{e(ts["home"])}"><a href="../">{e(t["title"])}</a></nav>
  <h1>{e(p["h1"])}</h1>
  <p class="lede">{e(p["lede"])}</p>
  <div class="cta"><a class="btn light" data-get href="{get}">{e(t["get"])}</a><small>{e(t["store"])}<br>{e(t["iphone"])}</small></div>
</div></section>
<section class="art"><div class="wrap">{body}</div></section>
<section class="faq tfaq"><div class="wrap"><h2>{e(ts["q_h"])}</h2>{faq}</div></section>
<section class="end"><div class="wrap">
  <h2>{e(ts["end_h"])}</h2><p>{e(ts["end_p"])}</p>
  <div class="row"><a class="btn dark" data-get href="{get}">{e(t["get"])}</a></div>
  <small>{e(t["store"])}<br>{e(t["iphone"])}</small>
</div></section>
<section class="topics rel"><div class="wrap"><h2>{e(ts["rel_h"])}</h2><ul>{topic_links(lang, "../", slug)}</ul><a class="back" href="../">{e(ts["back"])}</a></div></section>
</main>
<footer><div class="wrap"><span>{e(t["name"])}</span><a href="../../../privacy.html">{e(t["foot_priv"])}</a><a href="../../../">{e(t["foot_app"])}</a></div></footer>
<script>{TOPIC_JS}</script>
</body>
</html>
'''

def page(lang, t):
    url = f"{BASE}/v/{lang}/"
    get = f'../../get/?l={lang}'
    langs = "".join(f'<a href="../{k}/" lang="{k}"{" aria-current=\"page\"" if k==lang else ""}>{n}</a>' for k, n in NAMES.items())
    ids = ["features", "privacy", "questions", "contact"]
    nav = "".join(f'<a href="#{i}">{e(x)}</a>' for i, x in zip(ids, t["nav"]))
    feats = "".join(f'<div class="feat"><div class="shot"><img src="../media/shot-{lang}-{i}.jpg" alt="{e(t["name"] + " – " + h)}" width="600" height="1067"></div><div><h3>{e(h)}</h3><p>{e(p)}</p></div></div>' for i, (h, p) in enumerate(t["feats"], 1))
    more = "".join(f"<li>{e(x)}</li>" for x in t["more"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    video = f'<section class="video"><div class="wrap"><h2>{e(t["v_h"])}</h2><div class="vbox"><video controls playsinline preload="metadata" poster="../media/poster-{lang}.jpg?v=4"><source src="../media/maayan-{lang}.mp4?v=4" type="video/mp4"></video><button class="vplay" type="button" aria-label="{e(t["v_h"])}"><span></span></button></div><a class="vlink" href="../media/maayan-{lang}.mp4?v=4">{e(t["v_alt"])}</a></div></section>' if t["v_h"] else ""
    topics = "".join(f"<option>{e(x)}</option>" for x in t["topics"])
    cfg = json.dumps(dict(url=url, share=t["s_text"], copied=t["copied"], need=t["c_need"], phone=PHONE, mail=MAIL, pre=t["pre"]), ensure_ascii=False).replace("<", "\\u003c")
    return f'''<!doctype html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{seo_head(lang, t, url)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(t["name"])}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/v/media/card-{lang}.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../../icons/icon-192.png">
<style>{CSS}</style>
</head>
<body dir="{t["dir"]}">
<div class="bar"><div class="wrap">
  <a class="brand" href="#top"><img src="../../icons/icon-192.png" alt="" width="36" height="36">{e(t["name"])}</a>
  <nav>{nav}</nav>
  <div class="langs">{langs}</div>
  <a class="btn dark" data-get href="{get}">{e(t["get"])}</a>
</div></div>
<main id="top">
<section class="hero" style="padding-block:0"><div class="wrap">
  <div class="copy">
    <h1>{e(t["h1"])}</h1>
    <p class="lede">{e(t["lede"])}</p>
    <p class="ravline">{e(t["rav"])}</p>
    <div class="cta"><a class="btn light" data-get href="{get}">{e(t["get"])}</a><small>{e(t["store"])}<br>{e(t["iphone"])}</small></div>
  </div>
  <div class="stage"><div class="rings" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="phone"><img src="../media/shot-{lang}-1.jpg" alt="" width="600" height="1067"></div></div>
</div></section>
<section id="features"><div class="wrap">
  <h2>{e(t["f_h"])}</h2>
  {feats}
  <div class="more"><h3>{e(t["more_h"])}</h3><ul>{more}</ul></div>
</div></section>
{video}
<section class="privacy" id="privacy"><div class="wrap">
  <h2>{e(t["p_h"])}</h2><p>{e(t["p"])}</p>
  <div class="rav"><h3>{e(t["r_h"])}</h3><p><strong>{e(t["rav"])}</strong></p><p>{e(t["r"])}</p></div>
</div></section>
<section class="topics" id="topics" style="padding-bottom:0"><div class="wrap"><h2>{e(TS[lang]["land_h"])}</h2><ul>{topic_links(lang, "")}</ul></div></section>
<section class="faq" id="questions"><div class="wrap"><h2>{e(t["q_h"])}</h2>{faq}</div></section>
<section class="share"><div class="wrap">
  <h2>{e(t["s_h"])}</h2><p>{e(t["s"])}</p>
  <div class="row"><a class="btn dark" id="wa-share" target="_blank" rel="noopener" href="https://wa.me/">{e(t["s_btn"])}</a><button class="btn line" type="button" id="copy">{e(t["s_copy"])}</button><span class="status" id="copied" role="status"></span></div>
</div></section>
<section class="contact" id="contact"><div class="wrap">
  <div><h2>{e(t["c_h"])}</h2><p class="intro">{e(t["c"])}</p></div>
  <form id="form" novalidate>
    <label>{e(t["c_name"])}<input id="f-name" type="text" autocomplete="name" maxlength="80"></label>
    <label>{e(t["c_topic"])}<select id="f-topic">{topics}</select></label>
    <label>{e(t["c_msg"])}<textarea id="f-msg" maxlength="2000"></textarea></label>
    <div class="err" id="f-err" role="alert"></div>
    <div class="row" style="margin-top:0"><button class="btn dark" type="button" id="send-wa">{e(t["c_wa"])}</button><button class="btn line" type="button" id="send-mail">{e(t["c_mail"])}</button></div>
    <p class="direct">{e(t["c_direct"])} {e(t["owner"])}<br><a dir="ltr" href="tel:+{PHONE}">{PHONE_SHOW}</a><a dir="ltr" href="mailto:{MAIL}">{MAIL}</a></p>
  </form>
</div></section>
</main>
<footer><div class="wrap"><span>{e(t["name"])}</span><a href="../../privacy.html">{e(t["foot_priv"])}</a><a href="../../">{e(t["foot_app"])}</a></div></footer>
<script>{JS.replace("__CFG__", cfg)}</script>
</body>
</html>
'''

for lang, t in L.items():
    os.makedirs(os.path.join(HERE, lang), exist_ok=True)
    open(os.path.join(HERE, lang, "index.html"), "w", encoding="utf8").write(page(lang, t))
    for slug in SLUGS:
        os.makedirs(os.path.join(HERE, lang, slug), exist_ok=True)
        open(os.path.join(HERE, lang, slug, "index.html"), "w", encoding="utf8").write(topic_page(lang, slug))
    print("built", lang, "+", len(SLUGS), "topic pages")

# מפת האתר למנועי החיפוש
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for lang in L:
    sm.append(f"<url><loc>{BASE}/v/{lang}/</loc>" + "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{BASE}/v/{k}/"/>' for k in L) + "</url>")
for slug in SLUGS:
    for lang in L:
        sm.append(f"<url><loc>{BASE}/v/{lang}/{slug}/</loc>" + "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{BASE}/v/{k}/{slug}/"/>' for k in L) + "</url>")
sm.append("</urlset>")
open(os.path.join(HERE, "..", "sitemap.xml"), "w", encoding="utf8").write("\n".join(sm) + "\n")
print("built sitemap.xml")

"""Topic pages of the public site: v/<lang>/<slug>/index.html. Data only; rendered by v/build.py.

Every statement here describes what the app does and was checked against src/core.js, src/app.js and README.md.
The pages describe the app. They do not teach or decide halacha. Hebrew is the source; the other languages say the same thing.
Block types inside a section: a string is a paragraph, a list is numbered steps, ("ul", [...]) is a plain list.
"""

SLUGS = ["shiva-nekiim", "leil-tevila", "onot-prisha", "hefsek-tahara"]

# Shared strings per language
TS = {
"he": dict(home="מעיין", land_h="מה מעיין מחשבת ומזכירה", rel_h="עוד במעיין", back="לדף הראשי של מעיין", q_h="שאלות נפוצות",
  end_h="מעיין, בחינם ובלי פרסומות",
  end_p="אין חשבון ואין שרת: הרישומים נשמרים רק בטלפון. אפשר לנעול את האפליקציה בקוד ולגבות לקובץ מוצפן בסיסמה. בעברית, באנגלית, בצרפתית ובספרדית."),
"en": dict(home="Maayan", land_h="What Maayan calculates and reminds", rel_h="More in Maayan", back="Back to the Maayan main page", q_h="Common questions",
  end_h="Maayan is free, with no ads",
  end_p="No account and no server: the records are kept only on the phone. The app can be locked with a PIN and backed up to a password-encrypted file. In English, Hebrew, French and Spanish."),
"fr": dict(home="Maayan", land_h="Ce que Maayan calcule et rappelle", rel_h="Aussi dans Maayan", back="Retour à la page principale de Maayan", q_h="Questions fréquentes",
  end_h="Maayan est gratuite et sans publicité",
  end_p="Pas de compte, pas de serveur : les données restent uniquement sur le téléphone. L’application peut être verrouillée par un code et sauvegardée dans un fichier chiffré par mot de passe. En français, hébreu, anglais et espagnol."),
"es": dict(home="Maayan", land_h="Qué calcula y recuerda Maayan", rel_h="También en Maayan", back="Volver a la página principal de Maayan", q_h="Preguntas frecuentes",
  end_h="Maayan es gratuita y sin publicidad",
  end_p="Sin cuenta y sin servidor: los datos quedan solo en el teléfono. La aplicación se puede bloquear con un código y guardar en un archivo cifrado con contraseña. En español, hebreo, inglés y francés."),
}

T = {
# ---------------------------------------------------------------- עברית
"he": {
"shiva-nekiim": dict(
  title="ספירת שבעה נקיים באפליקציה – מעיין, חינם",
  desc="מעיין סופרת את שבעת הנקיים מהפסק הטהרה, מזכירה את בדיקות הבוקר והערב ומסמנת את ליל הטבילה. חינם, בלי פרסומות, והכול נשאר בטלפון.",
  link=("ספירת שבעה נקיים ובדיקות", "איזה יום היום בספירה, ותזכורת לכל בדיקה."),
  h1="ספירת שבעה נקיים, בלי לחשב לבד",
  lede="מעיין סופרת את שבעת הנקיים מהפסק הטהרה שנרשם, מציגה איזה יום היום ומזכירה את הבדיקות.",
  sections=[
    ("מה מעיין עושה בשבעה הנקיים", [
      "אחרי שנרשם הפסק טהרה נקי, מעיין פותחת את ספירת שבעת הנקיים. מסך ״היום״ מציג את היום הנוכחי בספירה, מיום 1 עד יום 7, עם טבעת התקדמות, ואת המועד הבא.",
      "בלוח השנה, העברי או הלועזי, שבעת הימים מסומנים יחד עם ימי הווסת, ליל הטבילה ועונות הפרישה. הרישומים והספירה נשמרים בטלפון בלבד."]),
    ("איך זה עובד, שלב אחר שלב", [
      ["רושמים את תחילת הווסת, ואחר כך את הפסק הטהרה, עם התאריך והשעה.",
       "מעיין סופרת שבעה ימים, מהיום שאחרי ההפסק.",
       "בכל יום מגיעות שתי תזכורות לבדיקה: בבוקר, בשעה שנבחרה (08:00 כברירת מחדל), ולפני השקיעה (שעה לפניה כברירת מחדל).",
       "כל בדיקה נרשמת בלחיצה, מכפתור ״רישום״.",
       "ביום השביעי מעיין מציגה את ליל הטבילה המתוכנן ואת שעת צאת הכוכבים."],
      "יום שהסתיים בלי רישום בדיקה מופיע ב״נקודות לבירור״. אם הבדיקה נעשתה, אפשר לרשום אותה גם אחר כך. בדיקה שנרשמה בלילה או לפני עלות השחר אינה נספרת כבדיקה של אותו יום, ומעיין מסמנת אותה לבירור."]),
    ("התאמה למנהג ולהוראת הרב", [
      "במנהגים המוכנים במעיין ברירת המחדל היא תזכורת לבדיקה בבוקר ולפני השקיעה, בכל אחד משבעת הימים. לפי הוראה אפשר לבחור תזכורות ביום הראשון וביום השביעי בלבד.",
      "שעת תזכורת הבוקר ומספר הדקות לפני השקיעה ניתנים לשינוי. זמני השקיעה מחושבים לפי המקום שנבחר, גם בנסיעה.",
      "התזכורות דיסקרטיות כברירת מחדל: בהתראה כתוב ״תזכורת אישית״ בלבד."]),
    ("מה נשאר לרב", [
      "מעיין אינה פוסקת הלכה. היא רושמת, סופרת ומזכירה. במקום של ספק, למשל יום שלא נרשמה בו בדיקה, היא מפנה לשאול רב ואינה מכריעה.",
      "התזכורת היא תזכורת לרישום, ואינה קביעה שהבדיקה נעשתה. ההתראות תלויות בהגדרות הטלפון ועלולות להתעכב, ולכן אין להסתמך עליהן לבדן."]),
  ],
  faq=[
    ("מאיזה יום מעיין מתחילה לספור שבעה נקיים?", "מהיום שאחרי הפסק טהרה שנרשם כנקי. הפסק שנרשם אחרי השקיעה נבדק מול שעת השקיעה, ומעיין מסבירה כבר בזמן הרישום אם הספירה נפתחת."),
    ("אפשר לקבל תזכורות רק ביום הראשון וביום השביעי?", "כן. בהגדרות בוחרים בין תזכורות בוקר וערב בכל יום לבין תזכורות ביום הראשון וביום השביעי, לפי ההוראה שהתקבלה מהרב."),
    ("מה קורה כשלא נרשמה בדיקה באחד הימים?", "היום מופיע ב״נקודות לבירור״. אם הבדיקה נעשתה, רושמים אותה. אם לא, מעיין מפנה לשאול רב ואינה מכריעה בעצמה."),
  ]),

"leil-tevila": dict(
  title="חישוב ליל טבילה – מחשבון מקווה חינמי | מעיין",
  desc="מעיין מחשבת את ליל הטבילה מהפסק הטהרה, מציגה אותו בלוח עם שעת צאת הכוכבים, מזכירה, ופותחת רשימת הכנות לטבילה. חינם ופרטי.",
  link=("חישוב ליל הטבילה ורשימת הכנות", "מתי ליל הטבילה, באיזו שעה, ומה להכין."),
  h1="חישוב ליל הטבילה, עם רשימת הכנות",
  lede="מעיין מציגה את ליל הטבילה כבר מרגע רישום הפסק הטהרה, עם שעת צאת הכוכבים במקום שנבחר.",
  sections=[
    ("מה מעיין עושה לקראת ליל הטבילה", [
      "מעיין מחשבת את ליל הטבילה: הערב שאחרי היום השביעי של שבעת הנקיים. המועד מופיע במסך ״היום״, ברשימת המועדים ובלוח השנה, העברי או הלועזי.",
      "הוא מוצג בשם ״ליל טבילה מתוכנן״: מועד לתכנון, בכפוף להשלמת הספירה, לבדיקות ולבירור הנקודות הפתוחות."]),
    ("איך זה עובד, שלב אחר שלב", [
      ["רושמים הפסק טהרה. מאותו רגע ליל הטבילה מסומן בלוח.",
       "ביום השביעי מסך ״היום״ מציג את שעת צאת הכוכבים של אותו ערב.",
       "ביום השביעי ובליל הטבילה נפתח הכפתור ״הכנות לטבילה״, עם רשימה לסימון.",
       "התזכורת לליל הטבילה מגיעה בצאת הכוכבים.",
       "אחרי הטבילה רושמים אותה בלחיצה, והיומן מתעדכן."],
      "ברשימת ההכנות: תיאום עם המקווה, הסרת תכשיטים וחציצות, טיפול בציפורניים, רחצה וחפיפה, סירוק השיער, בדיקה שאין חציצות, מגבת ובגדים נקיים ופריטים אישיים לדרך. הסימון ברשימה נשמר בטלפון בלבד, כמו שאר היומן."]),
    ("התאמה למנהג, למקום וללוח", [
      "שעת צאת הכוכבים מחושבת לפי המנהג שנבחר ולפי המקום, גם בנסיעה. את שיטת החישוב אפשר לשנות בהגדרות לפי הוראת הרב. זמני היום, זריחה, שקיעה וצאת הכוכבים, מוצגים במסך ״היום״ בכל יום.",
      "כשליל הטבילה חל בליל שבת, ביום טוב, ביום הכיפורים או בתשעה באב, מעיין מסמנת זאת מראש כנקודה לבירור. היא אינה מזיזה את המועד בעצמה. כשבמקום ובתאריך מסוימים אין צאת כוכבים מחושב, מעיין מציינת שנדרשת הוראה אישית ואינה קובעת שעה.",
      "אפשר גם לייצא את כל המועדים ליומן הטלפון, בנוסח דיסקרטי."]),
    ("מה נשאר לרב", [
      "מעיין אינה פוסקת הלכה. המועד שמוצג הוא מועד לתכנון ואינו אישור לטבול. בכל ספק, ובכל שאלה על מועד הטבילה או על סדר ההכנות, מעיין מפנה לשאול רב.",
      "ההתראות תלויות בהגדרות הטלפון ועלולות להתעכב, ולכן אין להסתמך עליהן לבדן."]),
  ],
  faq=[
    ("מתי מעיין מציגה את ליל הטבילה?", "מיד אחרי רישום הפסק טהרה שפותח ספירה. המועד הוא הערב שאחרי היום השביעי, עם שעת צאת הכוכבים במקום שנבחר."),
    ("מה קורה כשליל הטבילה חל בליל שבת או בחג?", "מעיין מסמנת זאת מראש כנקודה לבירור, כדי שיהיה זמן לתאם עם הרב ועם המקווה. היא אינה מזיזה את המועד בעצמה."),
    ("איפה נמצאת רשימת ההכנות לטבילה?", "הרשימה נפתחת מליל הטבילה: במסך ״היום״ ביום השביעי ובליל הטבילה, ובמועד ״ליל טבילה״ ברשימת המועדים ובלוח."),
  ]),

"onot-prisha": dict(
  title="חישוב עונות פרישה ולוח וסתות – מעיין, חינם",
  desc="מעיין מחשבת עונת החודש, הפלגה ועונה בינונית, ואור זרוע במנהגים שנוהגים בו, ומסמנת אותן בלוח עברי או לועזי. חינם ופרטי.",
  link=("חישוב עונות פרישה ולוח וסתות", "עונת החודש, הפלגה ועונה בינונית, לפי המנהג."),
  h1="עונות הפרישה, מחושבות לפי המנהג",
  lede="מעיין מחשבת מכל תחילת וסת את עונת החודש, ההפלגה והעונה הבינונית, ומסמנת אותן בלוח.",
  sections=[
    ("מה מעיין מחשבת", [
      "מכל תחילת וסת שנרשמת, מעיין מחשבת את עונות הפרישה הבאות: עונת החודש, הפלגה ועונה בינונית, ובמנהגים שנוהגים בה גם עונת אור זרוע.",
      "כל עונה מוצגת עם התאריך העברי, עם הציון אם היא ביום או בלילה, ועם שעות ההתחלה והסיום לפי הזריחה והשקיעה במקום שנבחר."]),
    ("איך זה עובד, שלב אחר שלב", [
      ["רושמים תחילת וסת, עם תאריך ושעה. מעיין משייכת אותה לעונת היום או הלילה לפי זמני המקום.",
       "כבר מהרישום הראשון מחושבות עונת החודש והעונה הבינונית. מהרישום השני מחושבת גם ההפלגה. אפשר להזין גם מחזורים קודמים.",
       "העונות מסומנות בלוח השנה, העברי או הלועזי, ומופיעות ברשימת המועדים, כל אחת עם הכלל שלפיו חושבה.",
       "לפני כל עונה מגיעה תזכורת דיסקרטית: לעונת לילה לפני השקיעה, ולעונת יום בבוקר."]]),
    ("מה מחושב בכל מנהג", [
      "את המנהג בוחרים בשני שלבים: ספרדי, אשכנזי או חב״ד, ואז השיטה. כך מעיין מחשבת בכל בחירה:",
      ("ul", ["הרב עובדיה יוסף: עונה בינונית ביום 30, בלי עונת אור זרוע.",
              "בן איש חי: כמו בבחירה הקודמת, ובנוסף עונת אור זרוע.",
              "אשכנזי רגיל: עונה בינונית בימים 30 ו־31, ועונת אור זרוע.",
              "יממה שלמה (כרתי ופלתי): עונה בינונית של יממה שלמה, בימים 30 ו־31, ועונת אור זרוע.",
              "חב״ד: הפלגה שנספרת בעונות מהפסק הטהרה, ועונה בינונית של יממה שלמה ביום 30."]),
      "כל הגדרה אפשר לשנות תחת ״התאמה אישית לפי הוראת הרב״, ואפשר גם לרשום עונת פרישה ידנית לפי הוראה."]),
    ("מה נשאר לרב", [
      "מעיין אינה פוסקת הלכה ואינה קובעת וסת קבוע. כשהרישומים יוצרים דפוס שחוזר, היא מציינת שייתכן שזו וסת קבועה, מפנה לשאול רב וממשיכה לחשב כרגיל.",
      "בהיריון, אחרי לידה, בהנקה ובטיפול הורמונלי החישוב הרגיל מושעה, ואפשר לרשום עונות לפי הוראה. בכל ספק מעיין מסמנת ״יש לשאול רב״ ואינה מכריעה."]),
  ],
  faq=[
    ("אילו עונות פרישה מעיין מחשבת?", "עונת החודש, הפלגה ועונה בינונית, ובמנהגים שנוהגים בה גם עונת אור זרוע. הימים והעונות נקבעים לפי המנהג שנבחר."),
    ("מעיין קובעת וסת קבוע?", "לא. כשמופיע דפוס שחוזר, מעיין מציינת שייתכן שזו וסת קבועה ומפנה לשאול רב. בינתיים היא ממשיכה לחשב כרגיל."),
    ("אפשר לשנות הגדרה לפי הוראת הרב?", "כן. כל הגדרה ניתנת לשינוי תחת ״התאמה אישית לפי הוראת הרב״, למשל ״לחשוש גם ליום 31״ או עונת אור זרוע."),
  ]),

"hefsek-tahara": dict(
  title="הפסק טהרה: תזכורת לפני השקיעה ורישום – מעיין",
  desc="מעיין מזכירה את הפסק הטהרה שעה לפני השקיעה, בודקת את שעת הרישום מול השקיעה ומסבירה מתי הספירה אינה נפתחת. חינם ופרטי.",
  link=("הפסק טהרה: תזכורת ורישום", "תזכורת לפני השקיעה, ובדיקת השעה מול השקיעה."),
  h1="הפסק טהרה: תזכורת לפני השקיעה ורישום ברור",
  lede="מעיין מזכירה את הפסק הטהרה לפני השקיעה, ובודקת את השעה שנרשמה מול שעת השקיעה במקום.",
  sections=[
    ("מה מעיין עושה סביב הפסק הטהרה", [
      "מעיין מחשבת את היום המוקדם להפסק טהרה לפי ימי ההמתנה שבמנהג שנבחר, ושולחת תזכורת לפני השקיעה.",
      "כשההפסק נרשם, היא בודקת את שעת הרישום מול שעת השקיעה במקום. רק הפסק שנרשם כנקי פותח את ספירת שבעת הנקיים, ומעיין אינה רושמת הפסק בעצמה."]),
    ("איך זה עובד, שלב אחר שלב", [
      ["רושמים את תחילת הווסת.",
       "מעיין מציגה את המועד המוקדם להפסק. התזכורת מגיעה שעה לפני השקיעה כברירת מחדל, ואפשר לבחור בין 5 ל־120 דקות.",
       "כשההפסק לא נרשם באותו יום, התזכורת עוברת ליום הבא.",
       "רושמים את ההפסק, עם השעה.",
       "הטופס בודק כבר בזמן ההקלדה. הפסק שנרשם אחרי השקיעה, לפני סוף ימי ההמתנה או בלי תחילת וסת לפניו אינו פותח ספירה, והטופס מסביר למה."],
      "כשהשעה שנרשמה היא בשלוש הדקות שלפני השקיעה, הטופס מבקש לסמן שההפסק נעשה לפני השקיעה. שעת השקיעה מחושבת לפי המקום שנבחר, גם בנסיעה, ומוצגת בהסבר שבטופס.",
      "התזכורת דיסקרטית כברירת מחדל: בהתראה כתוב ״תזכורת אישית״ בלבד."]),
    ("התאמה למנהג ולהוראת הרב", [
      "ימי ההמתנה נקבעים לפי המנהג שנבחר. אפשר לשנות אותם בהגדרה ״ימי המתנה לפני ההפסק״.",
      "בשיטות הספרדיות שבמעיין, הפסק שנרשם זמן קצר אחרי השקיעה מטופל לפי השיטה שנבחרה. מעיין מציינת זאת בגלוי ומפנה לוודא עם הרב.",
      "שאלת רב אינה עוצרת את החישוב: כשהרב הורה שההפסק תקף, מתעדים את ההוראה ברישום, והספירה נפתחת עם ציון גלוי."]),
    ("מה נשאר לרב", [
      "מעיין אינה פוסקת הלכה. היא אינה קובעת אם ההפסק תקף. היא בודקת את מה שנרשם מול השעות ומול ההגדרות, ובכל ספק מפנה לשאול רב.",
      "התזכורת היא תזכורת בלבד. ההתראות תלויות בהגדרות הטלפון ועלולות להתעכב, ולכן אין להסתמך עליהן לבדן."]),
  ],
  faq=[
    ("מתי מגיעה התזכורת להפסק טהרה?", "שעה לפני השקיעה במקום שנבחר, ביום המוקדם להפסק לפי ימי ההמתנה. את מספר הדקות אפשר לשנות בהגדרות, בין 5 ל־120."),
    ("למה הספירה לא התחילה אחרי רישום ההפסק?", "מעיין מסבירה את הסיבה בטופס ובחלון שאחרי השמירה: שעה שאחרי השקיעה, הפסק לפני סוף ימי ההמתנה, או תחילת וסת שלא נרשמה."),
    ("אפשר לשנות את מספר ימי ההמתנה?", "כן. ההגדרה ״ימי המתנה לפני ההפסק״ נקבעת לפי המנהג שנבחר, ואפשר לשנות אותה לפי הוראת הרב."),
  ]),
},

# ---------------------------------------------------------------- English
"en": {
"shiva-nekiim": dict(
  title="Seven clean days counter (shiva nekiim) – Maayan",
  desc="Maayan counts the seven clean days from the hefsek tahara, reminds about the morning and evening bedikot and marks mikvah night. Free, private, no ads.",
  link=("Seven clean days counter and bedikot", "Which day of the count it is, and a reminder for each bedikah."),
  h1="A seven clean days counter, with no counting by hand",
  lede="Maayan counts the seven clean days (shiva nekiim) from the recorded hefsek tahara, shows which day it is and reminds about the bedikot.",
  sections=[
    ("What Maayan does during the seven clean days", [
      "Once a clear hefsek tahara is recorded, Maayan opens the count of the seven clean days. The Today screen shows the current day of the count, from day 1 to day 7, with a progress ring, and the next date.",
      "On the calendar, Hebrew or civil, the seven days are marked together with the niddah days, mikvah night and the onot perisha. The records and the count are kept only on the phone."]),
    ("How it works, step by step", [
      ["The start of the period is recorded, and then the hefsek tahara, with its date and time.",
       "Maayan counts seven days, starting from the day after the hefsek.",
       "Each day brings two bedikah reminders: in the morning, at the chosen time (08:00 by default), and before sunset (one hour before, by default).",
       "Each bedikah is recorded with one tap, from the Record button.",
       "On the seventh day Maayan shows the planned mikvah night and the time of nightfall."],
      "A day that ended with no bedikah recorded appears under “Points to clarify”. If the bedikah was done, it can still be recorded afterwards. A bedikah recorded at night or before dawn is not counted as that day's bedikah, and Maayan flags it for clarification."]),
    ("Adapting to the custom and to the rabbi's ruling", [
      "In Maayan's built-in customs the default is a bedikah reminder in the morning and before sunset, on each of the seven days. Following a ruling, reminders can be set for the first and seventh days only.",
      "The time of the morning reminder and the number of minutes before sunset can be changed. Sunset is calculated for the chosen location, including trips.",
      "Reminders are discreet by default: the notification reads “Personal reminder” and nothing else."]),
    ("What stays with the rabbi", [
      "Maayan does not issue halachic rulings. It records, counts and reminds. Where there is doubt, for example a day with no bedikah recorded, it directs the question to a rabbi and does not decide.",
      "A reminder is a prompt to record, not a statement that the bedikah was done. Notifications depend on the phone's settings and may be delayed, so they should not be relied on alone."]),
  ],
  faq=[
    ("From which day does Maayan start counting the seven clean days?", "From the day after a hefsek tahara recorded as clear. A hefsek recorded after sunset is checked against sunset, and Maayan explains while it is being recorded whether the count opens."),
    ("Can reminders be limited to the first and seventh days?", "Yes. The settings offer morning and evening reminders every day, or reminders on the first and seventh days, following the ruling received from the rabbi."),
    ("What happens when no bedikah was recorded on one of the days?", "The day appears under “Points to clarify”. If the bedikah was done, it can be recorded. If not, Maayan directs the question to a rabbi and does not decide by itself."),
  ]),

"leil-tevila": dict(
  title="Mikvah night calculator and checklist – Maayan",
  desc="Maayan calculates mikvah night from the hefsek tahara, shows it on the calendar with the time of nightfall, reminds, and opens a preparation checklist.",
  link=("Mikvah night calculator and preparation checklist", "When mikvah night is, at what time, and what to prepare."),
  h1="A mikvah night calculator, with a preparation checklist",
  lede="Maayan shows mikvah night from the moment the hefsek tahara is recorded, with the time of nightfall at the chosen location.",
  sections=[
    ("What Maayan does ahead of mikvah night", [
      "Maayan calculates mikvah night: the evening after the seventh of the seven clean days. The date appears on the Today screen, in the list of dates and on the calendar, Hebrew or civil.",
      "It is shown as “Planned immersion night”: a date for planning, subject to completing the count, to the bedikot and to clarifying any open points."]),
    ("How it works, step by step", [
      ["A hefsek tahara is recorded. From that moment mikvah night is marked on the calendar.",
       "On the seventh day the Today screen shows the time of nightfall for that evening.",
       "On the seventh day and on mikvah night the “Mikvah preparation” button opens, with a list to tick off.",
       "The reminder for mikvah night arrives at nightfall.",
       "After the immersion it is recorded with one tap, and the diary updates."],
      "The preparation list: booking with the mikvah, removing jewelry and barriers, nail care, bath and hair wash, combing the hair, checking for barriers, towel and clean clothes, and personal items for the way. The ticks are kept only on the phone, like the rest of the diary."]),
    ("Adapting to the custom, the location and the calendar", [
      "The time of nightfall is calculated according to the chosen custom and the location, including trips. The calculation method can be changed in the settings per the rabbi's ruling. The day's times, sunrise, sunset and nightfall, are shown on the Today screen every day.",
      "When mikvah night falls on Friday night, on Yom Tov, on Yom Kippur or on Tisha B'Av, Maayan flags it in advance as a point to clarify. It does not move the date by itself. Where no nightfall can be calculated for a given place and date, Maayan notes that a personal ruling is needed and sets no time.",
      "The dates can be exported to the phone's calendar, with discreet wording."]),
    ("What stays with the rabbi", [
      "Maayan does not issue halachic rulings. The date shown is for planning and is not a confirmation to immerse. In any doubt, and for any question about the time of immersion or the order of the preparations, Maayan directs the question to a rabbi.",
      "Notifications depend on the phone's settings and may be delayed, so they should not be relied on alone."]),
  ],
  faq=[
    ("When does Maayan show mikvah night?", "As soon as a hefsek tahara that opens the count is recorded. The date is the evening after the seventh day, with the time of nightfall at the chosen location."),
    ("What happens when mikvah night falls on Friday night or on Yom Tov?", "Maayan flags it in advance as a point to clarify, leaving time to coordinate with the rabbi and with the mikvah. It does not move the date by itself."),
    ("Where is the mikvah preparation checklist?", "The list opens from mikvah night: on the Today screen on the seventh day and on mikvah night, and from the immersion night entry in the list of dates and on the calendar."),
  ]),

"onot-prisha": dict(
  title="Onot perisha and veset calendar – Maayan app",
  desc="Maayan calculates veset hachodesh, haflagah and onah beinonit, and Or Zarua where the custom keeps it, and marks them on a Hebrew or civil calendar. Free.",
  link=("Onot perisha and veset calendar", "Veset hachodesh, haflagah and onah beinonit, following the custom."),
  h1="Onot perisha, calculated according to the custom",
  lede="From each period start, Maayan calculates veset hachodesh, haflagah and onah beinonit, and marks them on the calendar.",
  sections=[
    ("What Maayan calculates", [
      "From each period start that is recorded, Maayan calculates the coming onot perisha: veset hachodesh, haflagah and onah beinonit, and the Or Zarua onah in the customs that keep it.",
      "Each onah is shown with its Hebrew date, whether it is a day or a night onah, and its start and end times according to sunrise and sunset at the chosen location."]),
    ("How it works, step by step", [
      ["A period start is recorded, with date and time. Maayan assigns it to the day or the night onah according to the local times.",
       "From the first record, veset hachodesh and onah beinonit are calculated. From the second record, the haflagah is calculated too. Earlier cycles can also be entered.",
       "The onot are marked on the calendar, Hebrew or civil, and listed among the dates, each with the rule it was calculated by.",
       "A discreet reminder arrives before each onah: before sunset for a night onah, and in the morning for a day onah."]]),
    ("What is calculated in each custom", [
      "The custom is chosen in two steps: Sephardi, Ashkenazi or Chabad, and then the approach. This is what Maayan calculates for each choice:",
      ("ul", ["Rav Ovadia Yosef: onah beinonit on day 30, with no Or Zarua onah.",
              "Ben Ish Chai: as in the previous choice, with the Or Zarua onah added.",
              "Ashkenazi (standard): onah beinonit on days 30 and 31, and the Or Zarua onah.",
              "Full day (Kreiti uPleiti): onah beinonit as a full day and night, on days 30 and 31, and the Or Zarua onah.",
              "Chabad: a haflagah counted in onot from the hefsek tahara, and onah beinonit as a full day and night on day 30."]),
      "Any setting can be changed under “Personal adjustment per your rabbi's ruling”, and an onah can also be entered manually following a ruling."]),
    ("What stays with the rabbi", [
      "Maayan does not issue halachic rulings and does not establish a veset kavua. When the records form a repeating pattern, it notes that this may be a fixed cycle, directs the question to a rabbi and keeps calculating as usual.",
      "During pregnancy, after birth, while nursing and under hormonal treatment the regular calculation is suspended, and onot can be entered following a ruling. In any doubt Maayan shows “Ask a rabbi” and does not decide."]),
  ],
  faq=[
    ("Which onot perisha does Maayan calculate?", "Veset hachodesh, haflagah and onah beinonit, and the Or Zarua onah in the customs that keep it. The days and the onot follow the chosen custom."),
    ("Does Maayan establish a veset kavua?", "No. When a repeating pattern appears, Maayan notes that it may be a fixed cycle and directs the question to a rabbi. Meanwhile it keeps calculating as usual."),
    ("Can a setting be changed per the rabbi's ruling?", "Yes. Every setting can be changed under “Personal adjustment per your rabbi's ruling”, for example “Also keep day 31” or the Or Zarua onah."),
  ]),

"hefsek-tahara": dict(
  title="Hefsek tahara reminder before sunset – Maayan",
  desc="Maayan reminds about the hefsek tahara one hour before sunset, checks the recorded time against sunset and explains when the count does not open. Free.",
  link=("Hefsek tahara reminder and record", "A reminder before sunset, and the time checked against sunset."),
  h1="Hefsek tahara: a reminder before sunset and a clear record",
  lede="Maayan reminds about the hefsek tahara before sunset, and checks the recorded time against the local time of sunset.",
  sections=[
    ("What Maayan does around the hefsek tahara", [
      "Maayan calculates the earliest day for the hefsek tahara according to the waiting days of the chosen custom, and sends a reminder before sunset.",
      "When the hefsek is recorded, it checks the recorded time against the local time of sunset. Only a hefsek recorded as clear opens the count of the seven clean days, and Maayan never records a hefsek by itself."]),
    ("How it works, step by step", [
      ["The start of the period is recorded.",
       "Maayan shows the earliest date for the hefsek. The reminder arrives one hour before sunset by default, and can be set between 5 and 120 minutes.",
       "When no hefsek is recorded that day, the reminder moves to the next day.",
       "The hefsek is recorded, with its time.",
       "The form checks while it is being filled in. A hefsek recorded after sunset, before the end of the waiting days, or with no period start before it does not open the count, and the form explains why."],
      "When the recorded time falls in the three minutes before sunset, the form asks for a tick confirming that the hefsek was done before sunset. Sunset is calculated for the chosen location, including trips, and is shown in the form's explanation.",
      "The reminder is discreet by default: the notification reads “Personal reminder” and nothing else."]),
    ("Adapting to the custom and to the rabbi's ruling", [
      "The waiting days follow the chosen custom. They can be changed in the setting “Waiting days before the hefsek”.",
      "In Maayan's Sephardi approaches, a hefsek recorded shortly after sunset is handled according to the chosen approach. Maayan notes this openly and directs the user to confirm with the rabbi.",
      "A question for the rabbi does not stop the calculation: when the rabbi ruled that the hefsek is valid, the ruling is noted in the record and the count opens, with a visible note."]),
    ("What stays with the rabbi", [
      "Maayan does not issue halachic rulings. It does not determine whether a hefsek is valid. It checks what was recorded against the times and the settings, and in any doubt directs the question to a rabbi.",
      "A reminder is only a reminder. Notifications depend on the phone's settings and may be delayed, so they should not be relied on alone."]),
  ],
  faq=[
    ("When does the hefsek tahara reminder arrive?", "One hour before sunset at the chosen location, on the earliest day for the hefsek according to the waiting days. The number of minutes can be changed in the settings, between 5 and 120."),
    ("Why did the count not start after the hefsek was recorded?", "Maayan explains the reason in the form and in the window shown after saving: a time after sunset, a hefsek before the end of the waiting days, or a period start that was not recorded."),
    ("Can the number of waiting days be changed?", "Yes. The setting “Waiting days before the hefsek” follows the chosen custom, and can be changed per the rabbi's ruling."),
  ]),
},

# ---------------------------------------------------------------- Français
"fr": {
"shiva-nekiim": dict(
  title="Sept jours propres (chiva nekiim) : décompte – Maayan",
  desc="Maayan compte les sept jours propres à partir du hefsek tahara, rappelle les bedikot du matin et du soir et marque le soir du mikvé. Gratuit et privé.",
  link=("Décompte des sept jours propres et bedikot", "Le jour en cours du décompte, et un rappel pour chaque bedika."),
  h1="Le décompte des sept jours propres, sans calcul à la main",
  lede="Maayan compte les sept jours propres (chiva nekiim) à partir du hefsek tahara noté, indique le jour en cours et rappelle les bedikot.",
  sections=[
    ("Ce que fait Maayan pendant les sept jours propres", [
      "Dès qu’un hefsek tahara propre est noté, Maayan ouvre le décompte des sept jours propres. L’écran « Aujourd’hui » affiche le jour en cours, du jour 1 au jour 7, avec un anneau de progression, ainsi que la prochaine échéance.",
      "Sur le calendrier, hébraïque ou civil, les sept jours sont marqués avec les jours de niddah, le soir du mikvé et les onot de séparation. Les saisies et le décompte restent uniquement sur le téléphone."]),
    ("Comment cela fonctionne, étape par étape", [
      ["On note le début des règles, puis le hefsek tahara, avec la date et l’heure.",
       "Maayan compte sept jours, à partir du lendemain du hefsek.",
       "Chaque jour, deux rappels de bedika arrivent : le matin, à l’heure choisie (08:00 par défaut), et avant le coucher du soleil (une heure avant, par défaut).",
       "Chaque bedika se note en un geste, depuis le bouton « Noter ».",
       "Le septième jour, Maayan affiche le soir du mikvé prévu et l’heure de la sortie des étoiles."],
      "Un jour terminé sans bedika notée apparaît dans les « Points à clarifier ». Si la bedika a été faite, elle peut encore être notée après coup. Une bedika notée de nuit ou avant l’aube n’est pas comptée comme la bedika de ce jour, et Maayan la signale comme point à clarifier."]),
    ("Adaptation à la coutume et à la décision du Rav", [
      "Dans les coutumes proposées par Maayan, le réglage par défaut est un rappel de bedika le matin et avant le coucher du soleil, chacun des sept jours. Selon une instruction reçue, les rappels peuvent être limités au premier et au septième jour.",
      "L’heure du rappel du matin et le nombre de minutes avant le coucher du soleil sont modifiables. Le coucher du soleil est calculé selon le lieu choisi, voyages compris.",
      "Les rappels sont discrets par défaut : la notification indique seulement « Rappel personnel »."]),
    ("Ce qui reste du ressort du Rav", [
      "Maayan ne tranche pas la halakha. Elle note, compte et rappelle. En cas de doute, par exemple un jour sans bedika notée, elle renvoie vers un Rav et ne décide pas.",
      "Un rappel invite à noter : il n’affirme pas que la bedika a été faite. Les notifications dépendent des réglages du téléphone et peuvent être retardées : il ne faut pas s’y fier uniquement."]),
  ],
  faq=[
    ("À partir de quel jour Maayan compte-t-elle les sept jours propres ?", "À partir du lendemain d’un hefsek tahara noté comme propre. Un hefsek noté après le coucher du soleil est vérifié par rapport au coucher du soleil, et Maayan explique dès la saisie si le décompte s’ouvre."),
    ("Peut-on limiter les rappels au premier et au septième jour ?", "Oui. Les réglages proposent des rappels matin et soir chaque jour, ou des rappels le premier et le septième jour, selon l’instruction reçue du Rav."),
    ("Que se passe-t-il si aucune bedika n’est notée un des jours ?", "Le jour apparaît dans les « Points à clarifier ». Si la bedika a été faite, on la note. Sinon, Maayan renvoie vers un Rav et ne décide pas elle-même."),
  ]),

"leil-tevila": dict(
  title="Soir du mikvé : calcul et préparation – Maayan",
  desc="Maayan calcule le soir du mikvé à partir du hefsek tahara, l’affiche avec l’heure de la sortie des étoiles, le rappelle et ouvre une liste de préparation.",
  link=("Calcul du soir du mikvé et liste de préparation", "Quel soir, à quelle heure, et ce qu’il faut préparer."),
  h1="Le calcul du soir du mikvé, avec la liste de préparation",
  lede="Maayan affiche le soir du mikvé dès que le hefsek tahara est noté, avec l’heure de la sortie des étoiles au lieu choisi.",
  sections=[
    ("Ce que fait Maayan avant le soir du mikvé", [
      "Maayan calcule le soir du mikvé : le soir qui suit le septième des sept jours propres. La date apparaît sur l’écran « Aujourd’hui », dans la liste des dates et sur le calendrier, hébraïque ou civil.",
      "Elle est présentée comme « Nuit de tevila prévue » : une date pour s’organiser, sous réserve du décompte complet, des bedikot et des points à clarifier."]),
    ("Comment cela fonctionne, étape par étape", [
      ["On note un hefsek tahara. Dès cet instant, le soir du mikvé est marqué sur le calendrier.",
       "Le septième jour, l’écran « Aujourd’hui » affiche l’heure de la sortie des étoiles de ce soir-là.",
       "Le septième jour et le soir du mikvé, le bouton « Préparation au mikvé » s’ouvre, avec une liste à cocher.",
       "Le rappel du soir du mikvé arrive à la sortie des étoiles.",
       "Après la tevila, on la note en un geste, et le carnet se met à jour."],
      "La liste de préparation : prendre rendez-vous au mikvé, retirer bijoux et interpositions, soin des ongles, bain et lavage des cheveux, peigner les cheveux, vérifier l’absence d’interposition, serviette et vêtements propres, affaires personnelles. Les cases cochées restent uniquement sur le téléphone, comme le reste du carnet."]),
    ("Adaptation à la coutume, au lieu et au calendrier", [
      "L’heure de la sortie des étoiles est calculée selon la coutume choisie et selon le lieu, voyages compris. La méthode de calcul peut être modifiée dans les réglages selon la décision du Rav. Lever, coucher du soleil et sortie des étoiles figurent chaque jour sur l’écran « Aujourd’hui ».",
      "Quand le soir du mikvé tombe un vendredi soir, un Yom Tov, à Yom Kippour ou à Tich’a beAv, Maayan le signale à l’avance comme point à clarifier. Elle ne déplace pas la date d’elle-même. Quand aucune sortie des étoiles ne peut être calculée pour un lieu et une date, Maayan indique qu’une instruction personnelle est nécessaire et ne fixe pas d’heure.",
      "Les dates peuvent être exportées vers l’agenda du téléphone, avec un intitulé discret."]),
    ("Ce qui reste du ressort du Rav", [
      "Maayan ne tranche pas la halakha. La date affichée sert à s’organiser et n’est pas une confirmation pour la tevila. En cas de doute, et pour toute question sur le moment de la tevila ou l’ordre des préparatifs, Maayan renvoie vers un Rav.",
      "Les notifications dépendent des réglages du téléphone et peuvent être retardées : il ne faut pas s’y fier uniquement."]),
  ],
  faq=[
    ("Quand Maayan affiche-t-elle le soir du mikvé ?", "Dès qu’un hefsek tahara qui ouvre le décompte est noté. La date est le soir qui suit le septième jour, avec l’heure de la sortie des étoiles au lieu choisi."),
    ("Et si le soir du mikvé tombe un vendredi soir ou un jour de fête ?", "Maayan le signale à l’avance comme point à clarifier, ce qui laisse le temps de s’organiser avec le Rav et avec le mikvé. Elle ne déplace pas la date d’elle-même."),
    ("Où se trouve la liste de préparation au mikvé ?", "La liste s’ouvre à partir du soir du mikvé : sur l’écran « Aujourd’hui » le septième jour et le soir du mikvé, et depuis la nuit de tevila dans la liste des dates et sur le calendrier."),
  ]),

"onot-prisha": dict(
  title="Onot et veset : calendrier de séparation – Maayan",
  desc="Maayan calcule veset ha’hodech, haflaga et ona beinonit, et Or Zaroua selon la coutume, et les marque sur un calendrier hébraïque ou civil. Gratuit.",
  link=("Calcul des onot de séparation (veset)", "Veset ha’hodech, haflaga et ona beinonit, selon la coutume."),
  h1="Les onot de séparation, calculées selon la coutume",
  lede="À partir de chaque début des règles, Maayan calcule veset ha’hodech, haflaga et ona beinonit, et les marque sur le calendrier.",
  sections=[
    ("Ce que Maayan calcule", [
      "À partir de chaque début des règles noté, Maayan calcule les prochaines onot de séparation : veset ha’hodech, haflaga et ona beinonit, ainsi que la ona de Or Zaroua dans les coutumes qui la retiennent.",
      "Chaque ona est affichée avec sa date hébraïque, de jour ou de nuit, et ses heures de début et de fin selon le lever et le coucher du soleil au lieu choisi."]),
    ("Comment cela fonctionne, étape par étape", [
      ["On note un début des règles, avec la date et l’heure. Maayan le rattache à la ona de jour ou de nuit selon les heures du lieu.",
       "Dès la première saisie, veset ha’hodech et ona beinonit sont calculées. Dès la deuxième, la haflaga l’est aussi. Des cycles antérieurs peuvent également être saisis.",
       "Les onot sont marquées sur le calendrier, hébraïque ou civil, et figurent dans la liste des dates, chacune avec sa règle de calcul.",
       "Un rappel discret arrive avant chaque ona : avant le coucher du soleil pour une ona de nuit, le matin pour une ona de jour."]]),
    ("Ce qui est calculé selon chaque coutume", [
      "La coutume se choisit en deux étapes : séfarade, ashkénaze ou ‘Habad, puis l’approche. Ce que Maayan calcule pour chaque choix :",
      ("ul", ["Rav Ovadia Yossef : ona beinonit le jour 30, sans ona de Or Zaroua.",
              "Ben Ish ‘Haï : comme le choix précédent, plus la ona de Or Zaroua.",
              "Ashkénaze (standard) : ona beinonit les jours 30 et 31, et la ona de Or Zaroua.",
              "Journée complète (Kréti ouPléti) : ona beinonit de vingt-quatre heures, les jours 30 et 31, et la ona de Or Zaroua.",
              "‘Habad : une haflaga comptée en onot à partir du hefsek tahara, et une ona beinonit de vingt-quatre heures le jour 30."]),
      "Chaque réglage peut être modifié sous « Ajustement personnel selon la décision de votre rav », et une ona peut aussi être saisie à la main selon une instruction reçue."]),
    ("Ce qui reste du ressort du Rav", [
      "Maayan ne tranche pas la halakha et n’établit pas de veset kavoua. Quand les saisies forment un schéma qui se répète, elle indique qu’il peut s’agir d’un cycle fixe, renvoie vers un Rav et continue à calculer normalement.",
      "Pendant la grossesse, après une naissance, pendant l’allaitement et sous traitement hormonal, le calcul habituel est suspendu, et des onot peuvent être saisies selon une instruction reçue. En cas de doute, Maayan indique « Demander à un Rav » et ne tranche pas."]),
  ],
  faq=[
    ("Quelles onot de séparation Maayan calcule-t-elle ?", "Veset ha’hodech, haflaga et ona beinonit, ainsi que la ona de Or Zaroua dans les coutumes qui la retiennent. Les jours et les onot suivent la coutume choisie."),
    ("Maayan établit-elle un veset kavoua ?", "Non. Quand un schéma se répète, Maayan indique qu’il peut s’agir d’un cycle fixe et renvoie vers un Rav. En attendant, elle continue à calculer comme d’habitude."),
    ("Peut-on modifier un réglage selon la décision du Rav ?", "Oui. Chaque réglage est modifiable sous « Ajustement personnel selon la décision de votre rav », par exemple « Tenir compte aussi du jour 31 » ou la ona de Or Zaroua."),
  ]),

"hefsek-tahara": dict(
  title="Hefsek tahara : rappel avant le coucher du soleil – Maayan",
  desc="Maayan rappelle le hefsek tahara une heure avant le coucher du soleil, vérifie l’heure notée et explique quand le décompte ne s’ouvre pas. Gratuit.",
  link=("Hefsek tahara : rappel et saisie", "Un rappel avant le coucher du soleil, et l’heure vérifiée."),
  h1="Hefsek tahara : un rappel avant le coucher du soleil, une saisie claire",
  lede="Maayan rappelle le hefsek tahara avant le coucher du soleil et compare l’heure notée à l’heure locale du coucher du soleil.",
  sections=[
    ("Ce que fait Maayan autour du hefsek tahara", [
      "Maayan calcule le premier jour possible pour le hefsek tahara selon les jours d’attente de la coutume choisie, et envoie un rappel avant le coucher du soleil.",
      "Quand le hefsek est noté, elle compare l’heure saisie à l’heure locale du coucher du soleil. Seul un hefsek noté comme propre ouvre le décompte des sept jours propres, et Maayan ne note jamais un hefsek d’elle-même."]),
    ("Comment cela fonctionne, étape par étape", [
      ["On note le début des règles.",
       "Maayan affiche la première date possible pour le hefsek. Le rappel arrive une heure avant le coucher du soleil par défaut, et se règle entre 5 et 120 minutes.",
       "Si aucun hefsek n’est noté ce jour-là, le rappel passe au lendemain.",
       "On note le hefsek, avec l’heure.",
       "Le formulaire vérifie pendant la saisie. Un hefsek noté après le coucher du soleil, avant la fin des jours d’attente ou sans début des règles noté n’ouvre pas le décompte, et le formulaire explique pourquoi."],
      "Quand l’heure saisie tombe dans les trois minutes avant le coucher du soleil, le formulaire demande de cocher que le hefsek a été fait avant le coucher du soleil. Cette heure est calculée selon le lieu choisi, voyages compris, et figure dans l’explication du formulaire.",
      "Le rappel est discret par défaut : la notification indique seulement « Rappel personnel »."]),
    ("Adaptation à la coutume et à la décision du Rav", [
      "Les jours d’attente suivent la coutume choisie. Ils se modifient dans le réglage « Jours d’attente avant le hefsek ».",
      "Dans les approches séfarades de Maayan, un hefsek noté peu après le coucher du soleil est traité selon l’approche choisie. Maayan l’indique clairement et invite à le vérifier avec le Rav.",
      "Une question au Rav n’arrête pas le calcul : quand le Rav a indiqué que le hefsek est valable, on consigne l’instruction dans la saisie et le décompte s’ouvre, avec une mention visible."]),
    ("Ce qui reste du ressort du Rav", [
      "Maayan ne tranche pas la halakha. Elle ne détermine pas si un hefsek est valable. Elle compare la saisie aux heures et aux réglages et, en cas de doute, renvoie vers un Rav.",
      "Un rappel n’est qu’un rappel. Les notifications dépendent des réglages du téléphone et peuvent être retardées : il ne faut pas s’y fier uniquement."]),
  ],
  faq=[
    ("Quand le rappel du hefsek tahara arrive-t-il ?", "Une heure avant le coucher du soleil au lieu choisi, le premier jour possible pour le hefsek selon les jours d’attente. Le nombre de minutes se règle entre 5 et 120."),
    ("Pourquoi le décompte n’a-t-il pas commencé après la saisie du hefsek ?", "Maayan en explique la raison dans le formulaire et dans la fenêtre qui suit l’enregistrement : une heure postérieure au coucher du soleil, un hefsek avant la fin des jours d’attente, ou un début des règles non noté."),
    ("Peut-on modifier le nombre de jours d’attente ?", "Oui. Le réglage « Jours d’attente avant le hefsek » suit la coutume choisie et peut être modifié selon la décision du Rav."),
  ]),
},

# ---------------------------------------------------------------- Español
"es": {
"shiva-nekiim": dict(
  title="Siete días limpios (shivá nekiim): la cuenta – Maayan",
  desc="Maayan cuenta los siete días limpios desde el hefsek tahará, recuerda las bedicot de la mañana y de la tarde y marca la noche de la mikve. Gratis.",
  link=("Cuenta de los siete días limpios y bedicot", "Qué día de la cuenta es, y un recordatorio para cada bedicá."),
  h1="La cuenta de los siete días limpios, sin calcular a mano",
  lede="Maayan cuenta los siete días limpios (shivá nekiim) desde el hefsek tahará anotado, muestra qué día es y recuerda las bedicot.",
  sections=[
    ("Qué hace Maayan durante los siete días limpios", [
      "Cuando se anota un hefsek tahará limpio, Maayan abre la cuenta de los siete días limpios. La pantalla «Hoy» muestra el día actual de la cuenta, del día 1 al día 7, con un anillo de progreso, y la próxima fecha.",
      "En el calendario, hebreo o civil, los siete días aparecen marcados junto con los días de nidá, la noche de la mikve y las onot de separación. Las anotaciones y la cuenta quedan solo en el teléfono."]),
    ("Cómo funciona, paso a paso", [
      ["Se anota el inicio del período y después el hefsek tahará, con la fecha y la hora.",
       "Maayan cuenta siete días, a partir del día siguiente al hefsek.",
       "Cada día llegan dos recordatorios de bedicá: por la mañana, a la hora elegida (08:00 por defecto), y antes de la puesta del sol (una hora antes, por defecto).",
       "Cada bedicá se anota con un toque, desde el botón «Registrar».",
       "El séptimo día, Maayan muestra la noche de la mikve prevista y la hora de la salida de las estrellas."],
      "Un día terminado sin bedicá anotada aparece en «Puntos a aclarar». Si la bedicá se hizo, todavía se puede anotar después. Una bedicá anotada de noche o antes del alba no se cuenta como la bedicá de ese día, y Maayan la señala como punto a aclarar."]),
    ("Adaptación a la costumbre y a la indicación del Rav", [
      "En las costumbres que ofrece Maayan, el ajuste por defecto es un recordatorio de bedicá por la mañana y antes de la puesta del sol, cada uno de los siete días. Según una indicación recibida, los recordatorios se pueden limitar al primer y al séptimo día.",
      "La hora del recordatorio de la mañana y el número de minutos antes de la puesta del sol se pueden cambiar. La puesta del sol se calcula según el lugar elegido, también en viajes.",
      "Los recordatorios son discretos por defecto: la notificación dice solo «Recordatorio personal»."]),
    ("Lo que queda para el Rav", [
      "Maayan no decide la halajá. Anota, cuenta y recuerda. En caso de duda, por ejemplo un día sin bedicá anotada, remite a un Rav y no decide.",
      "Un recordatorio invita a anotar: no afirma que la bedicá se haya hecho. Las notificaciones dependen de los ajustes del teléfono y pueden retrasarse: no hay que confiar solo en ellas."]),
  ],
  faq=[
    ("¿Desde qué día empieza Maayan a contar los siete días limpios?", "Desde el día siguiente a un hefsek tahará anotado como limpio. Un hefsek anotado después de la puesta del sol se comprueba frente a la puesta del sol, y Maayan explica al anotarlo si la cuenta se abre."),
    ("¿Se pueden limitar los recordatorios al primer y al séptimo día?", "Sí. Los ajustes ofrecen recordatorios por la mañana y por la tarde cada día, o recordatorios el primer y el séptimo día, según la indicación recibida del Rav."),
    ("¿Qué ocurre si un día no se anotó ninguna bedicá?", "El día aparece en «Puntos a aclarar». Si la bedicá se hizo, se anota. Si no, Maayan remite a un Rav y no decide por sí misma."),
  ]),

"leil-tevila": dict(
  title="Noche de la mikve: cálculo y preparación – Maayan",
  desc="Maayan calcula la noche de la mikve desde el hefsek tahará, la muestra con la hora de salida de las estrellas, la recuerda y abre una lista de preparación.",
  link=("Cálculo de la noche de la mikve y lista de preparación", "Qué noche, a qué hora, y qué preparar."),
  h1="El cálculo de la noche de la mikve, con lista de preparación",
  lede="Maayan muestra la noche de la mikve desde que se anota el hefsek tahará, con la hora de la salida de las estrellas en el lugar elegido.",
  sections=[
    ("Qué hace Maayan antes de la noche de la mikve", [
      "Maayan calcula la noche de la mikve: la que sigue al séptimo de los siete días limpios. La fecha aparece en la pantalla «Hoy», en la lista de fechas y en el calendario, hebreo o civil.",
      "Se presenta como «Noche de tevilá prevista»: una fecha para organizarse, sujeta a la cuenta completa, a las bedicot y a los puntos por aclarar."]),
    ("Cómo funciona, paso a paso", [
      ["Se anota un hefsek tahará. Desde ese momento, esa noche queda marcada en el calendario.",
       "El séptimo día, la pantalla «Hoy» muestra la hora de la salida de las estrellas de esa noche.",
       "El séptimo día y esa noche se abre el botón «Preparación para la mikve», con una lista para marcar.",
       "El recordatorio llega a la salida de las estrellas.",
       "Después de la tevilá, se anota con un toque y el diario se actualiza."],
      "La lista: coordinar con la mikve, quitar joyas y obstrucciones, cuidado de uñas, baño y lavado del cabello, peinar el cabello, comprobar que no haya obstrucciones, toalla y ropa limpia, y artículos personales. Las marcas quedan solo en el teléfono, como todo el diario."]),
    ("Adaptación a la costumbre, al lugar y al calendario", [
      "La hora de la salida de las estrellas se calcula según la costumbre elegida y el lugar, también en viajes. El método de cálculo se puede cambiar en los ajustes según la indicación del Rav. La salida y la puesta del sol y la salida de las estrellas aparecen cada día en la pantalla «Hoy».",
      "Cuando la fecha cae en viernes por la noche, en Yom Tov, en Yom Kipur o en Tishá beAv, Maayan lo señala de antemano como punto a aclarar. No mueve la fecha por sí misma. Cuando no se puede calcular la salida de las estrellas para un lugar y una fecha, Maayan indica que hace falta una indicación personal y no fija hora.",
      "Las fechas se pueden exportar al calendario del teléfono, con un texto discreto."]),
    ("Lo que queda para el Rav", [
      "Maayan no decide la halajá. La fecha mostrada sirve para organizarse y no es una confirmación para la tevilá. En caso de duda, y ante cualquier pregunta sobre el momento de la tevilá o los preparativos, Maayan remite a un Rav.",
      "Las notificaciones dependen de los ajustes del teléfono y pueden retrasarse: no hay que confiar solo en ellas."]),
  ],
  faq=[
    ("¿Cuándo muestra Maayan la noche de la mikve?", "En cuanto se anota un hefsek tahará que abre la cuenta. La fecha es la noche que sigue al séptimo día, con la hora de la salida de las estrellas en el lugar elegido."),
    ("¿Y si la noche de la mikve cae en viernes por la noche o en una festividad?", "Maayan lo señala con antelación como punto a aclarar, para que haya tiempo de coordinar con el Rav y con la mikve. No mueve la fecha por sí misma."),
    ("¿Dónde está la lista de preparación para la mikve?", "La lista se abre desde la noche de la mikve: en la pantalla «Hoy» el séptimo día y la noche de la mikve, y desde la noche de tevilá en la lista de fechas y en el calendario."),
  ]),

"onot-prisha": dict(
  title="Onot y veset: calendario de separación – Maayan",
  desc="Maayan calcula veset hajódesh, haflagá y oná beinonit, y Or Zarúa según la costumbre, y las marca en un calendario hebreo o civil. Gratis y privado.",
  link=("Cálculo de las onot de separación (veset)", "Veset hajódesh, haflagá y oná beinonit, según la costumbre."),
  h1="Las onot de separación, calculadas según la costumbre",
  lede="A partir de cada inicio del período, Maayan calcula veset hajódesh, haflagá y oná beinonit, y las marca en el calendario.",
  sections=[
    ("Qué calcula Maayan", [
      "A partir de cada inicio del período anotado, Maayan calcula las próximas onot de separación: veset hajódesh, haflagá y oná beinonit, y la oná de Or Zarúa en las costumbres que la observan.",
      "Cada oná se muestra con su fecha hebrea, la indicación de día o de noche, y sus horas de comienzo y de fin según la salida y la puesta del sol en el lugar elegido."]),
    ("Cómo funciona, paso a paso", [
      ["Se anota un inicio del período, con fecha y hora. Maayan lo asigna a la oná del día o de la noche según las horas del lugar.",
       "Desde la primera anotación se calculan veset hajódesh y oná beinonit. Desde la segunda se calcula también la haflagá. También se pueden introducir ciclos anteriores.",
       "Las onot quedan marcadas en el calendario, hebreo o civil, y figuran en la lista de fechas, cada una con su regla de cálculo.",
       "Antes de cada oná llega un recordatorio discreto: antes de la puesta del sol para una oná de noche, y por la mañana para una oná de día."]]),
    ("Qué se calcula en cada costumbre", [
      "La costumbre se elige en dos pasos: sefardí, ashkenazí o Jabad, y después el criterio. Qué calcula Maayan en cada elección:",
      ("ul", ["Rav Ovadia Yosef: oná beinonit el día 30, sin oná de Or Zarúa.",
              "Ben Ish Jai: como la elección anterior, más la oná de Or Zarúa.",
              "Ashkenazí (estándar): oná beinonit los días 30 y 31, y la oná de Or Zarúa.",
              "Día completo (Kreiti uPleiti): oná beinonit de veinticuatro horas, los días 30 y 31, y la oná de Or Zarúa.",
              "Jabad: una haflagá contada en onot desde el hefsek tahará, y una oná beinonit de veinticuatro horas el día 30."]),
      "Cada ajuste se puede cambiar en «Ajuste personal según la indicación de su rabino», y también se puede introducir una oná a mano según una indicación recibida."]),
    ("Lo que queda para el Rav", [
      "Maayan no decide la halajá y no establece un veset kavúa. Cuando las anotaciones forman un patrón que se repite, indica que puede tratarse de un ciclo fijo, remite a un Rav y sigue calculando con normalidad.",
      "Durante el embarazo, después de un parto, en la lactancia y con tratamiento hormonal, el cálculo habitual queda suspendido, y se pueden introducir onot según una indicación recibida. En caso de duda, Maayan indica «Consultar a un Rav» y no decide."]),
  ],
  faq=[
    ("¿Qué onot de separación calcula Maayan?", "Veset hajódesh, haflagá y oná beinonit, y la oná de Or Zarúa en las costumbres que la observan. Los días y las onot siguen la costumbre elegida."),
    ("¿Maayan establece un veset kavúa?", "No. Cuando aparece un patrón que se repite, Maayan indica que puede tratarse de un ciclo fijo y remite a un Rav. Mientras tanto sigue calculando como de costumbre."),
    ("¿Se puede cambiar un ajuste según la indicación del Rav?", "Sí. Cada ajuste se puede cambiar en «Ajuste personal según la indicación de su rabino», por ejemplo «Tener en cuenta también el día 31» o la oná de Or Zarúa."),
  ]),

"hefsek-tahara": dict(
  title="Hefsek tahará: recordatorio y registro – Maayan",
  desc="Maayan recuerda el hefsek tahará una hora antes de la puesta del sol, comprueba la hora anotada y explica cuándo no se abre la cuenta. Gratis.",
  link=("Hefsek tahará: recordatorio y registro", "Un recordatorio antes de la puesta del sol, y la hora comprobada."),
  h1="Hefsek tahará: recordatorio antes de la puesta del sol y registro claro",
  lede="Maayan recuerda el hefsek tahará antes de la puesta del sol y compara la hora anotada con la hora local de la puesta del sol.",
  sections=[
    ("Qué hace Maayan en torno al hefsek tahará", [
      "Maayan calcula el primer día posible para el hefsek tahará según los días de espera de la costumbre elegida, y envía un recordatorio antes de la puesta del sol.",
      "Cuando se anota el hefsek, compara su hora con la hora local de la puesta del sol. Solo un hefsek anotado como limpio abre la cuenta de los siete días limpios, y Maayan nunca lo anota por sí misma."]),
    ("Cómo funciona, paso a paso", [
      ["Se anota el inicio del período.",
       "Maayan muestra esa primera fecha. El recordatorio llega una hora antes de la puesta del sol por defecto, ajustable entre 5 y 120 minutos.",
       "Si ese día no se anota, el recordatorio pasa al día siguiente.",
       "Se anota el hefsek, con la hora.",
       "El formulario comprueba mientras se escribe. Un hefsek anotado después de la puesta del sol, antes del fin de los días de espera o sin inicio del período anotado no abre la cuenta, y el formulario explica por qué."],
      "Cuando la hora anotada está en los tres minutos anteriores a la puesta del sol, el formulario pide marcar que el hefsek se hizo antes de ella. Esa hora se calcula según el lugar elegido, también en viajes, y aparece en la explicación del formulario.",
      "El recordatorio es discreto por defecto: la notificación dice solo «Recordatorio personal»."]),
    ("Adaptación a la costumbre y a la indicación del Rav", [
      "Los días de espera siguen la costumbre elegida. Se pueden cambiar en el ajuste «Días de espera antes del hefsek».",
      "En los criterios sefardíes de Maayan, un hefsek anotado poco después de la puesta del sol se trata según el criterio elegido. Maayan lo indica y remite a confirmarlo con el Rav.",
      "Una consulta al Rav no detiene el cálculo: cuando el Rav indicó que el hefsek es válido, se anota la indicación y la cuenta se abre con una nota visible."]),
    ("Lo que queda para el Rav", [
      "Maayan no decide la halajá. No determina si un hefsek es válido. Compara lo anotado con las horas y los ajustes y, en caso de duda, remite a un Rav.",
      "Un recordatorio es solo un recordatorio. Las notificaciones dependen de los ajustes del teléfono y pueden retrasarse: no hay que confiar solo en ellas."]),
  ],
  faq=[
    ("¿Cuándo llega el recordatorio del hefsek tahará?", "Una hora antes de la puesta del sol en el lugar elegido, el primer día posible para el hefsek según los días de espera. El número de minutos se puede ajustar entre 5 y 120."),
    ("¿Por qué no empezó la cuenta después de anotar el hefsek?", "Maayan explica el motivo en el formulario y en la ventana que aparece después de guardar: una hora posterior a la puesta del sol, un hefsek antes del fin de los días de espera, o un inicio del período sin anotar."),
    ("¿Se puede cambiar el número de días de espera?", "Sí. El ajuste «Días de espera antes del hefsek» sigue la costumbre elegida y se puede cambiar según la indicación del Rav."),
  ]),
},
}

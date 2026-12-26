# sk: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('md111', 'returnee', 'B', 'rooftop', 'യൂണിക്ക് ഐഡി\nഎങ്ങനെ കിട്ടും?', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാർട്ടപ്പ് മിഷന്റെ ഐഡി കൊണ്ട് എന്താണ് പ്രയോജനം?'), ('V', 'V', 'ആര്യേ, ഗ്രാന്റുകൾ കിട്ടാൻ ഇത് വേണം.'), ('A', 'A', 'പോർട്ടൽ വഴി ഇതിനായി അപേക്ഷിക്കാം.'), ('V', 'wide', 'ശരിയായ രീതിയിൽ അപേക്ഷ സമർപ്പിക്കുക.')],
 'സ്റ്റാർട്ടപ്പ് വളർച്ചയ്ക്ക്\nഐഡി സഹായം', topics.CTAS['sk'][0], theme='new',
 cap_ml='കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ Unique ID ലഭിക്കുന്നതിന്റെ പ്രയോജനങ്ങൾ എന്തൊക്കെയാണ്? അറിയാൻ കൂടെയുണ്ടാകൂ.',
 cap_en='What are the benefits of getting a KSUM Unique ID? Stay tuned to know more.',
 cap_mg='KSUM Unique ID-ന്റെ benefits എന്തൊക്കെയാണു്? Details അറിയാം.')

desk('mk003', 'idea_stage', 'A', 'KSUM ഐഡിയ ഗ്രാന്റ്\nഅക്കൗണ്ടിൽ എത്താൻ?', [('W', 'wide', 'സത്യം പറ, ഷബ്നയ്ക്ക് ഐഡിയ ഗ്രാന്റ് കിട്ടി, മുഴുവൻ തുകയും പെട്ടെന്ന് തന്നെ അക്കൗണ്ടിൽ വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പകുതി തുക മാത്രമേ ആദ്യം കിട്ടൂ.'), ('W', 'close', 'ബാക്കി പകുതി കിട്ടാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('K', 'panel:docs', 'അവൾ ഇന്റർമീഡിയറ്റ് റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും നൽകണം.'), ('K', 'panel:office', 'കമ്പനിയും KSUM യൂണിക്ക് ഐഡിയും ഇതിന് നിർബന്ധമാണ്.'), ('W', 'think:phone', 'ഇതിനിടയിൽ സ്വന്തം ശമ്പളം ഇതിൽ നിന്ന് എടുക്കാൻ പറ്റുമോ?'), ('K', 'panel:cross', 'ഫൗണ്ടറുടെ ശമ്പളമോ വാടകയോ ഈ ഗ്രാന്റ് തുക ഉപയോഗിച്ച് കൊടുക്കാൻ പാടില്ല.'), ('K', 'panel:scale', 'കൂടാതെ സ്വന്തം മാർജിൻ തുകയും ഇതിനൊപ്പം ചേർക്കേണ്ടതുണ്ട്.'), ('W', 'gag:shake', 'അയ്യോ, കാര്യങ്ങൾ ഇത്രയും കർശനമാണോ!'), ('K', 'react:laugh', 'ആദ്യം നിയമങ്ങളും നിബന്ധനകളും കൃത്യമായി മനസ്സിലാക്കുക.'), ('W', 'close', 'ശരി, ഞാൻ ബാക്കി വിവരങ്ങൾ നോക്കാം.')],
 'ഗ്രാന്റ് കിട്ടാൻ\nനിയമങ്ങൾ പാലിക്കൂ', topics.CTAS['sk'][0], example='ഷബ്ന', theme='faq', opener='idea',
 cap_ml='KSUM ഐഡിയ ഗ്രാന്റ് ലഭിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഗ്രാന്റ് തുക ഘട്ടം ഘട്ടമായാണ് ലഭിക്കുന്നത്.',
 cap_en='Important points to know about KSUM idea grants and their disbursement process.',
 cap_mg='KSUM grants rules.')


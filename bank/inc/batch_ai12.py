# inc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('ibd084', 'grant_hunt', 'B', 'office', 'ഉടൻ അയക്കൂ എന്ന് മെയിൽ\nകയ്യിൽ രേഖകൾ ഇല്ല!', [('A', 'wide', 'രാഹുലേ, ഗ്രാന്റ് തുക ചെലവഴിച്ചതിന്റെ യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് ചോദിച്ച് മെയിൽ വന്നു.'), ('V', 'V', 'നേഹ, ബില്ലുകളും കണക്കുകളും എവിടെയൊക്കെ വെച്ചു എന്ന് ഓർമ്മയില്ല.'), ('A', 'A', 'കൃത്യമായ കണക്കുകൾ ഇല്ലെങ്കിൽ അടുത്ത ഗഡു തടസ്സപ്പെടാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കണക്കുകൾ സൂക്ഷിച്ചില്ലെങ്കിൽ\nഗ്രാന്റ് നഷ്ടപ്പെടാം', topics.CTAS['inc'][0], theme='new',
 cap_ml='ഗ്രാന്റ് ഫണ്ട് യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് എങ്ങനെ നൽകണം? അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='How to handle grant utilization certificates and reports. Comment to know more.',
 cap_mg='Utilization certificate engane submit cheyyanam? Comment cheyyu.')

desk('ibk003', 'grant_hunt', 'A', 'ഇൻക്യുബേഷനിൽ ഫണ്ടിംഗ് കിട്ടുമോ?', [('W', 'wide', 'ഇൻക്യുബേഷൻ സെന്ററിൽ ചേർന്നാൽ ഉടൻ ഫണ്ടിംഗ് കിട്ടുമെന്നാണ് ഞാൻ കരുതിയത്, ഇത് ശരിയാണോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ഇർഫാൻ ചെയ്തതുപോലെ നീയും ശരിയായ രീതി മനസ്സിലാക്കണം.'), ('W', 'close', 'അവൻ അവിടെ നിന്നും എന്തൊക്കെയാണ് നേടിയത്?'), ('K', 'panel:docs', 'ഇൻക്യുബേഷൻ എന്നത് ഫണ്ടിംഗ് അല്ല, വർക്ക്സ്പേസും മെന്റർഷിപ്പും ആണ് ലഭിക്കുന്നത്.'), ('K', 'panel:growth', 'അവൻ ആ ഇൻക്യുബേഷൻ കരാറിലെ വ്യവസ്ഥകൾ കൃത്യമായി വായിച്ചു മനസ്സിലാക്കി.'), ('W', 'think:laptop', 'അപ്പോൾ ഇക്വിറ്റിയും മറ്റ് കാര്യങ്ങളും ഞാൻ ശ്രദ്ധിക്കണമായിരുന്നോ?'), ('K', 'panel:scale', 'ഐപി ഉടമസ്ഥത നിന്റെ കൈവശം തന്നെ സൂക്ഷിക്കാൻ ശ്രദ്ധിക്കുക.'), ('K', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.'), ('W', 'react:laugh', 'ഞാൻ ഉടൻ തന്നെ കരാറിലെ വ്യവസ്ഥകൾ പരിശോധിക്കാം.')],
 'ഇൻക്യുബേഷൻ കരാർ വായിക്കൂ,\nവ്യവസ്ഥകൾ മനസ്സിലാക്കൂ.', topics.CTAS['inc'][1], example='ഇർഫാൻ', theme='faq', opener='laptop',
 cap_ml='ഇൻക്യുബേഷനും ഫണ്ടിംഗും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് അറിയാമോ? കരാറുകൾ വായിച്ചു മനസ്സിലാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Understand the difference between incubation and funding for startups. Comment your doubts below.',
 cap_mg='സ്റ്റാർട്ടപ്പ് ഇൻക്യുബേഷനെക്കുറിച്ചുള്ള സംശയങ്ങൾ ചോദിക്കൂ.')

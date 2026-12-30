# pay: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

toon('pyx14', 'ten_staff', 'B', {'A': 'ലിജോ', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'പത്ത് സ്റ്റാഫായാൽ\nഇഎസ്ഐ ഉടൻ\nവരുമോ?', [('A', 'അമ്മൂമ്മേ, കടയിൽ പത്ത് സ്റ്റാഫായാൽ ഉടൻ ഇഎസ്ഐ വരുമോ?'), ('B', 'ലിജോ, പത്ത് ജീവനക്കാരായ സ്ഥാപനങ്ങളിൽ ESIC നിയമം ബാധകമാണ്.'), ('A', 'അതറിയാം. തുക എപ്പോൾ അടയ്ക്കണം?'), ('B', 'മാസം കഴിഞ്ഞു പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കണം. നിയമങ്ങൾ പാലിക്കുക.')],
 {'title': 'ഇഎസ്ഐ നിയമം', 'rows': [('സ്റ്റാഫ്', 'പത്ത് പേർ'), ('അടയ്ക്കേണ്ടത്', 'പതിനഞ്ച് ദിവസത്തിനകം'), ('പങ്ക്', 'തൊഴിലാളിയും ഉടമയും')], 'total': ('ശ്രദ്ധിക്കുക', 'കൃത്യമായി അടയ്ക്കുക')},
 ['പത്ത് പേർ ആയാൽ ESIC ബാധകമാണ്.', 'മാസം കഴിഞ്ഞു പതിനഞ്ച് ദിവസത്തിനകം തുക അടയ്ക്കണം.'],
 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.\nസ്ഥാപനം സുരക്ഷിതമായി നടത്തുക.', topics.CTAS['pay'][0], mentor='B', series='ലിജോയുടെ ബേക്കറി', ep=14, next='അടുത്ത നിയമം', scene='shop', theme='faq',
 cap_ml='ലിജോയുടെ ബേക്കറി, എപ്പിസോഡ് 14: പത്ത് സ്റ്റാഫായാൽ ഇഎസ്ഐ നിയമങ്ങൾ എങ്ങനെ പാലിക്കണം എന്ന് അമ്മൂമ്മ പറഞ്ഞുതരുന്നു. ഈ നിയമങ്ങൾ ഓരോ ഉടമയും അറിഞ്ഞിരിക്കേണ്ടതാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. പുതിയ എപ്പിസോഡുകൾക്കായി ഫോളോ ചെയ്യൂ ESIC എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Lijoyude Bakery, episode 14: Ammumma explains ESIC rules for ten staff. Comment your questions and follow for more. Comment ESIC.',
 cap_mg='Lijoyude Bakery, episode 14: Ammumma paranjutaru ten staff-nodu ESIC-nte karyangal. Comment cheyyoo ESIC.')

desk('pyk004', 'first_hire', 'A', 'എംപ്ലോയീസ് പ്രൊവിഡന്റ് ഫണ്ട്\nപരിധി കൂടിയോ?', [('W', 'wide', 'സത്യം പറ, EPF വേജ് സീലിംഗ് ഇരുപത്തിയയ്യായിരമായി ഉയർന്നത് ഞാൻ അറിയാൻ വൈകിയോ?'), ('K', 'react:shock', 'അതെ. പക്ഷേ എംപ്ലോയീസ് പ്രൊവിഡന്റ് ഫണ്ട് നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കണം.'), ('W', 'close', 'ഇത് പുതിയ തൊഴിലാളികൾക്ക് ബാധകമാണോ?'), ('K', 'panel:docs', 'ഷീല തന്റെ സ്ഥാപനത്തിലെ ഇരുപതിൽ കൂടുതൽ ജീവനക്കാർക്കായി EPF കൃത്യമായി നൽകി.'), ('K', 'panel:tick', 'പതിനേഴ് സെപ്റ്റംബർ രണ്ടായിരത്തി ഇരുപത്തിയാറ് മുതൽ വേജ് സീലിംഗ് ഇരുപത്തിയയ്യായിരമായി.'), ('W', 'think:laptop', 'ഞാൻ ഇതുവരെ പഴയ നിയമമാണ് നോക്കിയിരുന്നത് എന്ന് ഓർക്കുന്നു.'), ('K', 'panel:certificate', 'നാല് ലേബർ കോഡുകൾ നിലവിൽ വന്നതും എല്ലാവരും അറിഞ്ഞിരിക്കണം.'), ('K', 'panel:shield', 'അപ്പോയിന്റ്മെന്റ് ലെറ്ററും അലവൻസുകളും നിയമപ്രകാരം നൽകുക.'), ('W', 'gag:papers', 'പേപ്പറുകൾ എല്ലാം പെട്ടെന്ന് ശരിയാക്കണമെന്ന് കരുതി ഇരിക്കുന്നു.'), ('K', 'react:laugh', 'നിയമങ്ങൾ കൃത്യമായി പാലിച്ചാൽ പിന്നെ പേടിക്കേണ്ട കാര്യമില്ലല്ലോ.'), ('W', 'close', 'ശരി, ഞാൻ ഇപ്പൊത്തന്നെ കാര്യങ്ങൾ ശരിയാക്കാം.')],
 'EPF നിയമങ്ങൾ\nശ്രദ്ധിക്കുക', topics.CTAS['pay'][1], example='ഷീല', theme='faq', opener='docs',
 cap_ml='EPF വേജ് സീലിംഗ് മാറ്റങ്ങൾ അറിഞ്ഞോ? ശരിയായ രീതികൾ അറിയൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Did you know the updated EPF wage ceiling? Know the rules. Drop your questions in comments.',
 cap_mg='EPF നിയമങ്ങൾ')


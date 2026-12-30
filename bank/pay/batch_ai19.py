# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd099', 'twenty_staff', 'B', 'library', 'ഇരുപത് ജീവനക്കാരെന്നാൽ പിഎഫ് നിയമം', [('A', 'wide', 'അനൂപേ, സ്ഥാപനത്തിൽ ഇരുപത് ജീവനക്കാരായാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ഗ്രീഷ്മേ, പിഎഫ് നിയമങ്ങൾ എപ്പോഴാണ് ബാധകമാകുന്നത്?'), ('A', 'A', 'ഇരുപതോ അതിൽ അധികമോ പേരുള്ള ഇടങ്ങളിൽ ഇത് ബാധകമാണ്.'), ('V', 'wide', 'പുതിയ ശമ്പള പരിധി കൂടി കണക്കിലെടുക്കുക.')],
 'നിയമപരമായ കാര്യങ്ങൾ\nശ്രദ്ധിക്കുക. കൃത്യത\nപാലിക്കുക.', topics.CTAS['pay'][1], theme='new',
 cap_ml='ജീവനക്കാരുടെ എണ്ണം ഇരുപത് തികയുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.\nഇത് ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important rules when your staff count reaches twenty.\nShare this with your business circle.',
 cap_mg='Twenty staff aayal PF enthu cheythu?\nOruthenu send cheythu kodukku.')

desk('pyk005', 'salary_split', 'A', 'അശ്വതി ശമ്പള ഘടന മാറ്റിയപ്പോൾ!', [('W', 'wide', 'ശമ്പളം കൊടുക്കുമ്പോൾ അലവൻസ് കൂട്ടി വെച്ചാൽ രക്ഷപ്പെടുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അശ്വതി പുതിയ ലേബർ കോഡ് നിയമങ്ങൾ അറിയണം.'), ('W', 'close', 'അലവൻസ് അമ്പതു ശതമാനത്തിൽ അധികമായാൽ എന്താണ് പ്രശ്നം?'), ('K', 'panel:docs', 'അമ്പതു ശതമാനത്തിൽ കൂടുതലുള്ള അലവൻസുകൾ ശമ്പളത്തോടൊപ്പം കൂട്ടും.'), ('K', 'panel:scale', 'ഇത് ആകെ ശമ്പള കണക്കുകളെ നേരിട്ട് ബാധിക്കുന്ന കാര്യമാണ്.'), ('W', 'think:laptop', 'ശമ്പള ഘടന വീണ്ടും മാറ്റിയെഴുതേണ്ടി വരുമോ?'), ('K', 'panel:tick', 'അതെ, നിയമപ്രകാരം ശമ്പള കണക്കുകൾ കൃത്യമായി പാലിക്കണം.'), ('K', 'panel:office', 'തൊഴിൽ നിയമങ്ങൾ വ്യവസ്ഥ ചെയ്യുന്ന രീതിയിൽ മാറ്റങ്ങൾ വരുത്തുക.'), ('W', 'gag:papers', 'കണക്കുകൾ വീണ്ടും നോക്കേണ്ടി വരുമല്ലോ ദൈവമേ!'), ('K', 'wide', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞാൽ സ്ഥാപനം സുഗമമായി നടക്കും.'), ('W', 'close', 'ശരി, ഈ കണക്കുകൾ ഉടൻ തന്നെ ശരിയാക്കാം.')],
 'ശമ്പള ഘടന\nകൃത്യമാക്കുക', topics.CTAS['pay'][0], example='അശ്വതി', theme='faq', opener='notice',
 cap_ml='ശമ്പള ഘടനയും അലവൻസ് നിയമങ്ങളും എന്തൊക്കെയാണ്? പുതിയ ലേബർ കോഡ് വ്യവസ്ഥകൾ അറിയൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='How to structure salaries correctly? Understand the new labour code rules. Comment your questions below.',
 cap_mg='ശമ്പള ഘടന ശരിയാണോ?')


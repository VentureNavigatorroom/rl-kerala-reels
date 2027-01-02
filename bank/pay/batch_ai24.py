# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('pyd118', 'first_hire', 'A', 'office', 'നിയമന കത്ത് നൽകിയില്ലെങ്കിൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'രാഹുലേ, പുതിയ ആളെ എടുത്തു, പേപ്പർ ഒന്നും തന്നില്ല.'), ('V', 'V', 'നേഹ, അതൊരു പ്രശ്നമാകുമോ?'), ('A', 'A', 'നിയമന കത്ത് നിർബന്ധമാണ് എന്ന് ലേബർ കോഡുകൾ പറയുന്നു.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കൃത്യമായ രേഖകൾ വേണം\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['pay'][1], theme='faq',
 cap_ml='പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ നിയമന കത്ത് നൽകേണ്ടത് നിർബന്ധമാണ്. ഇത് ലേബർ കോഡ് നിയമങ്ങളുടെ ഭാഗമാണ്. ഈ വിഷയം നിങ്ങളുടെ സ്ഥാപനത്തിൽ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Giving an appointment letter to new staff is mandatory under the Labour Codes. Do you follow this practice in your business?',
 cap_mg='പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ നിയമന കത്ത് നൽകേണ്ടത് നിർബന്ധമാണ്. ലേബർ കോഡ് നിയമങ്ങൾ അറിയാൻ ഈ പോസ്റ്റ് ഷെയർ ചെയ്യൂ.')

duo('pyd119', 'ten_staff', 'A', 'library', 'പത്ത് പേരായി,\nഇഎസ്ഐ എപ്പോൾ വേണം?', [('A', 'wide', 'അനൂപേ, സ്റ്റാഫിന്റെണ്ണം പത്തായി, ഇനി എന്ത് ചെയ്യും?'), ('V', 'V', 'ഗ്രീഷ്മേ, അറിയിപ്പുകൾ വല്ലതും വന്നോ?'), ('A', 'A', 'സ്ഥാപനത്തിൽ പത്ത് പേരായപ്പോൾ തന്നെ ഇഎസ്ഐ ബാധകമായി.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'തീയതികൾ ശ്രദ്ധിക്കുക\nസമയം തെറ്റരുത്', topics.CTAS['pay'][0], theme='new',
 cap_ml='പത്ത് പേരിൽ കൂടുതൽ സ്റ്റാഫുകൾ ഉള്ള സ്ഥാപനങ്ങളിൽ ഇഎസ്ഐ നിയമങ്ങൾ ബാധകമാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് ബാധകമാണോ?',
 cap_en='Establishments with 10 or more employees need to comply with ESIC rules. Check your staff count today.',
 cap_mg='പത്ത് പേരിൽ കൂടുതൽ സ്റ്റാഫുകൾ ആയാൽ ഇഎസ്ഐ നിയമങ്ങൾ ശ്രദ്ധിക്കണം. ഇതേക്കുറിച്ച് എന്താണ് അഭിപ്രായം?')

duo('pyd121', 'salary_split', 'B', 'hospital', 'അലവൻസ് കൂടിയാൽ\nശമ്പള കണക്ക് മാറുമോ?', [('A', 'wide', 'ജോസഫേ, അലവൻസ് കൂട്ടി കൊടുത്തു, കണക്ക് ശരിയാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, പരിധി നോക്കിയോ?'), ('A', 'A', 'അമ്പത് ശതമാനത്തിൽ കൂടിയ അലവൻസുകൾ വീണ്ടും ശമ്പളത്തോടൊപ്പം കൂട്ടും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ശമ്പള ഘടന ശരിയാക്കുക\nതെറ്റുകൾ ഒഴിവാക്കുക', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ശമ്പളത്തിലെ അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് വേതനത്തോടൊപ്പം ചേർക്കേണ്ടി വരും. ഇതേക്കുറിച്ച് സംശയങ്ങളുണ്ടോ?',
 cap_en='Allowances exceeding fifty percent of the pay are added back to wages under current rules.',
 cap_mg='ശമ്പള ഘടന തയ്യാറാക്കുമ്പോൾ ഈ നിയമം ശ്രദ്ധിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.')

duo('pyd123', 'first_hire', 'B', 'gym', 'ഇഎസ്ഐ അടയ്ക്കാൻ\nഏത് തീയതി വരെ സമയം?', [('A', 'wide', 'ജസ്റ്റിനേ, മാസാവസാനം ആയി, ഇഎസ്ഐ അടയ്ക്കാൻ മറന്നു.'), ('V', 'V', 'റിയാ, എപ്പോഴാണ് അവസാന തീയതി?'), ('A', 'A', 'കലണ്ടർ മാസം കഴിഞ്ഞ് പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'സമയബന്ധിതമായി അടയ്ക്കുക\nപിഴ ഒഴിവാക്കുക', topics.CTAS['pay'][0], theme='faq',
 cap_ml='ഓരോ മാസത്തെയും ഇഎസ്ഐ തുക അടുത്ത മാസം പതിനഞ്ച് ദിവസത്തിനകം അടച്ചിരിക്കണം. തീയതി തെറ്റിക്കാതെ നോക്കുക.',
 cap_en='ESIC contributions must be deposited within fifteen days of the end of each calendar month.',
 cap_mg='ഇഎസ്ഐ അടയ്ക്കേണ്ട അവസാന തീയതി എപ്പോഴാണെന്ന് ഓർക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.')

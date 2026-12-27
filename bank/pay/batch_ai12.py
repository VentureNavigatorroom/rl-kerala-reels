# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd069', 'twenty_staff', 'B', 'library', 'ഇരുപത് ജീവനക്കാരായാൽ\nപിഎഫ് എപ്പോൾ വരും?', [('A', 'wide', 'അനൂപേ, കമ്പനിയിൽ സ്റ്റാഫ് ഇരുപത് പേരായി വളർന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി പിഎഫ് രജിസ്ട്രേഷൻ നിർബന്ധമാണോ?'), ('A', 'A', 'ഇരുപതോ അതിൽ കൂടുതലോ ജീവനക്കാരുണ്ടെങ്കിൽ പിഎഫ് വേണം.'), ('V', 'wide', 'പുതിയ ശമ്പള പരിധി കൂടി ഇതിനായി കണക്കിലെടുക്കണം.')],
 'ഇരുപത് സ്റ്റാഫായാൽ\nപിഎഫ് ഉടൻ നോക്കൂ', topics.CTAS['pay'][1], theme='crm',
 cap_ml='സ്റ്റാഫ് ഇരുപത് തികയുമ്പോൾ പിഎഫ് നിയമങ്ങൾ എങ്ങനെ ബാധകമാകുന്നു? PAYROLL എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Check EPF compliance requirements when your staff count reaches twenty. Comment PAYROLL for details.',
 cap_mg='Staff 20 aayal EPF rules enthanu? Comment PAYROLL.')

duo('pyd070', 'salary_split', 'A', 'home', 'ശമ്പളത്തിൽ അലവൻസ്\nപകുതിയിൽ കൂടിയാൽ?', [('A', 'wide', 'അരുണേ, ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടി ശമ്പളം വെച്ചു.'), ('V', 'V', 'സ്നേഹേ, ഇങ്ങനെ നൽകിയാൽ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'പകുതിയിൽ കൂടുതൽ അലവൻസ് വന്നാൽ അത് ശമ്പളത്തോടൊപ്പം കൂട്ടും.'), ('V', 'wide', 'ലേബർ കോഡ് പ്രകാരം ഇത് പരിശോധനയിൽ വരും.')],
 'ശമ്പള സ്പ്ലിറ്റ്\nനിയമം അറിയൂ', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ശമ്പളത്തിലെ അലവൻസ് പരിധി കവിഞ്ഞാൽ വരുന്ന മാറ്റങ്ങൾ എന്തൊക്കെയാണ്? PAYROLL എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know how allowances above fifty percent affect employee wage calculations. Comment PAYROLL for details.',
 cap_mg='Salary allowance 50 percent koodiyaalulla prasnam. Comment PAYROLL.')


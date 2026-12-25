# team: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd054', 'hr_policy', 'A', 'office', 'പത്ത് സ്റ്റാഫുള്ള ഷോപ്പിൽ\nപോഷ് കമ്മിറ്റി ഇല്ലെങ്കിൽ\nപിഴ എത്ര?', [('A', 'wide', 'രാഹുലേ, പത്ത് പേരിൽ കൂടുതലുള്ള സ്ഥാപനത്തിൽ POSH കമ്മിറ്റി വേണം.'), ('V', 'V', 'നേഹ, ഇത് നിയമപരമായി നിർബന്ധമാണോ?'), ('A', 'A', 'അതെ, വീഴ്ച വരുത്തിയാൽ അമ്പതിനായിരം രൂപ വരെ പിഴ വരാം.'), ('V', 'wide', 'സ്ത്രീകളുടെ സുരക്ഷിതത്വത്തിനായി ഇത് ഉടൻ നടപ്പാക്കുക.')],
 'നിയമങ്ങൾ പാലിക്കുക\nവലിയ പിഴ ഒഴിവാക്കുക', topics.CTAS['team'][0], theme='crm',
 cap_ml='പത്ത് ജീവനക്കാർ കൂടിയ സ്ഥാപനങ്ങളിൽ POSH കമ്മിറ്റി നിർബന്ധമാണ്. വീഴ്ച വന്നാൽ വലിയ പിഴ വരാം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് ഉണ്ടോ?',
 cap_en='POSH committee is mandatory for workplaces with 10 or more employees. Do you have one?',
 cap_mg='10 staffil kooduthal ulla stapanathil POSH committee anivaryamanu.ee niyamam palikkunundo?')

duo('wxd055', 'warning_process', 'A', 'rooftop', 'തെറ്റ് ചെയ്ത സ്റ്റാഫിനെ\nഉടൻ പിരിച്ചുവിടാമോ?', [('A', 'wide', 'ശ്യാമേ, പരാതി കിട്ടിയ ഉടൻ സ്റ്റാഫിനെ പിരിച്ചുവിടാൻ പറ്റില്ല.'), ('V', 'V', 'ആര്യേ, പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'കാര്യങ്ങൾ ചോദിച്ചറിഞ്ഞ് കാരണം കാണിച്ച് നോട്ടീസ് നൽകണം.'), ('V', 'wide', 'ന്യായമായ നടപടിക്രമങ്ങൾ പാലിച്ചേ തീരുമാനം എടുക്കാവൂ.')],
 'കൃത്യമായ കാരണം നൽകുക\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['team'][0], theme='faq',
 cap_ml='തൊഴിൽ നിയമപ്രകാരം ജീവനക്കാരെ പിരിച്ചുവിടുമ്പോൾ ന്യായമായ നടപടിക്രമങ്ങൾ പാലിക്കണം. വിശദീകരണം ചോദിച്ച ശേഷം മാത്രം നടപടി എടുക്കുക.',
 cap_en='Fair process is required before terminating an employee. Always document warnings.',
 cap_mg='Thozhil niyamaprakaram jeevankare pirichuvidumbol nnyayamaya nadapadikramangal palikkanam.')

duo('wxd059', 'hr_policy', 'A', 'home', 'സ്റ്റാഫ് പോകുമ്പോൾ ലാപ്ടോപ്പ്\nതിരികെ വാങ്ങിയില്ലേ?', [('A', 'wide', 'അരുണേ, സ്റ്റാഫ് ജോലി വിടുമ്പോൾ സ്ഥാപനത്തിന്റെ വസ്തുക്കൾ തിരികെ നൽകണം.'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെയാണ് തിരികെ വാങ്ങേണ്ടത്?'), ('A', 'A', 'ലാപ്ടോപ്പും ഡാറ്റയും അക്കൗണ്ട് ആക്സസും അവസാന ദിവസം തന്നെ തിരികെ വാങ്ങുക.'), ('V', 'wide', 'സുരക്ഷയ്ക്കായി ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.')],
 'അവസാന ദിവസം തന്നെ\nവിവരങ്ങൾ തിരികെ വാങ്ങുക', topics.CTAS['team'][1], theme='crm',
 cap_ml='ജീവനക്കാർ സ്ഥാപനം വിടുമ്പോൾ ലാപ്ടോപ്പും ഡാറ്റയും ആക്സസും അന്ന് തന്നെ തിരികെ വാങ്ങിയിരിക്കണം.',
 cap_en='Recover laptop, data and account access on the last day of exit.',
 cap_mg='Staff vidumbol laptopum datayum avasana divasam thirike vanguka.')

duo('wxt060', 'hr_policy', 'A', 'office', '3 കാര്യം: പുതിയ സ്റ്റാഫിന്\nനൽകേണ്ട രേഖകൾ എന്തൊക്കെ?', [('A', 'wide', 'രാഹുലേ, ജോലിയിൽ പ്രവേശിക്കുമ്പോൾ തന്നെ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം.'), ('V', 'V', 'നേഹ, മറ്റെന്തൊക്കെ വിവരങ്ങൾ എഴുതി നൽകണം?'), ('A', 'A', 'ജോലി സമയം, അവധി ദിനങ്ങൾ, ശമ്പള വിവരങ്ങൾ എന്നിവ വ്യക്തമാക്കണം.'), ('V', 'wide', 'എല്ലാ നിയമങ്ങളും രേഖാമൂലം സൂക്ഷിക്കുക.')],
 'എച്ച്ആർ പോളിസികൾ\nഎഴുതി സൂക്ഷിക്കുക', topics.CTAS['team'][1], theme='tip',
 cap_ml='തൊഴിൽ നിയമപ്രകാരം പുതിയ സ്റ്റാഫിന് നിയമന ഉത്തരവും കൃത്യമായ പോളിസികളും എഴുതി നൽകണം.',
 cap_en='Key HR policies like hours, leave and appointment letter must be in writing.',
 cap_mg='Puthiya staffinu appointment letterum policyum ezhuthi nalkanam.')


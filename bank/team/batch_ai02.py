# team: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd031', 'final_settlement', 'B', 'rooftop', 'രാജി വെച്ചു കഴിഞ്ഞാൽ\nശമ്പളം എപ്പോൾ കിട്ടും?', [('A', 'wide', 'ശ്യാമേ, കമ്പനി വിട്ടുപോയി രണ്ട് മാസം കഴിഞ്ഞു.'), ('V', 'V', 'ആര്യേ, ഫുൾ ആൻഡ് ഫൈനൽ സെറ്റിൽമെന്റ് കിട്ടിയില്ലേ?'), ('A', 'A', 'രണ്ട് ദിവസത്തിനകം ശമ്പളം നൽകണമെന്നാണ് നിയമം.'), ('V', 'wide', 'പുതിയ നിയമപ്രകാരം രണ്ട് ദിവസമാണ് കാലാവധി.')],
 'രണ്ട് ദിവസത്തിനകം തീർപ്പാക്കണം\nതുടർ നടപടികൾ ശ്രദ്ധിക്കുക', topics.CTAS['team'][1], theme='new',
 cap_ml='രാജി വെക്കുകയോ പിരിച്ചുവിടുകയോ ചെയ്യുമ്പോൾ കുടിശ്ശികയുള്ള ശമ്പളം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം നൽകണമെന്നാണ് നിയമം പറയുന്നത്. ഇതുപോലെ എന്തൊക്കെ കാര്യങ്ങൾ നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ട്?',
 cap_en='Dues on resignation or removal must be paid within two working days as per the rules. What steps do you take during employee exits?',
 cap_mg='രാജി വെക്കുകയോ പിരിച്ചുവിടുകയോ ചെയ്യുമ്പോൾ കുടിശ്ശികയുള്ള ശമ്പളം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം നൽകണമെന്നാണ് നിയമം പറയുന്നത്. ഇതുപോലെ എന്തൊക്കെ കാര്യങ്ങൾ നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ട്?')

duo('wxd033', 'hr_policy', 'B', 'office', 'സ്റ്റാഫ് ലീവ് എടുത്താൽ\nആർക്കും കണക്കില്ലേ?', [('A', 'wide', 'രാഹുലേ, ആവശ്യമുള്ളപ്പോൾ സ്റ്റാഫ് അവധി എടുക്കുന്നു.'), ('V', 'V', 'നേഹ, കൃത്യമായ എഴുതിയ പോളിസി ഇല്ലാത്ത പ്രശ്നമാണിത്.'), ('A', 'A', 'ഹാജറും അവധിയും പെരുമാറ്റവും എഴുതി വെക്കണം.'), ('V', 'wide', 'എല്ലാവർക്കും നിയമങ്ങൾ ബാധകമായിരിക്കണം.')],
 'എഴുതിയ പോളിസി ഉണ്ടാക്കുക\nകാര്യങ്ങൾ വ്യക്തമായി പറയുക', topics.CTAS['team'][0], theme='crm',
 cap_ml='ജോലി സമയം, അവധി, ഹാജർ എന്നിവയെല്ലാം വ്യക്തമാക്കുന്ന റിട്ടൺ പോളിസി സ്ഥാപനത്തിൽ ഉണ്ടോ? ഇത് ഇല്ലാത്തത് പലപ്പോഴും പ്രശ്നങ്ങൾക്ക് കാരണമാകാറുണ്ട്.',
 cap_en='Do you have a written policy covering work hours, leave, and attendance? Not having one often leads to confusion in a growing team.',
 cap_mg='ജോലി സമയം, അവധി, ഹാജർ എന്നിവയെല്ലാം വ്യക്തമാക്കുന്ന റിട്ടൺ പോളിസി സ്ഥാപനത്തിൽ ഉണ്ടോ? ഇത് ഇല്ലാത്തത് പലപ്പോഴും പ്രശ്നങ്ങൾക്ക് കാരണമാകാറുണ്ട്.')

duo('wxd034', 'resignation', 'A', 'metro', 'ലാപ്ടോപ്പും കൊണ്ടുപോയി\nസ്റ്റാഫ് മുങ്ങിയോ?', [('A', 'wide', 'കിരണേ, രാജി വെച്ച ദിവസം തന്നെ സ്റ്റാഫ് സ്ഥലം വിട്ടു.'), ('V', 'V', 'അഞ്ജലീ, കമ്പനിയുടെ ലാപ്ടോപ്പും ഡാറ്റയും ഒപ്പം പോയി.'), ('A', 'A', 'അവസാന ദിവസം തന്നെ എല്ലാം തിരികെ വാങ്ങണം.'), ('V', 'wide', 'അക്കൗണ്ട് ആക്സസും ഡാറ്റയും ബ്ലോക്ക് ചെയ്യണം.')],
 'അവസാന ദിവസം തന്നെ തിരികെ വാങ്ങുക\nസുരക്ഷ ഉറപ്പാക്കുക', topics.CTAS['team'][1], theme='faq',
 cap_ml='ജീവനക്കാർ ജോലി അവസാനിപ്പിച്ചു പോകുമ്പോൾ കമ്പനിയുടെ ലാപ്ടോപ്പും ഡാറ്റയും അക്കൗണ്ട് ആക്സസും അന്നേ ദിവസം തന്നെ തിരികെ വാങ്ങിയിരിക്കണം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഈ പരിശോധനകൾ നടക്കാറുണ്ടോ?',
 cap_en="Always recover company laptops, data, and account access on the very last day of an employee's service. Do you follow this checklist?",
 cap_mg='ജീവനക്കാർ ജോലി അവസാനിപ്പിച്ചു പോകുമ്പോൾ കമ്പനിയുടെ ലാപ്ടോപ്പും ഡാറ്റയും അക്കൗണ്ട് ആക്സസും അന്നേ ദിവസം തന്നെ തിരികെ വാങ്ങിയിരിക്കണം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഈ പരിശോധനകൾ നടക്കാറുണ്ടോ?')

duo('wxd035', 'resignation', 'B', 'home', 'അഞ്ച് വർഷം തി തി തി തി\nഗ്രാറ്റുവിറ്റി കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, സ്ഥാപനത്തിൽ അഞ്ച് വർഷം പൂർത്തിയായി.'), ('V', 'V', 'സ്നേഹേ, സ്ഥിര ജോലിക്കാർക്ക് ഇത് ബാധകമാണ്.'), ('A', 'A', 'കരാർ ജീവനക്കാർക്ക് ഒരു വർഷം മതിയാകും.'), ('V', 'wide', 'ഗ്രാറ്റുവിറ്റി കണക്കാക്കുന്നത് ഇങ്ങനെയാണ്.')],
 'സേവനകാലം നോക്കി കണക്കാക്കുക\nനിയമങ്ങൾ മനസ്സിലാക്കുക', topics.CTAS['team'][1], theme='new',
 cap_ml='സ്ഥിര ജീവനക്കാർക്ക് അഞ്ച് വർഷവും ഫിക്സഡ് ടേം ജീവനക്കാർക്ക് ഒരു വർഷവും തുടർച്ചയായ സേവനം ഉണ്ടെങ്കിൽ ഗ്രാറ്റുവിറ്റിക്ക് അർഹതയുണ്ട്. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Gratuity requires five years of continuous service for permanent staff, or one year for fixed-term contracts. Send this reel to a friend who needs to know this.',
 cap_mg='സ്ഥിര ജീവനക്കാർക്ക് അഞ്ച് വർഷവും ഫിക്സഡ് ടേം ജീവനക്കാർക്ക് ഒരു വർഷവും തുടർച്ചയായ സേവനം ഉണ്ടെങ്കിൽ ഗ്രാറ്റുവിറ്റിക്ക് അർഹതയുണ്ട്. ഈ വിവരം അറിയേണ്ട സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.')

toon('wxx09', 'posh_ten', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'പത്ത് പേരായി.\nപക്ഷെ കമ്മിറ്റി ആർക്കുമറിയാം?', [('A', 'ഉമ്മൂമ്മേ, പത്ത് സ്റ്റാഫായി. ഐസി കമ്മിറ്റി വെക്കണോ?'), ('B', 'തീർച്ചയായും മുനീറെ, പത്ത് പേരായൽ ഇൻ്റേണൽ കമ്മിറ്റി വേണം.'), ('A', 'അത് ആരെ വെക്കണമെന്നാണ് നിയമം പറയുന്നത്?'), ('B', 'സീനിയർ വനിത നേതൃത്വം നൽകണം, ഒപ്പം ഒരു പുറത്തുനിന്നുള്ള അംഗവും വേണം.')],
 {'title': 'ഐസി കമ്മിറ്റി നിയമങ്ങൾ', 'rows': [('ജീവനക്കാർ', 'പത്ത് പേരിൽ കൂടുതൽ'), ('നേതൃത്വം', 'സീനിയർ വനിത'), ('അംഗം', 'പുറത്തുനിന്നൊരാൾ')], 'total': ('ലക്ഷ്യം', 'സുരക്ഷിത ജോലിസ്ഥലം')},
 ['പത്ത് പേരിൽ കൂടുതലായാൽ ഇൻ്റേണൽ കമ്മിറ്റി നിർബന്ധമാണ്.', 'കമ്മിറ്റിയിൽ ഒരു ബാഹ്യ അംഗവും സീനിയർ വനിതയും വേണം.'],
 'കമ്മിറ്റി വെച്ചാൽ മാത്രം പോരാ,\nഎല്ലാവർക്കും അറിയുകയും വേണം.', topics.CTAS['team'][0], mentor='B', series='മുനീറിന്റെ ടീം', ep=9, next='ലാപ്ടോപ്പുമായി പോയ സ്റ്റാഫ്', scene='office', theme='faq',
 cap_ml='മുനീറിന്റെ ടീം, എപ്പിസോഡ് 9: പത്ത് പേരായ തൊഴിലിടങ്ങളിൽ POSH നിയമപ്രകാരം ഇൻ്റേണൽ കമ്മിറ്റി നിർബന്ധമാണ്. സീനിയർ വനിതയും പുറത്തുനിന്നുള്ള അംഗവും അതിൽ ഉൾപ്പെടണം.\n\nനിങ്ങളുടെ സ്ഥാപനത്തിൽ കമ്മിറ്റി ഉണ്ടോ?\n\nതുടർന്നും ഇത്തരം കാര്യങ്ങൾ അറിയാൻ POSH എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Munir's Team, episode 9: Internal Committee is mandatory for workplaces with 10 or more employees under the POSH Act.\n\nDoes your workplace have an IC?\n\nComment POSH to follow along.",
 cap_mg='Munirante Team, episode 9: Pathu per ulla sthapanathil POSH niyama prakaram IC anivaryamanu. Senior vanithayum purathu ninnulla angavum venam.\n\nNingalude sthapanathil committee undo?\n\nThudarum ithupole ariyandirikkan POSH ennu comment cheyyoo.')

toon('wxx10', 'resignation', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'ലാപ്ടോപ്പുമായി പോയ സ്റ്റാഫ്;\nശമ്പളം കിട്ടുമോ?', [('A', 'ഉമ്മൂമ്മേ, ആ സ്റ്റാഫ് ലാപ്ടോപ്പും തരാതെയാണ് പോയത്.'), ('B', 'മുനീറെ, അക്കൗണ്ട് ആക്സസും ലാപ്ടോപ്പും അന്ന് തന്നെ തിരികെ വാങ്ങണം.'), ('A', 'ശമ്പളം തടഞ്ഞുവെച്ചാൽ മതിയോ?'), ('B', 'അതല്ല, രാജി വെച്ചാൽ രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം സെറ്റിൽ ചെയ്യണം.')],
 {'title': 'എക്സിറ്റ് നടപടികൾ', 'rows': [('ആക്സസ്', 'അവസാന ദിവസം തിരികെ വാങ്ങുക'), ('ഡാറ്റ', 'സുരക്ഷിതമായി വീണ്ടെടുക്കുക'), ('ശമ്പളം', 'രണ്ട് ദിവസത്തിനകം നൽകുക')], 'total': ('നിയമം', 'കൃത്യമായ സെറ്റിൽമെന്റ്')},
 ['അവസാന ദിവസം തന്നെ ഡാറ്റയും ലാപ്ടോപ്പും തിരികെ വാങ്ങണം.', 'രാജി വെച്ചാൽ രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം കുടിശ്ശിക നൽകണം.'],
 'കണക്കുകൾ കൃത്യമായി തീർത്താൽ,\nപിന്നീട് പ്രശ്നങ്ങളില്ല.', topics.CTAS['team'][1], mentor='B', series='മുനീറിന്റെ ടീം', ep=10, next='ഗ്രാറ്റുവിറ്റി കണക്കുകൾ', scene='office', theme='faq',
 cap_ml='മുനീറിന്റെ ടീം, എപ്പിസോഡ് 10: രാജി വെക്കുമ്പോൾ ലാപ്ടോപ്പും ഡാറ്റയും അന്ന് തന്നെ തിരികെ വാങ്ങണം. നിയമപ്രകാരം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം ശമ്പളം നൽകേണ്ടതാണ്.\n\nനിങ്ങൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?\n\nകൂടുതൽ അറിയാൻ EXIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Munir's Team, episode 10: Recover assets and data on the last day. Wages due on resignation must be paid within two working days.\n\nDo you follow this process?\n\nComment EXIT to know more.",
 cap_mg='Munirante Team, episode 10: Raji vekkumbol laptopum datayum annu thanne thirike vanganam. Niyama prakaram randu pravruthi divasathinakam sambalam nalkanam.\n\nNingal ithu shradhikarundoo?\n\nKooduthal ariyandirikkan EXIT ennu comment cheyyoo.')


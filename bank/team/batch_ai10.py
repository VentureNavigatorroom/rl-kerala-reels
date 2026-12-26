# team: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd066', 'hr_policy', 'A', 'office', 'എച്ച്ആർ പോളിസി എഴുതിയില്ലെങ്കിൽ\nപിന്നെ പണികിട്ടും', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫിന്റെ ജോലിയും ലീവും എവിടെയും എഴുതിവെച്ചിട്ടില്ല.'), ('V', 'V', 'നേഹ, എല്ലാത്തിനും ഓരോ വായ്\u200cമൊഴി നിയമമാണോ?'), ('A', 'A', 'ജോലി സമയം, അവധി, പെരുമാറ്റം എന്നിവ രേഖാമൂലം വേണം.'), ('V', 'wide', 'കൃത്യമായ എച്ച്ആർ പോളിസി ബിസിനസ് സുരക്ഷിതമാക്കും.')],
 'എഴുതിവെച്ച നിയമങ്ങൾ\nബിസിനസ് കാക്കും', topics.CTAS['team'][0], theme='crm',
 cap_ml='എച്ച്ആർ പോളിസി ഇല്ലാത്ത സ്ഥാപനങ്ങളിൽ പലപ്പോഴും വലിയ തർക്കങ്ങൾ ഉണ്ടാകാറുണ്ട്. ജോലി സമയവും ലീവ് വിവരങ്ങളും കൃത്യമായി എഴുതിവെക്കുക.',
 cap_en='Written HR policies on hours, leave, and conduct prevent daily disputes in a growing business team.',
 cap_mg='HR policy illatha sthapanathil tharkangal koodum. Rules written aayi vekkuka.')

duo('wxd070', 'resignation', 'A', 'metro', 'അഞ്ച് വർഷം തികഞ്ഞാൽ\nഗ്രാറ്റുവിറ്റി കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, സ്ഥാപനത്തിൽ അഞ്ച് വർഷം ജോലി ചെയ്തു.'), ('V', 'V', 'അഞ്ജലീ, എല്ലാവർക്കും ഗ്രാറ്റുവിറ്റി ലഭിക്കുമോ?'), ('A', 'A', 'തുടർച്ചയായ അഞ്ച് വർഷം സ്ഥിര സേവനം വേണം.'), ('V', 'wide', 'ഫിക്സഡ് ടേം ആണെങ്കിൽ ഒരു വർഷം മതി.')],
 'അഞ്ച് വർഷം സേവനം\nഗ്രാറ്റുവിറ്റിക്ക് വേണം', topics.CTAS['team'][1], theme='faq',
 cap_ml='ഗ്രാറ്റുവിറ്റി ലഭിക്കാൻ സ്ഥിര ജീവനക്കാർക്ക് അഞ്ച് വർഷത്തെ തുടർച്ചയായ സേവനം ആവശ്യമാണ്.',
 cap_en='Gratuity requires five years of continuous service for permanent staff.',
 cap_mg='Gratuity kittan 5 years continuous service venam.')

duo('wxd072', 'resignation', 'A', 'office', 'സ്റ്റാഫ് ജോലി വിട്ടു;\nലാപ്ടോപ്പ് തിരികെ കിട്ടിയോ?', [('A', 'wide', 'രാഹുലേ, അവസാന ദിവസം ഓഫീസ് അക്കൗണ്ടുകൾ ബ്ലോക്ക് ചെയ്യണം.'), ('V', 'V', 'നേഹ, ലാപ്ടോപ്പും ഡാറ്റയും തിരികെ വാങ്ങിയില്ലേ?'), ('A', 'A', 'കമ്പനി ഡാറ്റയും ലാപ്ടോപ്പും സുരക്ഷിതമായി തിരികെ വാങ്ങണം.'), ('V', 'wide', 'റിലീവിംഗ് ലെറ്ററും ഒപ്പം നൽകി യാത്രയയക്കാം.')],
 'അവസാന ദിവസം തന്നെ\nലാപ്ടോപ്പ് തിരികെ വാങ്ങുക', topics.CTAS['team'][1], theme='crm',
 cap_ml='കൂട്ടുകാരുമായി ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is managing a growing business team.',
 cap_mg='Team nadathunna ungalude friend-kku ee reel anuppu.')

toon('wxx18', 'posh_ten', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'പത്ത് ജീവനക്കാർ ആയാൽ\nപോഷ് നിയമം ബാധകമാണോ?', [('A', 'ഉമ്മൂമ്മേ, പത്ത് ജീവനക്കാർ ആയാൽ പോഷ് നിയമം ബാധകമാണോ?'), ('B', 'പത്ത് പേരിൽ കൂടുതൽ ആയാൽ സ്ഥാപനത്തിൽ ആന്തരിക സമിതി നിർബന്ധമാണ്.'), ('A', 'സമിതിയിൽ ആരൊക്കെയാണ് ഉണ്ടായിരിക്കേണ്ടത്?'), ('B', 'ഒരു മുതിർന്ന സ്ത്രീയും ഒപ്പം ഒരു പുറത്തുനിന്നുള്ള അംഗവും വേണം.')],
 {'title': 'പോഷ് നിയമം', 'rows': [('ജീവനക്കാർ', 'പത്ത് പേരിൽ കൂടുതൽ'), ('സമിതി', 'ആന്തരിക സമിതി നിർബന്ധം'), ('അംഗങ്ങൾ', 'മുതിർന്ന സ്ത്രീയും പുറത്തുനിന്നുള്ള ആളും')], 'total': ('ശ്രദ്ധിക്കുക', 'നിയമം പാലിക്കുക')},
 ['പത്ത് ജീവനക്കാർ ആയാൽ സമിതി വേണം.', 'മുതിർന്ന സ്ത്രീയും പുറത്തുനിന്നുള്ള അംഗവും വേണം.'],
 'പോഷ് നിയമം കൃത്യമായി\nപാലിക്കുക. സ്ഥാപനത്തിൽ\nസുരക്ഷിതത്വം ഉറപ്പാക്കുക.', topics.CTAS['team'][0], mentor='B', series='മുനീറിന്റെ ടീം', ep=18, next='തെറ്റുകൾ തിരുത്താൻ മുന്നറിയിപ്പ് നൽകാം', scene='office', theme='faq',
 cap_ml='മുനീറിന്റെ ടീം, എപ്പിസോഡ് 18: പത്ത് ജീവനക്കാർ ആയാൽ പോഷ് നിയമം എങ്ങനെ പാലിക്കണം എന്ന് ഉമ്മൂമ്മ പറഞ്ഞുതരുന്നു. സ്ഥാപനത്തിൽ ആന്തരിക സമിതി വേണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Muneer's Team, episode 18: Ummuma explains POSH compliance for businesses with ten or more employees. Comment your questions and follow for more.",
 cap_mg="Muneer'nte team, episode 18: Posh niyamam eppozhanu badhakam ennu ummuma parayunnu. Sangamangalude karyam sradhikkuka. Comment your questions and follow.")

toon('wxx19', 'warning_process', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'സ്റ്റാഫിന്റെ വീഴ്ചകൾക്ക്\nഎങ്ങനെ മുന്നറിയിപ്പ് നൽകാം?', [('A', 'ഉമ്മൂമ്മേ, സ്റ്റാഫിന് വീഴ്ചകൾ ഉണ്ടായാൽ എങ്ങനെ മുന്നറിയിപ്പ് നൽകാം?'), ('B', 'പ്രശ്നം എന്താണെന്ന് വ്യക്തമായി പറഞ്ഞു കൊടുക്കുക.'), ('A', 'പിരിച്ചുവിടുന്നതിന് മുൻപ് എന്താണ് ചെയ്യേണ്ടത്?'), ('B', 'കാര്യങ്ങൾ വിശദീകരിക്കാൻ അവസരം നൽകി രേഖകളായി സൂക്ഷിക്കുക.')],
 {'title': 'മുന്നറിയിപ്പ് നൽകാൻ', 'rows': [('പ്രശ്നം', 'വ്യക്തമായി പറയുക'), ('അവസരം', 'വിശദീകരിക്കാൻ സമയം നൽകുക'), ('രേഖകൾ', 'കൃത്യമായി സൂക്ഷിക്കുക')], 'total': ('നടപടി', 'ന്യായമായ രീതി')},
 ['പ്രശ്നം എന്താണെന്ന് നേരിട്ട് വ്യക്തമാക്കുക.', 'വിശദീകരണം നൽകാൻ അവസരം നൽകുക.'],
 'കൃത്യമായ നടപടിക്രമങ്ങൾ\nപാലിക്കുക. രേഖകൾ എപ്പോഴും\nസൂക്ഷിക്കുക.', topics.CTAS['team'][1], mentor='B', series='മുനീറിന്റെ ടീം', ep=19, next='രാജി വെച്ചു കഴിഞ്ഞാൽ ശമ്പളം', scene='office', theme='faq',
 cap_ml='മുനീറിന്റെ ടീം, എപ്പിസോഡ് 19: സ്റ്റാഫിന്റെ വീഴ്ചകളിൽ എങ്ങനെ മുന്നറിയിപ്പ് നൽകണമെന്ന് ഉമ്മൂമ്മ പറയുന്നു. ന്യായമായ നടപടിക്രമങ്ങൾ പാലിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Muneer's Team, episode 19: Ummuma explains how to handle staff warnings and fair processes. Comment your questions and follow for more.",
 cap_mg="Muneer'nte team, episode 19: Staff-nte veechakalil munariyppu nalkendathu engane ennu ummuma parayunnu. Comment your questions and follow.")


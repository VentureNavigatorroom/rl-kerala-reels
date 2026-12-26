# staff: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad073', 'staff_left', 'A', 'metro', 'ജീവനക്കാരൻ രാജിവെച്ചു; അടുത്തത്\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'കിരണേ, ജീവനക്കാരൻ ജോലി വിട്ടുപോകുമ്പോൾ കമ്പനി അക്കൗണ്ടുകൾ മാറ്റിയില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഇത് ലാപ്ടോപ്പും കമ്പനി ഡാറ്റയും നഷ്ടപ്പെടാൻ കാരണമാകില്ലേ?'), ('A', 'A', 'നോട്ടീസ് കാലയളവിൽ അക്കൗണ്ടുകളും ഉപകരണങ്ങളും തിരികെ വാങ്ങണം.'), ('V', 'wide', 'വ്യക്തമായ എക്സിറ്റ് നയം കമ്പനിയുടെ ഡാറ്റ സുരക്ഷിതമാക്കും.')],
 'എക്സിറ്റ് സമയത്തെ പരിശോധന\nകമ്പനി ഡാറ്റക്ക് സംരക്ഷണം', topics.CTAS['staff'][0], theme='crm',
 cap_ml='ജീവനക്കാർ സ്ഥാപനം വിടുമ്പോൾ ലാപ്ടോപ്പ്, ഔദ്യോഗിക ഇമെയിൽ, മറ്റ് അക്കൗണ്ടുകൾ എന്നിവ തിരികെ ലഭിച്ചു എന്ന് ഉറപ്പാക്കണം. കരാറിൽ ഇത് മുൻകൂട്ടി ചേർക്കുന്നത് പ്രശ്നങ്ങൾ ഒഴിവാക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിൽ കൃത്യമായ എക്സിറ്റ് ചെക്ക്ലിസ്റ്റ് ഉണ്ടോ?',
 cap_en='Ensure all company laptops, data, and access accounts are returned when an employee leaves. Having clear exit terms in the agreement protects your business. Do you follow an exit checklist in your company?',
 cap_mg='Jeevanakkar sthapanam vidumbol laptop, official email, mattu accounts enniva thirike labhichu enn urappakkanam. Kararil ith munkootti cherkkunnath prashangal ozhivakkum. Ningalude sthapanathil krithyamaya exit checklist undo?')

duo('sad074', 'tech_team', 'A', 'office', 'ഡെവലപ്പർ ഉണ്ടാക്കിയ സോഫ്റ്റ്\u200cവെയർ\nആരുടെ സ്വന്തം?', [('A', 'wide', 'രാഹുലേ, ഡെവലപ്പർ ഉണ്ടാക്കിയ സോഫ്റ്റ്\u200cവെയർ കോഡ് അവരുടെ സ്വന്തമാണോ?'), ('V', 'V', 'നേഹ, കമ്പനി ശമ്പളം കൊടുത്ത് ചെയ്യിച്ചതാണെങ്കിൽ അത് നടക്കുമോ?'), ('A', 'A', 'ജോലിയുടെ ഭാഗമായി ഉണ്ടാക്കുന്ന സകല IP-യും കമ്പനിയുടേതാണ്.'), ('V', 'wide', 'ഈ കാര്യം സ്റ്റാഫ് അഗ്രിമെന്റിൽ വ്യക്തമായി എഴുതിയിരിക്കണം.')],
 'കോഡും IP-യും വ്യക്തമാക്കൂ\nബിസിനസ് സുരക്ഷിതമാക്കൂ', topics.CTAS['staff'][1], theme='faq',
 cap_ml='കമ്പനിയിൽ ജോലി ചെയ്യുന്ന സമയത്ത് ജീവനക്കാർ നിർമ്മിക്കുന്ന കോഡും മറ്റ് IP-കളും കമ്പനിക്ക് സ്വന്തമാണെന്ന് കരാറിൽ വ്യക്തമാക്കണം. ഇത് പകർപ്പവകാശ തർക്കങ്ങൾ ഒഴിവാക്കും. ഈ പോസ്റ്റ് ഐടി സ്ഥാപനം നടത്തുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure staff agreements state that all work and IP created on the job belong to the company. This prevents intellectual property disputes. Send this post to a friend running a tech business.',
 cap_mg='Companyyil joli cheyyunna samayath jeevanakkar nirmikkunna code-um mattu IP-kalum companykk swanthamanenn kararil vyakthamakkanam. Ith pakarppavakasa tharkangal ozhivakkum. Ee post IT sthapanam nadathunna koottukaran ayachu kodukkoo.')

duo('sad076', 'training_bond', 'A', 'classroom', 'ട്രെയിനിങ് ബോണ്ട് തുക മുഴുവൻ\nഈടാക്കാമോ?', [('A', 'wide', 'ആദർശേ, ട്രെയിനിങ് ബോണ്ട് തുക ജീവനക്കാരൻ പോകുമ്പോൾ വാങ്ങാമോ?'), ('V', 'V', 'നിമ്മീ, കരാറിൽ എത്ര തുക എഴുതിയാലും അത് മുഴുവൻ കിട്ടുമോ?'), ('A', 'A', 'സെക്ഷൻ 74 പ്രകാരം ന്യായമായ പരിശീലന ചിലവേ കിട്ടൂ.'), ('V', 'wide', 'കോടതികൾ റീസണബിൾ തുക മാത്രമേ അനുവദിക്കുകയുള്ളൂ.')],
 'ട്രെയിനിങ് ചിലവ് കണക്കാക്കൂ\nകരാർ കൃത്യമാക്കൂ', topics.CTAS['staff'][1], theme='new',
 cap_ml='ട്രെയിനിങ് ബോണ്ടുകളിൽ വലിയ തുക എഴുതി വെച്ചാൽ അത് മുഴുവനായി വാങ്ങാൻ കഴിയില്ല. കമ്പനിക്ക് ഉണ്ടായ യഥാർത്ഥ പരിശീലന ചിലവ് മാത്രമേ ഈടാക്കാൻ സാധിക്കൂ. നിങ്ങളുടെ ബോണ്ട് കരാറുകൾ നിയമപരമാണോ?',
 cap_en='Training bonds cannot automatically enforce the full penalty amount. Under Section 74, only reasonable compensation for actual training costs can be claimed. Are your training bonds legally valid?',
 cap_mg='Training bond-ukalil valiya thuka ezhuthi vechal ath muzhuvanayi vanghan kazhiyilla. Companykk undaya yathartha pareesheelana chilavu mathramae eadakkan sadhikkoo. Ningalude bond kararukal niyamaparamano?')

duo('sad077', 'first_hire', 'A', 'home', 'ശമ്പളത്തിലെ അലവൻസ് 50% കൂടിയാൽ?', [('A', 'wide', 'അരുണേ, ശമ്പളത്തിൽ അലവൻസുകൾ കൂട്ടുന്നത് പ്രൊഫഷണലാണോ?'), ('V', 'V', 'സ്നേഹേ, ഇങ്ങനെ ചെയ്താൽ വേജ് കണക്കുകൂട്ടലിൽ പ്രശ്നമാകുമോ?'), ('A', 'A', 'അലവൻസ് 50 ശതമാനത്തിൽ കൂടിയാൽ വേജിലേക്ക് കൂട്ടും.'), ('V', 'wide', 'അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ശമ്പളം കൃത്യമായി വിഭജിക്കണം.')],
 'ശമ്പള ഘടന വ്യക്തമാക്കൂ\nനിയമക്കുരുക്കുകൾ തടയൂ', topics.CTAS['staff'][0], theme='crm',
 cap_ml='പുതിയ ലേബർ നിയമപ്രകാരം അടിസ്ഥാന ശമ്പളത്തിന് മുകളിലുള്ള അലവൻസുകൾ 50 ശതമാനത്തിൽ കൂടിയാൽ അത് വേജ് ആയി കണക്കാക്കും. ശമ്പള ഘടന അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ കൃത്യമായി കാണിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Under the Labour Codes, allowances exceeding 50% of total pay are added back for wage calculations. Structuring pay correctly in appointment letters is crucial. What questions do you have on this? Comment below!',
 cap_mg='Puthiya labour niyamaprakaram basic pay-kku mukalilulla allowances 50 shathamaanathil koodiyal ath wage ayi kanakakkum. Salary structure appointment letter-il krithyamayi kanikkanam. Ningalkk ithil enthu samsayamaanu? Comment cheyyoo!')

toon('sax09', 'staff_left', 'B', {'A': 'സുമയ്യ', 'B': 'ഉമ്മൂമ്മ', 'C': 'ഷഹാന'}, 'പോയ സ്റ്റാഫിന്റെ\nവക്കീൽ നോട്ടീസ്!\nഎന്ത് ചെയ്യണം?', [('A', 'ഉമ്മൂമ്മേ, കമ്പനി വിട്ട സ്റ്റാഫിന്റെ വക്കീൽ നോട്ടീസ് വന്നു! ജോലി സ്ഥലത്തെ തർക്കമാണ് വിഷയം!'), ('B', 'സുമയ്യേ, പേടിക്കരുത്. പേപ്പറിൽ ഒപ്പുവെക്കാത്ത കരാറോ അൺസ്റ്റാമ്പ് ചെയ്ത രേഖയോ ഉണ്ടെങ്കിൽ പ്രശ്നമാണ്.'), ('A', 'ഇനി എന്താണ് വഴി? ഞാൻ കേസിന് പോകണോ?'), ('B', 'തൊഴിൽ നിയമ വിദഗ്ദ്ധനെ കാണുക. സ്വയം മറുപടി അയക്കാതെ തൊഴിൽ നിയമം അറിയുന്ന വക്കീലിന്റെ ഉപദേശം തേടണം.')],
 {'title': 'നോട്ടീസ് കിട്ടിയാൽ', 'rows': [('ആദ്യം ചെയ്യേണ്ടത്', 'വിദഗ്ദ്ധ ഉപദേശം'), ('രേഖകൾ', 'സ്റ്റാമ്പ് ചെയ്ത കരാർ'), ('നിയമ വശം', 'തൊഴിൽ നിയമം')], 'total': ('ശരിയായ വഴി', 'നിയമ ഉപദേശം തേടുക')},
 ['സ്റ്റാഫ് അയക്കുന്ന വക്കീൽ നോട്ടീസിന് തൊഴിൽ നിയമ വിദഗ്ദ്ധന്റെ ഉപദേശത്തോടെ മറുപടി നൽകുക.', 'കരാറുകൾ കൃത്യമായി സ്റ്റാമ്പ് ചെയ്ത് സൂക്ഷിക്കുന്നത് നിയമപരമായ തർക്കങ്ങളിൽ സഹായകരമാണ്.'],
 'വക്കീൽ നോട്ടീസ് കിട്ടിയാൽ\nപേടിക്കരുത്. തൊഴിൽ നിയമ\nവിദഗ്ദ്ധനെ കണ്ട് ഉപദേശം തേടുക!', topics.CTAS['staff'][0], mentor='B', series='സുമയ്യയുടെ ആദ്യ ടീം', ep=9, next='എതിരാളിയുടെ കൂടെ പോയ സ്റ്റാഫിനെതിരെ കേസ് കൊടുക്കാമോ?', scene='shop', theme='crm',
 cap_ml='സുമയ്യയുടെ ആദ്യ ടീം, എപ്പിസോഡ് 9: പോയ സ്റ്റാഫിന്റെ വക്കീൽ നോട്ടീസ് കിട്ടിയാൽ എന്താണ് ചെയ്യേണ്ടത്? തൊഴിൽ നിയമ തർക്കങ്ങളിൽ സ്വയം തീരുമാനം എടുക്കാതെ തൊഴിൽ നിയമ വിദഗ്ദ്ധന്റെ ഉപദേശം തേടുന്നതാണ് സുരക്ഷിതം. കരാറുകൾ കൃത്യമായി സ്റ്റാമ്പ് ചെയ്ത് സൂക്ഷിക്കാനും മറക്കരുത്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത്തരം സംശയങ്ങൾ ഉണ്ടോ? കൂടുതൽ അറിയാൻ ഓഫർ ലെറ്റർ അയക്കാൻ STAFF എന്ന് കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡ് കാണാൻ ഫോളോ ചെയ്യൂ!',
 cap_en="Sumayya's First Team, Episode 9: What should you do when you receive a lawyer's notice from an ex-employee? Always consult a labour-law professional instead of replying on your own. Properly stamped agreements are crucial during disputes. Do you have questions about staff agreements? Comment STAFF for details. Follow for the next episode!",
 cap_mg='Sumayyayude Aadhya Team, Episode 9: Poya staffinte lawyer notice kittiyaal enthu cheyyanam? Thozhil niyama vidagdhanu maathramaya upadesham theduka. Kararukal nannayi stamp cheythirikkanam. Njangale follow cheyyaan marakkalle!')

# staff: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad063', 'staff_left', 'A', 'office', 'സ്റ്റാഫ് എതിരാളിയുടെ\nകൂടെ പോയാൽ\nകേസ് കൊടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരുടെ നോൺ കോംപീറ്റ് കരാർ വെച്ച് കേസ് കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹ, സ്ഥാപനം വിട്ട ഉടൻ എതിരാളിയുടെ കൂടെ ചേരാൻ പാടില്ലെന്ന് എഴുതിയിട്ടുണ്ടോ?'), ('A', 'A', 'ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ട് സെക്ഷൻ 27 പ്രകാരം ഇത്തരം വിലക്കുകൾ നിലനിൽക്കില്ല.'), ('V', 'wide', 'ജോലിയിലുള്ള സമയത്തെ നിയന്ത്രണവും കോൺഫിഡൻഷ്യാലിറ്റിയുമാണ് സ്ഥാപനത്തെ സംരക്ഷിക്കുക.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['staff'][0], theme='crm',
 cap_ml='സ്ഥാപനം വിട്ട ജീവനക്കാരൻ എതിരാളിയുടെ കൂടെ ജോലിയിൽ പ്രവേശിക്കുന്നത് തടയാൻ നോൺ കോംപീറ്റ് വ്യവസ്ഥകൾക്ക് പൂർണ്ണമായി കഴിയില്ല. സെക്ഷൻ 27 പ്രകാരം ജോലിക്ക് ശേഷമുള്ള ഇത്തരം വിലക്കുകൾ നിയമപരമായി നിലനിൽക്കാൻ പ്രയാസമാണ്. ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Post-employment non-compete clauses are generally void under Section 27 of the Indian Contract Act. Business owners should rely on confidentiality and IP protection during employment instead. Send this to a friend running a business.',
 cap_mg='Sthaapanam vitta jeevanakkaaran ethiraaliyude koode joliyil pravesikkunnath thadayaan non compete vyavasthakalkk kazhiyilla. Section 27 prakaaram ithu niyamaparamaayi nilanilkkaan prayaasamaan. Business cheyyunna ningalude suhruthinn ithu ayachu kodukkoo.')

duo('sad064', 'first_hire', 'A', 'home', 'പുതിയ ലേബർ\nകോഡ് പ്രകാരം\nഇത് നിർബന്ധമാണോ?', [('A', 'wide', 'അരുണേ, ജീവനക്കാരുടെ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ എല്ലാ ജീവനക്കാർക്കും കൊടുക്കണമെന്നുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, പുതിയ ലേബർ കോഡുകൾ പ്രകാരം ഇത് നിർബന്ധമാണോ?'), ('A', 'A', 'അതെ, ജോലിയിൽ പ്രവേശിക്കുന്ന എല്ലാവർക്കും കൃത്യമായ നിയമന ഉത്തരവ് നൽകണം.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെയും ജീവനക്കാരുടെയും അവകാശങ്ങൾ വ്യക്തമായി എഴുതി നൽകുകയാണ് സുരക്ഷിതം.')],
 'നിങ്ങൾക്ക് ഇതിൽ എന്ത്\nസംശയമാണ്? കമന്റ് ചെയ്യൂ', topics.CTAS['staff'][1], theme='faq',
 cap_ml='പുതിയ ലേബർ കോഡുകൾ പ്രകാരം ജീവനക്കാർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുന്നത് നിർബന്ധമാണ്. ഇതിൽ ജോലി, പ്രൊബേഷൻ, നോട്ടീസ് പീരിയഡ് എന്നിവ വ്യക്തമായി നൽകണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ് ഉള്ളത്? കമന്റ് ചെയ്യൂ.',
 cap_en='Under the Labour Codes, issuing a written appointment letter to employees is mandatory. It should clearly outline roles, probation, and notice periods. What questions do you have on this? Comment below.',
 cap_mg='Puthiya Labour Codes prakaaram jeevanakkaarkk appointment letter nalkunnath nirbandhamaan. Ithil joli, probation, notice period enniva vyakthamaayi nalkanam. Ningalkk ithil enth samshayamaan ullath? Comment cheyyoo.')

duo('sat065', 'tech_team', 'A', 'rooftop', '3 കാര്യം:\nകമ്പനിയിലെ\nസോഫ്റ്റ്\u200cവെയർ കോഡ്', [('A', 'wide', 'ശ്യാമേ, സോഫ്റ്റ്\u200cവെയർ ഡെവലപ്പറുടെ IP അവകാശം കമ്പനിക്ക് കിട്ടാൻ കരാറിൽ എന്ത് വേണം?'), ('V', 'V', 'ആര്യേ, സ്ഥാപനത്തിന് വേണ്ടി ഉണ്ടാക്കുന്ന കോഡ് ഡെവലപ്പർക്ക് സ്വന്തമാക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ജോലിയുടെ ഭാഗമായി ഉണ്ടാക്കുന്ന എല്ലാ സൃഷ്ടികളുടെയും IP കമ്പനിക്കാണെന്ന് കരാറിൽ എഴുതണം.'), ('V', 'wide', 'വ്യക്തമായ IP അസൈൻമെന്റ് വ്യവസ്ഥ സ്ഥാപനത്തിന്റെ ആസ്തി സംരക്ഷിക്കും.')],
 'കരാറിൽ IP\nവ്യക്തമായി എഴുതുക', topics.CTAS['staff'][0], theme='tip',
 cap_ml='ജീവനക്കാർ സ്ഥാപനത്തിൽ ജോലി ചെയ്യുമ്പോൾ ഉണ്ടാക്കുന്ന സോഫ്റ്റ്\u200cവെയറുകളും കോഡുകളും കമ്പനിയുടെ സ്വന്തമാണ്. ഇതിനായി അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ കൃത്യമായ IP അസൈൻമെന്റ് ക്ലോസ് ഉണ്ടായിരിക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് STAFF എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='All work and IP created by employees during their employment belongs to the company if properly assigned. Ensure your staff agreement has explicit IP assignment clauses. Comment STAFF for details.',
 cap_mg='Jeevanakkaar sthaapanathil joli cheyyumbol undaakkunna software-um code-um companyude swanthamaan. Ithinaayi appointment letter-il krithyamaaya IP assignment clause undaayirikkanam. Kooduthal vivarangalkk STAFF enn comment cheyyoo.')

duo('sad066', 'consultant_intern', 'B', 'metro', 'ഫ്രീലാൻസർക്ക്\nനൽകേണ്ടത് എന്ത്\nകരാറാണ്?', [('A', 'wide', 'കിരണേ, ഫ്രീലാൻസർക്കുള്ള കൺസൾട്ടന്റ് കരാർ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ നിന്ന് വേറെയാണോ?'), ('V', 'V', 'അഞ്ജലീ, സാധാരണ സ്റ്റാഫിന് നൽകുന്ന ലെറ്റർ കൊടുത്താൽ പോരേ?'), ('A', 'A', 'പോരാ, ഫ്രീലാൻസർമാർക്ക് ജോലി സ്വഭാവവും IP കൈമാറ്റവും ഉള്ള പ്രത്യേക കരാറാണ് വേണ്ടത്.'), ('V', 'wide', 'കൺസൾട്ടന്റ് അഗ്രിമെന്റ് വഴി ഉത്തരവാദിത്തങ്ങളും പെയ്മെന്റും കൃത്യമാക്കാം.')],
 'ഫ്രീലാൻസർക്ക് നൽകാം\nകൺസൾട്ടന്റ് അഗ്രിമെന്റ്', topics.CTAS['staff'][1], theme='new',
 cap_ml='കൺസൾട്ടന്റുമാർക്കും ഫ്രീലാൻസർമാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്ററല്ല നൽകേണ്ടത്. അവരുടെ ജോലി പരിധിയും IP അവകാശവും വ്യക്തമാക്കുന്ന കൺസൾട്ടന്റ് അഗ്രിമെന്റാണ് ഒപ്പിടേണ്ടത്. കൂടുതൽ അറിയാൻ OFFERLETTER എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Consultants and freelancers require a dedicated consultant agreement, not a standard employee appointment letter. Define scope of work and IP rights clearly. Comment OFFERLETTER for assistance.',
 cap_mg='Consultant-maarkkum freelancer-maarkkum appointment letter allal nalkendath. Avarude joli paridhiyum IP avakaashavum vyakthamaakkunna consultant agreement aan oppidendath. Kooduthal ariyaan OFFERLETTER enn comment cheyyoo.')

duo('sad067', 'training_bond', 'B', 'classroom', 'ട്രെയിനിംഗ് ബോണ്ടിലെ\nമുഴുവൻ തുകയും\nവാങ്ങാൻ പറ്റുമോ?', [('A', 'wide', 'ആദർശേ, സ്ഥാപനത്തിലെ ട്രെയിനിംഗ് ബോണ്ട് കേസ് കൊടുത്താൽ മുഴുവൻ തുകയും കിട്ടുമോ?'), ('V', 'V', 'നിമ്മീ, വ്യവസ്ഥ ലംഘിച്ച് പോയാൽ ബോണ്ടിൽ എഴുതിയ തുക മുഴുവൻ കൊടുക്കണ്ടേ?'), ('A', 'A', 'സെക്ഷൻ 74 പ്രകാരം പരിശീലനത്തിന് ചിലവായ ന്യായമായ തുക മാത്രമേ ഈടാക്കാൻ കഴിയൂ.'), ('V', 'wide', 'യഥാർത്ഥ ചിലവുകൾ കാണിക്കുന്ന തെളിവുകൾ ഉണ്ടെങ്കിൽ മാത്രമേ നഷ്ടപരിഹാരം സാധ്യമാകൂ.')],
 'ന്യായമായ ചിലവ്\nമാത്രമേ ഈടാക്കാനാവൂ', topics.CTAS['staff'][0], theme='faq',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ടുകൾ വഴി ഭീമമായ തുക ഈടാക്കാൻ കോടതികൾ അനുവദിക്കാറില്ല. ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ട് സെക്ഷൻ 74 പ്രകാരം പരിശീലനത്തിന് യഥാർത്ഥത്തിൽ ഉണ്ടായ ന്യായമായ ചിലവുകൾ മാത്രമേ ഈടാക്കാനാകൂ. സംശയങ്ങൾക്ക് STAFF എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Training bonds cannot enforce arbitrary penalty amounts under Section 74. Courts only allow reasonable compensation based on actual training expenses incurred. Comment STAFF to learn more.',
 cap_mg='Training bond-ukal vazhi bheemaaya thuka eetaakkaan court-ukal anuvadikkaarilla. Section 74 prakaaram prasheelanathinn yathaarthathil undaaya nyaayamaaya chilavukal maathrame eetaakkaanaadoo. Samshayangalokk STAFF enn comment cheyyoo.')

duo('sad068', 'first_hire', 'B', 'library', 'ശമ്പളത്തിലെ അലവൻസ്\nകൂടിയാൽ ഉള്ള\nനിയമം അറിഞ്ഞോ?', [('A', 'wide', 'അനൂപേ, ജീവനക്കാരുടെ ശമ്പള അലവൻസ് കണക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ എങ്ങനെ എഴുതണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, അലവൻസുകൾ എത്ര വേണമെങ്കിലും നൽകാൻ കഴിയില്ലേ?'), ('A', 'A', 'അലവൻസുകൾ ആകെ ശമ്പളത്തിന്റെ 50 ശതമാനത്തിൽ കൂടിയാൽ അത് വേജസിൽ കൂട്ടപ്പെടും.'), ('V', 'wide', 'ലേബർ കോഡ് അനുസരിച്ച് ശമ്പള ഘടന ശരിയായി തയ്യാറാക്കുന്നത് ഭാവി ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കും.')],
 'ശമ്പള ഘടന\nകൃത്യമായി എഴുതൂ', topics.CTAS['staff'][1], theme='crm',
 cap_ml='പുതിയ ലേബർ കോഡുകൾ പ്രകാരം ശമ്പളത്തിൽ അലവൻസുകൾ 50% ന് മുകളിലായാൽ അത് വേജസിന്റെ പരിധിയിൽ വരും. അപ്പോയിന്റ്മെന്റ് ലെറ്ററുകൾ തയ്യാറാക്കുമ്പോൾ ശമ്പള ഘടന കൃത്യമായി രേഖപ്പെടുത്തണം. കൂടുതൽ വിവരങ്ങൾക്ക് OFFERLETTER എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Under the Labour Codes, allowances exceeding 50% of total compensation are added back to wages calculations. Ensure your employment letters follow proper wage structures. Comment OFFERLETTER to get started.',
 cap_mg='Puthiya Labour Codes prakaaram shambalathil allowances 50% nn mukalilaayaal ath wages-inte paridhiyil varum. Appointment letter-ukal thayyaaraakkumbol shambala ghadana krithyamaayi rekhappaduthanam. Kooduthal vivarangalkk OFFERLETTER enn comment cheyyoo.')

duo('sad069', 'staff_left', 'B', 'beach', 'സ്റ്റാഫ് പോകുമ്പോൾ\nഈ ഡാറ്റയും\nഅക്കൗണ്ടും കിട്ടിയോ?', [('A', 'wide', 'നിഖിലേ, ജീവനക്കാർ ജോലി വിടുമ്പോഴുള്ള ഡാറ്റ തിരികെ വാങ്ങൽ ലെറ്ററിൽ ഉണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, അവർ ഉപയോഗിച്ച ലാപ്ടോപ്പും കമ്പനി അക്കൗണ്ടുകളും തിരികെ നൽകാൻ ബാധ്യസ്ഥരാണോ?'), ('A', 'A', 'അതെ, ലാപ്ടോപ്പ്, ഡാറ്റ, സോഷ്യൽ മീഡിയ അക്കൗണ്ടുകൾ എന്നിവ തിരികെ നൽകണമെന്ന് കരാറിൽ വേണം.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ വിവര സുരക്ഷ ഉറപ്പാക്കാൻ എക്സിറ്റ് വ്യവസ്ഥകൾ സഹായിക്കും.')],
 'എക്സിറ്റ് വ്യവസ്ഥകൾ\nകൃത്യമായി എഴുതുക', topics.CTAS['staff'][0], theme='new',
 cap_ml='ജീവനക്കാർ സ്ഥാപനം വിടുമ്പോൾ കമ്പനിയുടെ ലാപ്ടോപ്പുകൾ, ഡാറ്റ, അക്കൗണ്ടുകൾ എന്നിവ തിരികെ നൽകേണ്ടത് നിർബന്ധമാണ്. ഇത് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലെ ഓഫ്ലോഡിംഗ് വ്യവസ്ഥകളിൽ ചേർക്കണം. സംശയങ്ങൾക്ക് STAFF എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Ensure employment agreements require the mandatory return of all company laptops, data, and official accounts upon exit. Protect your company assets clearly. Comment STAFF to resolve your queries.',
 cap_mg='Jeevanakkaar sthaapanam vidumbol companyude laptop-ukal, data, account-ukal enniva thirike nalkendath nirbandhamaan. Ith appointment letter-ile offloading vyavasthakalil cherkkanam. Samshayangalalkk STAFF enn comment cheyyoo.')


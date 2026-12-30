# val: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvt133', 'raising_round', 'A', 'office', '3 കാര്യം:\nകമ്പനി വാല്യുവേഷൻ\nരീതികൾ', [('A', 'wide', 'രാഹുലേ, കമ്പനി വാല്യുവേഷൻ ചെയ്യാൻ മൂന്ന് പ്രധാന രീതികളുണ്ട്.'), ('V', 'V', 'നേഹ, ഏതൊക്കെയാണെന്ന് അറിയാമോ?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ, കോമ്പറബിൾ ഡീൽസ്, നെറ്റ് അസറ്റ് എന്നിവയാണവ.'), ('V', 'wide', 'ബിസിനസിന്റെ ഘട്ടത്തിന് അനുസരിച്ചാണ് ഇവ തിരഞ്ഞെടുക്കുന്നത്.')],
 'അനുയോജ്യമായ രീതി\nതിരഞ്ഞെടുത്ത് മുന്നേറൂ', topics.CTAS['val'][0], theme='tip',
 cap_ml='കമ്പനി വാല്യുവേഷൻ ചെയ്യുമ്പോൾ ബിസിനസിന്റെ ഘട്ടത്തിനനുസരിച്ചുള്ള രീതി തിരഞ്ഞെടുക്കണം. പ്രാരംഭ സ്റ്റാർട്ടപ്പുകൾക്ക് പ്രൊജക്ഷനുകളും വിപണി സാധ്യതകളും ഉപയോഗിക്കാം. കൂടുതൽ അറിയാൻ VALUATION എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Choosing the right valuation method depends on your business stage. Early startups can lean on projections and market potential. Comment VALUATION to learn more.',
 cap_mg='Company valuation cheyyumbol business stage nokki reethi thirenjeduukkanam. Kooduthal ariyaan VALUATION enn comment cheyyu.')

duo('qvd134', 'nri_share_issue', 'B', 'rooftop', 'പ്രവാസി ഷെയർ നിക്ഷേപത്തിലെ\nവാല്യുവേഷൻ തെറ്റിയാൽ?', [('A', 'wide', 'ശ്യാമേ, പ്രവാസി നിക്ഷേപത്തിന് കമ്പനി വാല്യുവേഷൻ ചെയ്യുന്നത് അംഗീകൃത ആളായിരിക്കണം.'), ('V', 'V', 'ആര്യേ, ആരാണ് ഇത് ചെയ്തു നൽകുക?'), ('A', 'A', 'CA അല്ലെങ്കിൽ SEBI രജിസ്റ്റേർഡ് മർച്ചന്റ് ബാങ്കറുടെ റിപ്പോർട്ട് വേണം.'), ('V', 'wide', 'ഫെയർ വാല്യുവിന് താഴെ ഷെയർ നൽകാൻ നിയമപരമായി കഴിയില്ല.')],
 'പ്രവാസി സുഹൃത്തിന്\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['val'][1], theme='crm',
 cap_ml='പ്രവാസി നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ ഫെയർ വാല്യു അടിസ്ഥാനമാക്കിയുള്ള വാല്യുവേഷൻ റിപ്പോർട്ട് വേണം. അംഗീകൃത വിദഗ്ദ്ധർ നൽകുന്ന സർട്ടിഫിക്കറ്റ് ഇതിന് നിർബന്ധമാണ്. നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ പ്രവാസി സുഹൃത്തിന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Foreign investments require a proper valuation report certifying fair value. This must be certified by a CA or SEBI registered merchant banker. Send this to a friend planning to invest in India.',
 cap_mg='Pravasi nikshepam sweekarikkumbol fair value valuation report nirmbandham aanu. Naattil business thudaങ്ങaan agrahikkunna pravasi suhruthin ithu ayachukodukkoo.')

duo('qvd135', 'esop_plan', 'B', 'library', 'ജീവനക്കാർക്ക് ESOP കൊടുത്താൽ\nവാല്യുവേഷൻ വേണോ?', [('A', 'wide', 'അനൂപേ, ജീവനക്കാർക്ക് ESOP നൽകാൻ കമ്പനി വാല്യുവേഷൻ നിർബന്ധമാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, കമ്പനി തുടങ്ങി തുടക്കത്തിൽ ഇത് വേണമെന്നുണ്ടോ?'), ('A', 'A', 'ഉണ്ട്, ഷെയർ ഓപ്ഷൻ നൽകുന്നതിന് മുൻപ് വാല്യുവേഷൻ റിപ്പോർട്ട് തയ്യാറാക്കണം.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകളോടെ റിപ്പോർട്ട് എടുക്കുന്നതാണ് സുരക്ഷിതം.')],
 'നിങ്ങൾക്ക് ഇതിൽ എന്ത്\nസംശയമാണ്? കമന്റ് ചെയ്യൂ', topics.CTAS['val'][0], theme='faq',
 cap_ml='ജീവനക്കാർക്ക് ESOP പൂൾ ഒരുക്കുമ്പോൾ കൃത്യമായ വാല്യുവേഷൻ റിപ്പോർട്ട് ആവശ്യമാണ്. ഇത് നിയമപരമായ നടപടികൾ എളുപ്പമാക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ് ഉള്ളത്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ വീഡിയോ ചെയ്യാം.',
 cap_en='Setting up an ESOP pool requires a formal valuation report. This keeps your compliance standard correct. What question do you have on this? Comment below.',
 cap_mg='Jeevanakkaarkku ESOP kodukkaan valuation report aavashyamaanu. Njangalkku ithil enth samshayam aanullath? Comment cheyyu.')

duo('qvd136', 'partner_exit', 'A', 'home', 'പാർട്ണർ ഇറങ്ങുമ്പോൾ\nവാല്യുവേഷൻ റിപ്പോർട്ട്', [('A', 'wide', 'അരുണേ, പാർട്ണർ കമ്പനിയിൽ നിന്ന് പിരിയുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് വേണം.'), ('V', 'V', 'സ്നേഹേ, പഴയ വാല്യുവേഷൻ കണക്കുകൾ ഇതിനായി ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ഇല്ല, വാല്യുവേഷൻ റിപ്പോർട്ടിന് കൃത്യമായ തീയതിയും കാലാവധിയുമുണ്ട്.'), ('V', 'wide', 'അതിനാൽ ആ തീയതിയിലെ പുതിയ റിപ്പോർട്ട് തന്നെ എടുക്കണം.')],
 'കൃത്യമായ തീയതിയിലെ\nറിപ്പോർട്ട് കരുതൂ', topics.CTAS['val'][1], theme='new',
 cap_ml='പാർട്ണർ പിരിഞ്ഞുപോകുമ്പോഴോ വിഹിതം മാറുമ്പോഴോ പുതിയ തീയതിയിലെ വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കണം. പഴയ റിപ്പോർട്ടുകൾ ചിലപ്പോൾ സാധുവാകില്ല. കൂടുതൽ വിവരങ്ങൾക്ക് WORTH എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When a partner exits, a fresh valuation report for that specific date is required. Old reports may not be valid. Comment WORTH to know more.',
 cap_mg='Partner exit aakumbol puthiya thiyyathiyile valuation report edukkanam. Kooduthal vivarangalkku WORTH enn comment cheyyu.')

duo('qvd137', 'raising_round', 'A', 'gym', 'വരുമാനം ഇല്ലാത്ത കമ്പനിക്ക്\nവാല്യുവേഷൻ വരുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, വരുമാനം തുടങ്ങാത്ത സ്റ്റാർട്ടപ്പിന്റെ വാല്യുവേഷൻ റിപ്പോർട്ട് എങ്ങനെ കിട്ടും?'), ('V', 'V', 'റിയാ, വിൽപ്പനയില്ലാതെ ഇത് കണക്കാക്കാൻ സാധിക്കുമോ?'), ('A', 'A', 'ഭാവിയിലെ സാധ്യതകളും പ്രൊജക്ഷനുകളും വെച്ച് CA റിപ്പോർട്ട് നൽകും.'), ('V', 'wide', 'ഇൻവെസ്റ്റർ പിച്ചിംഗിന് ഈ വാല്യുവേഷൻ സഹായിക്കും.')],
 'ഭാവി സാധ്യതകൾ\nകണക്കാക്കി മുന്നേറൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='വരുമാനം ഇല്ലാത്ത ആദ്യഘട്ട സ്റ്റാർട്ടപ്പുകൾക്കും പ്രൊജക്ഷനുകൾ അടിസ്ഥാനമാക്കി വാല്യുവേഷൻ ചെയ്യാം. ഇൻവെസ്റ്റർ ചർച്ചകൾക്ക് ഇത് വളരെ ഉപയോഗപ്രദമാണ്. വിശദാംശങ്ങൾക്ക് VALUATION എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Early-stage startups with no revenue can still get a valuation based on projections and market potential. Comment VALUATION to learn more.',
 cap_mg='Varumaanam illatha startupukalkkum projections vechu valuation cheyyaam. Kooduthal ariyan VALUATION enn comment cheyyu.')

duo('qvd139', 'raising_round', 'A', 'beach', 'വാല്യുവേഷൻ റിപ്പോർട്ട്\nഎത്ര മാസം കാലാവധിയുണ്ട്?', [('A', 'wide', 'നിഖിലേ, കമ്പനി വാല്യുവേഷൻ റിപ്പോർട്ട് എത്ര കാലം ഉപയോഗിക്കാൻ സാധിക്കും?'), ('V', 'V', 'ദിവ്യേ, പഴയ റിപ്പോർട്ട് പുതിയ ഫണ്ടിങ് റൗണ്ടിന് ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ഇല്ല, വാല്യുവേഷൻ റിപ്പോർട്ട് കുറച്ചു മാസങ്ങൾ മാത്രമേ പുതിയതായി കരുതപ്പെടൂ.'), ('V', 'wide', 'ബിസിനസ് വളരുന്നതനുസരിച്ച് പുതിയ തീയതിയിൽ റിപ്പോർട്ട് എടുക്കണം.')],
 'വാല്യുവേഷൻ റിപ്പോർട്ട്\nസമയാസമയം പുതുക്കൂ', topics.CTAS['val'][0], theme='new',
 cap_ml='വാല്യുവേഷൻ റിപ്പോർട്ടുകൾക്ക് ഒരു നിശ്ചിത കാലാവധി മാത്രമേയുള്ളൂ. ബിസിനസ് വളരുന്നതിനനുസരിച്ച് ഓരോ പുതിയ ഫണ്ടിങ് റൗണ്ടിനും ഇത് പുതുക്കേണ്ടി വരും. സംശയങ്ങൾക്ക് VALUATION എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Valuation reports are time-sensitive and valid only for a few months depending on the purpose. They must be updated as your business progresses. Comment VALUATION for details.',
 cap_mg='Valuation reportukalkku kaalaavadhi undu. Business valarumbol puthiya report edukkanam. Detailsinayi VALUATION enn comment cheyyu.')


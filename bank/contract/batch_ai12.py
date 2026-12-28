# contract: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd078', 'client_deal', 'A', 'office', 'ക്ലയന്റ് എക്സ്ട്രാ വർക്ക്\nചോദിച്ചാൽ പണം കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റ് പറഞ്ഞ പണി കഴിഞ്ഞു. ഇപ്പോൾ ഇതിൽ ചെറിയൊരു മാറ്റം കൂടി വേണമെന്ന് പറയുന്നു.'), ('V', 'V', 'നേഹ, നമ്മൾ അത് ചെയ്തു കൊടുക്കണോ? കരാറിൽ ഇല്ലാത്ത പണിയല്ലേ ഇത്?'), ('A', 'A', 'കരാറിൽ സ്കോപ്പ് ഓഫ് വർക്ക് കൃത്യമായി എഴുതിയിട്ടുണ്ടെങ്കിൽ നമുക്ക് പണം ചോദിക്കാം.'), ('V', 'wide', 'പണി തുടങ്ങും മുമ്പ് സ്കോപ്പ് എഴുതിയാൽ തർക്കം ഒഴിവാക്കാം.')],
 'സ്കോപ്പ് ഓഫ് വർക്ക്\nകൃത്യമായി എഴുതുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ക്ലയന്റുമായുള്ള കരാറിൽ സ്കോപ്പ് ഓഫ് വർക്ക് കൃത്യമായി എഴുതാറുണ്ടോ? അധികമായി വരുന്ന പണികൾക്ക് പണം വാങ്ങാൻ ഇത് സഹായിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Do you include a clear scope of work in your client agreements? It helps you charge for extra tasks. What doubts do you have on this? Comment below and we will make a reel for good questions.',
 cap_mg='Clientumayulla karathil scope of work krithyamayi ezhutharundo? Athikamayi varunna panikalkku panam vangan ithu sahayikkum. Ningalkku ithil enthu samshayamannu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('kcd081', 'staff_contract', 'B', 'library', 'സ്റ്റാഫ് ചെയ്ത ജോലി\nആർക്ക് സ്വന്തം?', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ ഡിസൈനർ ചെയ്ത വർക്കുകൾ അയാൾ സ്വന്തം പോർട്ട്ഫോളിയോയിൽ ഇടുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് തടയാൻ പറ്റുമോ? ശമ്പളം കൊടുക്കുന്നത് നമ്മൾ അല്ലേ?'), ('A', 'A', 'കരാറിൽ IP അതായത് ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി ക്ലോസ് ഉണ്ടെങ്കിൽ വർക്ക് കമ്പനിയുടേതാണ്.'), ('V', 'wide', 'ജോലിക്ക് എടുക്കുമ്പോൾ തന്നെ ഇത് കരാറിൽ എഴുതണം.')],
 'IP ക്ലോസ്\nമറക്കരുത്', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ജീവനക്കാർ ചെയ്യുന്ന ജോലിയുടെ ഉടമസ്ഥാവകാശം കമ്പനിക്ക് ലഭിക്കാൻ കരാറിൽ IP ക്ലോസ് വേണം. കോൺഫിഡൻഷ്യാലിറ്റി കാര്യങ്ങളും ഇതിൽ ഉൾപ്പെടുത്താം. സ്റ്റാഫ് കരാർ നിങ്ങൾക്കുണ്ടോ?',
 cap_en='To ensure the company owns the work done by employees, include an IP clause in the contract. You can also include confidentiality terms. Do you have a staff contract?',
 cap_mg='Jeevanakkar cheyyunna joliyude udamasthavakasham companykk labhikkan karathil IP clause venam. Confidentiality karyangalum ithil ulppedutham. Staff karar ningalkkundo?')

duo('kcd082', 'vendor_deal', 'B', 'beach', 'സാധനം വന്നപ്പോൾ കേട്.\nസപ്ലയർ മാറുന്നില്ലേ?', [('A', 'wide', 'നിഖിലേ, സപ്ലയർ അയച്ച സാധനങ്ങളിൽ പകുതിയും കേടാണ്. തിരിച്ചു എടുക്കാൻ അവർ തയ്യാറല്ല.'), ('V', 'V', 'ദിവ്യേ, കരാറിൽ ഇതിനെക്കുറിച്ച് എന്തെങ്കിലും എഴുതിയിട്ടുണ്ടോ?'), ('A', 'A', 'ഡിഫെക്ട്സ് അല്ലെങ്കിൽ ഡെലിവറി ടേംസ് കരാറിൽ ഉണ്ടെങ്കിൽ നമുക്ക് അവരോട് ചോദിക്കാം.'), ('V', 'wide', 'സാധനം വാങ്ങുമ്പോൾ ക്വാളിറ്റി ചെക്ക് നിബന്ധനകൾ കരാറിൽ വെക്കണം.')],
 'സപ്ലയർ കരാറിൽ\nക്വാളിറ്റി എഴുതുക', topics.CTAS['contract'][1], theme='crm',
 cap_ml='സപ്ലയർ കരാറുകളിൽ സാധനങ്ങളുടെ ഗുണനിലവാരവും ഡെലിവറി സമയവും കൃത്യമായി രേഖപ്പെടുത്തണം. ഇത് ബിസിനസ് നഷ്ടം ഒഴിവാക്കാൻ സഹായിക്കും. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Supplier contracts should clearly state quality standards and delivery timelines. This helps avoid business losses. Send this video to your friend.',
 cap_mg='Supplier kararukalil sadhanangalude gunanilavaram delivery samayavum krithyamayi rekhappeduthanam. Ithu business nashtam ozhivakkan sahayikkum. Ee video ningalude suhruthinu ayachu kodukkoo.')

duo('kct083', 'client_deal', 'A', 'home', '3 കാര്യം:\nബിസിനസ് കരാറിൽ വേണം', [('A', 'wide', 'അരുണേ, ഒരു ക്ലയന്റ് കരാറിൽ പ്രധാനമായും എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, പണം തരുന്ന രീതി, പണി തീർക്കേണ്ട സമയം, തർക്കങ്ങൾ തീർക്കുന്ന വഴി എന്നിവ വേണം.'), ('A', 'A', 'കൂടാതെ കരാർ അവസാനിപ്പിക്കാനുള്ള ടെർമിനേഷൻ ക്ലോസും നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇൻവെസ്റ്റർമാർ വരുമ്പോൾ ഈ കരാറുകൾ എല്ലാം പരിശോധിക്കും.')],
 'കരാർ ഇല്ലാതെ\nബിസിനസ് ചെയ്യരുത്', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ഒരു ബിസിനസ് കരാറിൽ പേയ്മെന്റ് ടേംസ്, ഡെലിവറി ടൈംലൈൻ, ടെർമിനേഷൻ എന്നിവ കൃത്യമായി ഉണ്ടായിരിക്കണം. ഇൻവെസ്റ്റർമാർ നിങ്ങളുടെ പ്രധാന കരാറുകൾ പരിശോധിക്കാറുണ്ട്. നിങ്ങളുടെ കരാറുകൾ റെഡിയാണോ?',
 cap_en='A business contract must include payment terms, delivery timelines, and termination clauses. Investors often check your key contracts. Are your contracts ready?',
 cap_mg='Oru business karathil payment terms, delivery timeline, termination enniva krithyamayi undayirikkanam. Investors ningalude pradhana kararukal parishodhikkaraundu. Ningalude kararukal readyano?')

duo('kcd084', 'freelance_service', 'A', 'classroom', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ\nകരാർ ചോദിക്കുമോ?', [('A', 'wide', 'ആദർശേ, നമ്മൾ ഫ്രീലാൻസർമാരെ വെച്ചാണ് വർക്ക് ചെയ്യുന്നത്. കരാർ ഒന്നും എഴുതിയിട്ടില്ല.'), ('V', 'V', 'നിമ്മീ, ഇൻവെസ്റ്റർ വരുമ്പോൾ ഇത് പ്രശ്നമാകുമോ? അവർ ഇതൊക്കെ നോക്കുമോ?'), ('A', 'A', 'തീർച്ചയായും. ഡ്യൂ ഡിലിജൻസ് സമയത്ത് എല്ലാ പ്രധാന കരാറുകളും അവർ പരിശോധിക്കും.'), ('V', 'wide', 'കരാറുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഒരു രജിസ്റ്റർ ഉണ്ടാക്കുന്നത് നല്ലതാണ്.')],
 'ഇൻവെസ്റ്റർ വരും മുമ്പ്\nകരാർ ശരിയാക്കൂ', topics.CTAS['contract'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിൽ ഇൻവെസ്റ്റ്മെന്റ് വേണമെന്നുണ്ടെങ്കിൽ പ്രധാന കരാറുകളെല്ലാം കൃത്യമായിരിക്കണം. ഡ്യൂ ഡിലിജൻസിൽ ഇത് പ്രധാനമാണ്. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='If you want investment in your business, all key contracts must be in order. This is crucial during due diligence. Send this to a friend starting a new business.',
 cap_mg='Ningalude businessil investment venamennundengil pradhana kararukalellam krithyamayirikkanam. Due diligence-il ithu pradhanamanu. Puthiya business thudangunna suhruthinu ithu ayakkoo.')


# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd142', 'vendor_deal', 'B', 'library', 'സപ്ലയറുമായുള്ള കരാറിൽ എന്തൊക്കെ\nകാര്യങ്ങൾ വ്യക്തമായിരിക്കണം?', [('A', 'wide', 'അനൂപേ, സപ്ലയർ കരാറിൽ സാധനങ്ങളുടെ വിവരങ്ങൾ വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഡെലിവറി സമയവും തീയതിയും കൃത്യമായി എഴുതുക.'), ('A', 'A', 'ഗുണനിലവാരമില്ലെങ്കിൽ എന്ത് ചെയ്യണം എന്ന് പറയണം.'), ('V', 'wide', 'വ്യക്തമായ നിബന്ധനകൾ നഷ്ടങ്ങൾ ഒഴിവാക്കും.')],
 'സപ്ലയർ കരാർ കൃത്യമായാൽ\nതർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['contract'][1], theme='faq',
 cap_ml='സപ്ലയർമാരുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ ഡെലിവറി സമയവും സാധനങ്ങളുടെ വിവരങ്ങളും വ്യക്തമായി ചേർക്കണം. നിങ്ങളുടെ സപ്ലയർ കരാർ എങ്ങനെയാണ്?',
 cap_en='Vendor agreements need clear specs, delivery timelines, and defect terms. How do you handle your suppliers?',
 cap_mg='Vendor agreementsil specs, delivery timelines, defects enniva clear aayi ezhuthanam.')

duo('kcd143', 'staff_contract', 'A', 'rooftop', 'ജീവനക്കാരുടെ നിയമന കരാറിൽ\nശ്രദ്ധിക്കേണ്ട പ്രധാന നിയമങ്ങൾ', [('A', 'wide', 'ശ്യാമേ, ജോലിയുടെ വിവരങ്ങളും ഉത്തരവാദിത്തങ്ങളും വ്യക്തമാക്കുക.'), ('V', 'V', 'ആര്യേ, രഹസ്യസ്വഭാവമുള്ള വിവരങ്ങൾ സൂക്ഷിക്കുന്നതിനുള്ള വ്യവസ്ഥകൾ വേണം.'), ('A', 'A', 'സ്ഥാപനത്തിന് വേണ്ടി ചെയ്യുന്ന ജോലിയുടെ അവകാശം ആർക്ക്?'), ('V', 'wide', 'കരാറിലെ വ്യവസ്ഥകൾ ഇരുവിഭാഗത്തിനും വ്യക്തമായിരിക്കണം.')],
 'ജീവനക്കാരുടെ കരാർ\nകൃത്യമായി ഉണ്ടാക്കുക', topics.CTAS['contract'][0], theme='new',
 cap_ml='എംപ്ലോയ്മെന്റ് കരാറുകളിൽ കോൺഫിഡൻഷ്യാലിറ്റിയും ജോലിയുടെ അവകാശങ്ങളും വ്യക്തമായി എഴുതണം. ഇത് വളരെ പ്രധാനപ്പെട്ട ഒന്നാണ്.',
 cap_en='Employment agreements must clearly cover confidentiality and IP rights. Are your staff contracts up to date?',
 cap_mg='Employment agreementsil confidentialityyum work ownershipum clear aayi irikkanam.')

duo('kcd144', 'unpaid_dues', 'B', 'home', 'കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം\nസ്റ്റാമ്പ് ഇല്ലാത്ത കരാറുകൾ', [('A', 'wide', 'അരുണേ, ശരിയായ രീതിയിൽ സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ.'), ('V', 'V', 'സ്നേഹേ, കോടതിയിൽ തെളിവായി സ്വീകരിക്കാൻ തടസ്സമാകും.'), ('A', 'A', 'കുറവ് ഡ്യൂട്ടിയും പിഴയും അടച്ചാൽ മാത്രമേ സ്വീകരിക്കൂ.'), ('V', 'wide', 'ഇ-സ്റ്റാമ്പിംഗ് സംവിധാനം ഇപ്പോൾ ലഭ്യമാണ്.')],
 'സ്റ്റാമ്പ് ഇല്ലാത്ത കരാർ\nകോടതിയിൽ തടസ്സമാകും', topics.CTAS['contract'][0], theme='crm',
 cap_ml='കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം ശരിയായി സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ തെളിവായി സ്വീകരിക്കാൻ ബുദ്ധിമുട്ടാണ്. ഇ-സ്റ്റാമ്പിംഗ് ഉപയോഗിക്കുക.',
 cap_en='Under the Kerala Stamp Act, unstamped agreements can be refused as evidence until duty and penalty are paid.',
 cap_mg='Kerala Stamp Act prakaram unstamped agreements evidencayi edukkan thadassam varam.')

duo('kct145', 'freelance_service', 'A', 'metro', '3 കാര്യം: മികച്ച ബിസിനസ്\nകരാറിൽ ഉണ്ടാകേണ്ടത്', [('A', 'wide', 'കിരണേ, ഒന്നാമത് കക്ഷികളുടെ വ്യക്തമായ വിവരങ്ങൾ.'), ('V', 'V', 'അഞ്ജലീ, രണ്ടാമത് പണം നൽകുന്നതിനുള്ള കൃത്യമായ നിബന്ധനകൾ.'), ('A', 'A', 'മൂന്നാമത് തർഹങ്ങൾ പരിഹരിക്കുന്നതിനുള്ള വഴികൾ.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കരാറിൽ നിർബന്ധമായും വേണം.')],
 'നല്ല കരാർ ഉണ്ടാക്കൂ\nബിസിനസ് സുരക്ഷിതമാക്കൂ', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ഏതൊരു ബിസിനസ് കരാറിലും കക്ഷികൾ, പെയ്മെന്റ് നിബന്ധനകൾ, തർക്ക പരിഹാരം എന്നിവ നിർബന്ധമായും ചേർക്കണം. ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='Three key things every business contract needs: parties, payment terms, and dispute resolution.',
 cap_mg='Moonu karyangal business contractil vendathu: parties, payment terms, dispute resolution.')

duo('kcd146', 'client_deal', 'A', 'office', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ പ്രധാനപ്പെട്ട\nകരാറുകൾ പരിശോധിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപകർ ഡ്യൂ ഡിജിലൻസ് സമയത്ത് കരാറുകൾ പരിശോധിക്കും.'), ('V', 'V', 'നേഹ, പ്രധാന ക്ലയന്റ്, സപ്ലയർ കരാറുകൾ അവർ നോക്കും.'), ('A', 'A', 'കരാറുകൾ കൃത്യമായി സൂക്ഷിക്കുന്നത് വിശ്വാസ്യത കൂട്ടും.'), ('V', 'wide', 'ബിസിനസ് രേഖകൾ എപ്പോഴും വ്യവസ്ഥയോടെ സൂക്ഷിക്കുക.')],
 'കരാറുകൾ കൃത്യമായി സൂക്ഷിക്കുക\nനിക്ഷേപകർ പരിശോധിക്കും', topics.CTAS['contract'][0], theme='faq',
 cap_ml='നിക്ഷേപകർ ഫണ്ടിംഗ് സമയത്ത് പ്രധാനപ്പെട്ട കസ്റ്റമർ, സപ്ലയർ കരാറുകൾ പരിശോധിക്കാറുണ്ട്. കരാറുകൾ കൃത്യമായി സൂക്ഷിക്കുക.',
 cap_en='Investors check key customer and vendor contracts during due diligence. Keep your records ready.',
 cap_mg='Investors due diligencinte samayam key contracts check cheyyum.')

duo('kcd147', 'staff_contract', 'A', 'library', 'സ്ഥാപനത്തിന്റെ ലീസ് കരാറിൽ\nശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യം', [('A', 'wide', 'അനൂപേ, ചില ലീസ് കരാറുകൾ നിർബന്ധമായും രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, കാലാവധിയുടെ അടിസ്ഥാനത്തിലാണ് രജിസ്ട്രേഷൻ വരുന്നത്.'), ('A', 'A', 'നിയമപരമായ നടപടികൾ കൃത്യമായി പാലിക്കുക.'), ('V', 'wide', 'വ്യക്തതയുള്ള വാടക കരാറുകൾ ഭാവി തർക്കങ്ങൾ ഒഴിവാക്കും.')],
 'ലീസ് കരാറുകൾ\nനിയമപ്രകാരം രജിസ്റ്റർ ചെയ്യുക', topics.CTAS['contract'][0], theme='new',
 cap_ml='ചില ലീസ് കരാറുകൾ നിർബന്ധമായും രജിസ്റ്റർ ചെയ്യേണ്ടതുണ്ട്. കാലാവധി നോക്കി നിയമപരമായ നടപടികൾ പാലിക്കുക.',
 cap_en='Some lease documents, such as leases above a certain term, must be registered properly.',
 cap_mg='Lease agreementsil certain termil kooduthal uduvenkil registration vendi varum.')


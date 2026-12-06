# nda: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd061', 'vendor_supplier', 'B', 'metro', 'ക്ലയന്റ് അയച്ച NDA സാധുവാണോ?', [('A', 'wide', 'കിരണേ, ഈ NDA നിയമപരമായി നിലനിൽക്കുമോ?'), ('V', 'V', 'അഞ്ജലീ, സംസ്ഥാന നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്താൽ നിലനിൽക്കും.'), ('A', 'A', 'വ്യവസ്ഥകളും കാലാവധിയും ശരിയായി എഴുതിയിട്ടുണ്ടോ?'), ('V', 'wide', 'കോടതി തടയൽ ഉത്തരവുകൾ ഇതിലൂടെ നേടാം.')],
 'സ്റ്റാമ്പ് പേപ്പർ പ്രധാനം.\nവസ്തുതകൾ കൃത്യമാക്കൂ.', topics.CTAS['nda'][0], theme='new',
 cap_ml='സംസ്ഥാന സ്റ്റാമ്പ് നിയമം അനുസരിച്ച് ശരിയായി തയ്യാറാക്കിയ NDA നിയമപരമായി നിലനിൽക്കും. കരാറിലെ വ്യവസ്ഥകൾ കൃത്യമാണെന്ന് ഉറപ്പാക്കുക. കരാറുകളിൽ ഒപ്പിടും മുൻപ് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='An NDA is legally enforceable if properly drafted and stamped under state law. Ensure remedy terms and dates are clear. Do you verify agreements before signing?',
 cap_mg='State stamp law anusarichu tayaraakkiya NDA niyamaparamaayi nilanilkkum. Karaarile vyavasthakal krithyamaanennu urappaakkuka. Karaarukalil oppidum munpu sradhikkaarundo?')

duo('ndd062', 'employee_nda', 'A', 'office', 'കമ്പനി മാറുമ്പോൾ NDA ലംഘനമാകുമോ?', [('A', 'wide', 'രാഹുലേ, പഴയ കമ്പനിയിലെ വിവരങ്ങൾ ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹ, NDA ഒപ്പിട്ടിട്ടുണ്ടെങ്കിൽ അത് ലംഘനമാകും.'), ('A', 'A', 'ഒരു വശത്തേക്ക് മാത്രം ബാധകമായ എൻഡിഎയും ഉണ്ട്.'), ('V', 'wide', 'കരാറിലെ കാലവധി വരെ നിയമം ബാധകമാണ്.')],
 'കരാർ വ്യക്തമായി വായിക്കൂ.\nനിയമം പാലിക്കൂ.', topics.CTAS['nda'][1], theme='crm',
 cap_ml='ജീവനക്കാർ ഒപ്പിടുന്ന NDA ഒരു വശത്തേക്ക് മാത്രമുള്ളതോ ഉഭയകക്ഷി അടിസ്ഥാനത്തിലുള്ളതോ ആകാം. കാലാവധിയും വിവരങ്ങളുടെ പരിധിയും ശ്രദ്ധിക്കേണ്ടതുണ്ട്. ജീവനക്കാരുടെ കരാറുകൾ തയ്യാറാക്കിയിട്ടുണ്ടോ?',
 cap_en='Employee NDAs can be one-way or mutual with defined remedies. Know the scope and duration before switching jobs. Have you drafted employee NDAs for your startup?',
 cap_mg='Jeevanakkaar oppidunna NDA one-way aakaam. Kaalaavadhiyum vivarangalude paridhiyum sradhikkendathundu. Jeevanakkaarude karaarukal thayyaaraakkiyittundo?')

duo('ndt065', 'freelancer_nda', 'A', 'library', '3 കാര്യം: NDA ഒപ്പിടുമ്പോൾ', [('A', 'wide', 'അനൂപേ, ഫ്രീലാൻസർമാർ NDA കാണുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, വ്യക്തമായ പരിധിയും കാലയളവും നോക്കണം.'), ('A', 'A', 'ഇന്റർനെറ്റിലുള്ള വിവരങ്ങൾ ഒഴിവാക്കിയിട്ടുണ്ടോ എന്ന് പരിശോധിക്കണം.'), ('V', 'wide', 'ശരിയായ സ്റ്റാമ്പ് നിയമം പാലിച്ചിരിക്കണം.')],
 'കരാർ ശ്രദ്ധിച്ചു വായിക്കൂ.\nസുരക്ഷിതമായി ഒപ്പിടൂ.', topics.CTAS['nda'][0], theme='tip',
 cap_ml='NDA ഒപ്പിടുമ്പോൾ കാലാവധി, രഹസ്യ വിവരങ്ങളുടെ പരിധി, സ്റ്റാമ്പ് നിയമം എന്നിവ നിർബന്ധമായും ശ്രദ്ധിക്കണം. ലംഘനങ്ങൾ ഉണ്ടായാൽ നിയമപരമായ സംരക്ഷണം ലഭിക്കും. നിങ്ങളും ഫ്രീലാൻസ് ജോലികൾ ചെയ്യാറുണ്ടോ?',
 cap_en='When signing an NDA, check duration, confidentiality scope, and stamp duty requirements. Protect your rights legally. Do you handle freelance projects under NDA?',
 cap_mg='NDA oppidumpol kaalaavadhi, scope, stamp duty enniva sradhikkanam. Legal protection urappaakkuka. Ningal freelance projects NDA vazhi cheyyaarundo?')

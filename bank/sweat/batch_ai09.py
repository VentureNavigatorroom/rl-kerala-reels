# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd071', 'left_halfway', 'A', 'gym', 'പകുതിക്ക് പോയ പാർട്ണർ ഷെയർ\nകൊണ്ടുപോയി', [('A', 'wide', 'ജസ്റ്റിനേ, ആറു മാസം കൂടെ നിന്നിട്ട് ടെക് ഡെവലപ്പർ പകുതിക്ക് വെച്ച് പോയി.'), ('V', 'V', 'റിയാ, അയാൾക്ക് കൊടുത്ത ഷെയർ ഒക്കെ ഇനി എന്ത് ചെയ്യും?'), ('A', 'A', 'വെസ്റ്റിംഗ് ക്ലിഫ് ഇല്ലാതെ ഷെയർ കൊടുത്താൽ തിരികെ കിട്ടില്ല.'), ('V', 'wide', 'ആദ്യത്തെ കുറച്ചു മാസം ലോക്ക് ഇൻ ഉണ്ടായിരിക്കണം.')],
 'വെസ്റ്റിംഗ് ഇല്ലാതെ\nഷെയർ നൽകരുത്.', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='പകുതിക്ക് പോകുന്ന പങ്കാളികൾ ഓഹരിയുമായി പോകാതിരിക്കാൻ വെസ്റ്റിംഗും ക്ലിഫും അത്യന്താപേക്ഷിതമാണ്.',
 cap_en='Vesting and cliffs prevent partners from leaving with shares too early.',
 cap_mg='Pathukikku pouna pangalikal ohariyumayi pokathirikkan vestigum cliffum adhyanthapekshithamanu.')

duo('swd072', 'dev_for_equity', 'B', 'metro', 'ഡെവലപ്പർക്ക് ആപ്പിന് പകരം ഷെയർ നൽകി', [('A', 'wide', 'കിരണേ, പൈസ ഇല്ലാത്തതുകൊണ്ട് ആപ്പ് ഉണ്ടാക്കാൻ ഷെയർ നൽകി.'), ('V', 'V', 'അഞ്ജലീ, ഇത് ഏറ്റവും ചെലവേറിയ രീതിയാണെന്ന് അറിയാമോ?'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ കമ്പനിയുടെ വലിയ പങ്ക് നഷ്ടപ്പെടും.'), ('V', 'wide', 'പിന്നീട് പുതിയ നിക്ഷേപകർ വരുമ്പോൾ ഇത് പ്രശ്നമാകും.')],
 'ഓഹരി കൊടുക്കും മുൻപ്\nരണ്ടു വട്ടം ആലോചിക്കുക.', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='ജോലിക്ക് പകരം ഷെയർ നൽകുന്നത് പലപ്പോഴും കമ്പനിക്ക് വലിയ നഷ്ടം വരുത്തിവെക്കും.',
 cap_en='Giving equity instead of payment is often the most expensive way to pay.',
 cap_mg='Joliku pakaram share nalkunnathu palappozhum companiku valiya nashtam varuthivekkum.')

duo('swd073', 'tech_cofounder', 'B', 'home', 'ഐപി കമ്പനിയുടെ പേരിൽ അല്ലേ?', [('A', 'wide', 'അരുണേ, ഡിസൈനും ലോഗോയും ഒക്കെ പുറത്തുനിന്നുള്ള ആൾ ചെയ്തു തന്നു.'), ('V', 'V', 'സ്നേഹേ, അതിന്റെ കോപ്പിറൈറ്റ് നമ്മൾ വാങ്ങിയിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ലെങ്കിൽ ആ ഐപി പൂർണ്ണമായും കമ്പനിയുടെ പേരിൽ മാറ്റണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസിൽ പണി കിട്ടും.')],
 'ഐപി സ്വന്തം പേരിൽ\nഇല്ലെങ്കിൽ പ്രശ്നം.', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='കമ്പനിക്കുള്ള ഡിസൈനുകളും കോഡുകളും കൃത്യമായി കമ്പനിയുടെ പേരിലേക്ക് മാറ്റിവെക്കണം.',
 cap_en='Assign all IP directly to the company name for smooth due diligence.',
 cap_mg='Compankulla designകളും codesum krithyamayi companiyude perilekku mattivekanam.')

duo('swt074', 'agency_equity', 'B', 'office', '3 കാര്യം: ഷെയർ നൽകും മുൻപ്\nഅറിഞ്ഞിരിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി വെസ്റ്റിംഗ് പിരീഡ് കൃത്യമായി പാലിക്കുക.'), ('V', 'V', 'നേഹ, രണ്ടാമതായി എല്ലാ അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ ആയിരിക്കണം.'), ('A', 'A', 'മൂന്നാമതായി ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നേരിട്ട് നൽകാൻ പറ്റില്ല.'), ('V', 'wide', 'ഈ നിയമങ്ങൾ പാലിച്ചില്ലെങ്കിൽ വലിയ നഷ്ടം വരും.')],
 'നിയമങ്ങൾ അറിഞ്ഞു മാത്രം\nഓഹരികൾ കൈമാറുക.', topics.CTAS['sweat'][1], theme='tip',
 cap_ml='ബിസിനസിൽ ഓഹരികൾ കൈമാറുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to know before sharing equity in your business. Send this reel to your friend.',
 cap_mg='Businessl oharikal kaimarumbol arinjirikkenda pradhanappetta munnu karyangal enthennanennu nokku. Send this reel to your friend.')


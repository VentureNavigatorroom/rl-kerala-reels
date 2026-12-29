# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd200', 'demat_due', 'B', 'metro', 'ഓഹരി അലോട്ട്മെന്റിന് ശേഷം\nPAS-3 നൽകിയോ?', [('A', 'wide', 'കിരണേ, ഓഹരികൾ നൽകിയാൽ റോക്കിലേക്ക് ഫോം നൽകണം.'), ('V', 'V', 'അഞ്ജലീ, അലോട്ട്മെന്റ് റിട്ടേൺ ആയ PAS-3 സമയം വൈകരുത്.'), ('A', 'A', 'ഇത് ചെയ്യാതിരുന്നാൽ പിന്നീട് വലിയ ബുദ്ധിമുട്ടാകും.'), ('V', 'wide', 'ഓരോ മാറ്റവും കൃത്യമായി ഫയൽ ചെയ്യുക.')],
 'ഫയലിംഗ് മുടങ്ങരുത്\nകൃത്യസമയത്ത് ചെയ്യൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ഓഹരികൾ അലോട്ട് ചെയ്ത ശേഷം ആർഒസിയിലേക്ക് റിട്ടേൺ ഓഫ് അലോട്ട്മെന്റ് നൽകണം. ഈ ഫയലിംഗ് സമയം തെറ്റാതെ ചെയ്യുക.',
 cap_en='After allotting shares, the return of allotment must be filed with the ROC. Do not miss this filing.',
 cap_mg='Oharikal allot cheytha sesham ROC-ilekku return of allotment nalkanam. Ithu thettathe cheyyanam.')

duo('ctd201', 'founder_split', 'A', 'home', 'പുതിയ റൗണ്ട് ഫണ്ടിങ്\nഓഹരി ശതമാനം കുറയ്ക്കുമോ?', [('A', 'wide', 'അരുണേ, ഓരോ പുതിയ നിക്ഷേപവും നിലവിലെ ശതമാനത്തെ ബാധിക്കും.'), ('V', 'V', 'സ്നേഹേ, ഓഹരികളുടെ ഡൈല്യൂഷൻ എല്ലാ റൗണ്ടിലും സംഭവിക്കാം.'), ('A', 'A', 'തുടക്കക്കാർ ഈ കണക്കുകൾ കൃത്യമായി മനസ്സിലാക്കണം.'), ('V', 'wide', 'ഭാവിയിലെ മാറ്റങ്ങൾ മുൻകൂട്ടി കാണുക.')],
 'ഡൈല്യൂഷൻ അറിയുക\nകണക്കുകൾ സൂക്ഷിക്കുക', topics.CTAS['cap'][0], theme='faq',
 cap_ml='ഓരോ പുതിയ റൗണ്ടിലും നിലവിലുള്ള ഓഹരി ഉടമകളുടെ ശതമാനം കുറയാം. ഇത് ഡൈല്യൂഷൻ എന്ന് അറിയപ്പെടുന്നു.',
 cap_en='Each new funding round reduces existing holders percentage. This is known as dilution.',
 cap_mg='Oro puthiya round-ilum nilavulla oharidamarude sathamanam kurayam. Ithu dilution ennu ariyappedunnu.')

duo('ctd202', 'pre_round', 'B', 'office', 'വാക്കുകൊടുത്ത ഓഹരികൾ\nരേഖകളിൽ വരുമോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യകാല സഹായികൾക്ക് വാക്കാൽ ഓഹരി നൽകാറുണ്ട്.'), ('V', 'V', 'നേഹ, ഇവ എഴുതി തയ്യാറാക്കി അംഗീകാരം നേടിയിരിക്കണം.'), ('A', 'A', 'രേഖകൾ ഇല്ലാഴ്മ പിന്നീട് വലിയ പ്രശ്നമാകും.'), ('V', 'wide', 'എല്ലാ വാഗ്ദാനങ്ങളും നിയമപരമായി രേഖപ്പെടുത്തുക.')],
 'വാക്കുകൾ പോരാ\nരേഖകൾ വേണം', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ആദ്യകാല സഹായികൾക്കോ ഉപദേശകർക്കോ നൽകിയ വാഗ്ദാനങ്ങൾ രേഖാമൂലം എഴുതി തയ്യാറാക്കണം. ഇത് കമ്പനി അംഗീകരിക്കുകയും വേണം.',
 cap_en='Promises of shares to early helpers must be written down and approved properly.',
 cap_mg='Aadhayakala sahayikalkko upadesakarkko nalkiya vagdanamgal rekamoolam ezhuthi thayarakkanam.')

duo('ctt203', 'messy_shares', 'B', 'home', '3 കാര്യം: ക്യാപ് ടേബിൾ\nകൃത്യമായി സൂക്ഷിക്കാൻ', [('A', 'wide', 'അരുണേ, ഷെയർ സർട്ടിഫിക്കറ്റുകളും ഡീമാറ്റ് രേഖകളും ഒത്തുനോക്കുക.'), ('V', 'V', 'സ്നേഹേ, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് അപ്ഡേറ്റ് ചെയ്തു വെക്കുക.'), ('A', 'A', 'ഓരോ അലോട്ട്മെന്റും റോക്കിൽ കൃത്യമായി ഫയൽ ചെയ്യുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കമ്പനിയിൽ പാലിക്കുക.')],
 'കണക്കുകൾ സൂക്ഷിക്കൂ\nസുരക്ഷിതരായിരിക്കൂ', topics.CTAS['cap'][0], theme='tip',
 cap_ml='ക്യാപ് ടേബിൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഷെയർ രേഖകളും രജിസ്റ്ററും ഫയലിംഗും കൃത്യമായിരിക്കണം.',
 cap_en='Keep your cap table accurate with these three steps: match records, update the register, and file on time.',
 cap_mg='Cap table കൃത്യമായി സൂക്ഷിക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. Share rekakalum register-um file cheyyuka.')

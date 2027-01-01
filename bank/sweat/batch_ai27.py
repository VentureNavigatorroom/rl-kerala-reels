# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd169', 'dev_for_equity', 'B', 'office', 'സ്റ്റാർട്ടപ്പിൽ ഫ്രീയായി കോഡ്\nഎഴുതാൻ ആളുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പൈസ കൊടുക്കാൻ ഇല്ലാത്തതുകൊണ്ട് സൗജന്യമായി ജോലിക്ക് ആളുകളെ എടുക്കുന്നു.'), ('V', 'V', 'നേഹ, ഇങ്ങനെ ആളെ എടുത്താൽ എന്താണ് കുഴപ്പം?'), ('A', 'A', 'ജോലി ചെയ്തയാൾ പെട്ടെന്ന് ഇറങ്ങിപ്പോയാൽ കമ്പനി ഷെയറിന്റെ വലിയ ഭാഗം അയാളുടെ കയ്യിൽ തന്നെ നിൽക്കും.'), ('V', 'wide', 'ആദ്യം തന്നെ വലിയ പങ്ക് കൊടുക്കാതെ വെസ്റ്റിംഗ് വെച്ച് മാത്രം നിയമങ്ങൾ ഉണ്ടാക്കുക.')],
 'ഷെയർ കൊടുക്കും മുൻപ്\nനിയമങ്ങൾ കൃത്യമാക്കുക', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പിൽ പൈസ ഇല്ലാത്തതുകൊണ്ട് ജോലിക്ക് പകരം ഷെയർ കൊടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Important things to keep in mind when offering equity instead of cash in startups.',
 cap_mg='Startup il paisa illathathukondu joliukku pakaram share kodukumbol shradhikendatha karyangal.')

duo('swd173', 'left_halfway', 'A', 'metro', 'ഷെയർ കൊടുത്തയാൾ\nപണി നിർത്തി പോയാൽ?', [('A', 'wide', 'കിരണേ, തുടക്കത്തിൽ ഒപ്പം നിന്നയാൾ കുറച്ചു മാസങ്ങൾ കഴിഞ്ഞു കമ്പനി വിട്ടു.'), ('V', 'V', 'അഞ്ജലീ, അയാൾക്ക് കൊടുത്ത ഷെയർ തിരികെ കിട്ടുമോ?'), ('A', 'A', 'ഗുഡ് ലീവർ ബാഡ് ലീവർ വ്യവസ്ഥകളും ബൈ-ബാക്ക് നിയമങ്ങളും കരാറിൽ ഉണ്ടാകണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഡെഡ് ഇക്വിറ്റി കമ്പനിയുടെ വളർച്ചയെ ബാധിക്കും.')],
 'കരാർ വ്യവസ്ഥകൾ\nആദ്യം തന്നെ എഴുതുക', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='കമ്പനിയിൽ നിന്നും ആളുകൾ ഇറങ്ങിപ്പോകുമ്പോൾ ഷെയറുകൾ തിരികെ പിടിക്കാൻ ഉള്ള വഴികൾ.',
 cap_en='Ways to take back shares when people leave the company.',
 cap_mg='Companyyil nindum alukal irangippogumbol shareukal thirike pidikkan ulla vazhikal.')

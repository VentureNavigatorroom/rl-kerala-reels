# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd144', 'dev_for_equity', 'A', 'office', 'ഷെയർ നൽകി കമ്പനി തുടങ്ങി,\nപക്ഷേ ജോലി ചെയ്ത ആൾ\nപാതിവഴിയിൽ പോയാൽ?', [('A', 'wide', 'രാഹുലേ, പണി ചെയ്യാൻ ഷെയർ കൊടുത്തു.'), ('V', 'V', 'നേഹ, അയാൾ കുറച്ചു മാസം കഴിഞ്ഞ് പോയി.'), ('A', 'A', 'കൊടുത്ത ഷെയർ മുഴുവൻ അയാളുടെ കൈയിൽ.'), ('V', 'wide', 'വെസ്റ്റിംഗ് ഇല്ലാഞ്ഞിട്ടാണ് ഈ അബദ്ധം.')],
 'വെസ്റ്റിംഗ് ഇല്ലെങ്കിൽ\nഷെയർ നഷ്ടം തന്നെ.', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='സ്റ്റാർട്ടപ്പിൽ ജോലിക്ക് പകരം ഷെയർ നൽകുമ്പോൾ വെസ്റ്റിംഗ് നിർബന്ധമാണ്. അല്ലെങ്കിൽ പണി പാതിവഴിയിൽ പോകുന്നവർ ഷെയറുമായി പോകും. ഈ കാര്യം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Giving equity for work without vesting is risky. Share this with founders who need to know how vesting works.',
 cap_mg='Startup-il jolikku pakaram share nalkumbol vesting nirbandamanu. Share this with a friend who is starting a business.')

duo('swd148', 'dev_for_equity', 'A', 'hospital', 'ഐപി കമ്പനിയുടെ പേരിൽ\nആണോ എന്ന് നോക്കൂ', [('A', 'wide', 'ജോസഫേ, ഡിസൈനും കോഡും ഡെവലപ്പർ തന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് കമ്പനിയുടെ പേരിൽ എഴുതി വാങ്ങിയിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ലെങ്കിൽ ഇൻവെസ്റ്റർമാർ അംഗീകരിക്കില്ല.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായിരിക്കണം.')],
 'ഐപി ഇല്ലെങ്കിൽ\nമൂല്യം ഇല്ല.', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='കമ്പനിക്കായി ഉണ്ടാക്കിയ ഡിസൈനും കോഡും ആപ്പും കൃത്യമായി കമ്പനിയുടെ പേരിലേക്ക് മാറ്റണം. ഇത് ഇൻവെസ്റ്റർ പരിശോധനയ്ക്ക് അത്യാവശ്യമാണ്.',
 cap_en='Intellectual property must be assigned to the company for due diligence.',
 cap_mg='Company-kkai undakkiya design-um code-um company-ude perilekku matanam. Comment DEVSHARE.')

duo('swd149', 'agency_equity', 'B', 'home', 'സ്റ്റാർട്ടപ്പിൽ ജോലിക്ക് പകരം\nഷെയർ നൽകുമ്പോൾ', [('A', 'wide', 'അരുണേ, പണത്തിന് പകരം ഷെയർ ചോദിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് ഏറ്റവും ചെലവേറിയ വഴിയാകാം.'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ കൂടുതൽ ഷെയർ പോകരുത്.'), ('V', 'wide', 'മറ്റ് വഴികൾ ആലോചിക്കുക.')],
 'കണക്കുകൾ നോക്കി\nമാത്രം ഷെയർ നൽകുക.', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='പണത്തിന് പകരം ഷെയർ നൽകുന്നത് പലപ്പോഴും വലിയ ചെലവായി മാറാറുണ്ട്. തുടക്കത്തിൽ തന്നെ കൂടുതൽ ഓഹരി നൽകരുത്.',
 cap_en='Giving equity instead of cash is often the most expensive way to pay.',
 cap_mg='Panathinu pakaram share nalkunnathu valiya chelavayi mararundu. Share this with a friend.')


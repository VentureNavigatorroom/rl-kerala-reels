# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd173', 'cloud_kitchen', 'A', 'office', 'വെള്ളം പരിശോധിച്ചില്ലെങ്കിൽ FSSAI\nപ്രശ്നമോ?', [('A', 'wide', 'രാഹുലേ, ക്ലൗഡ് കിച്ചണിലെ വെള്ളം പരിശോധിക്കണമെന്ന് കേട്ടു.'), ('V', 'V', 'നേഹ, അതെ, ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളം പരിശോധിക്കണം.'), ('A', 'A', 'ബിഐഎസ് മാനദണ്ഡപ്രകാരം വർഷത്തിലൊരിക്കൽ പരിശോധിച്ചാൽ മതി.'), ('V', 'wide', 'മുൻസിപ്പൽ വെള്ളമാണെങ്കിൽ ബിൽ സൂക്ഷിച്ചാൽ പോരേ.')],
 'വെള്ളത്തിന്റെ ഗുണനിലവാരം\nവർഷത്തിലൊരിക്കൽ ഉറപ്പാക്കൂ', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ക്ലൗഡ് കിച്ചണിൽ ഉപയോഗിക്കുന്ന വെള്ളം പരിശോധിക്കുന്നതിനെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. ബിഐഎസ് മാനദണ്ഡപ്രകാരം ഇത് പരിശോധിക്കേണ്ടതാണ്. നിങ്ങളുടെ കിച്ചണിൽ വെള്ളം പരിശോധിക്കാറുണ്ടോ?',
 cap_en='Do you test the water used in your cloud kitchen? Make sure to check the standards and keep the bills handy. Drop your questions below.',
 cap_mg='ക്ലൗഡ് കിച്ചണിൽ വെള്ളം പരിശോധിക്കുന്നതിനെക്കുറിച്ച് അറിയാമോ? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.')

duo('fst175', 'cafe_owner', 'A', 'rooftop', '3 കാര്യം: കഫേയിലെ ഹൈജീൻ റേറ്റിംഗ്', [('A', 'wide', 'ശ്യാമേ, കഫേയ്ക്ക് ഹൈജീൻ റേറ്റിംഗ് എടുക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആര്യേ, ആദ്യം ഫുഡ് ലൈസൻസും കൃത്യമായ ചട്ടങ്ങളും പാലിക്കണം.'), ('A', 'A', 'അംഗീകൃത ഓഡിറ്റ് ഏജൻസിയെ വെച്ച് പരിശോധന നടത്താം.'), ('V', 'wide', 'ലഭിക്കുന്ന റേറ്റിംഗ് ഉപഭോക്താക്കൾ കാണുന്നതുപോലെ പതിക്കണം.')],
 'ഹൈജീൻ റേറ്റിംഗ്\nബിസിനസിന് മുതൽക്കൂട്ട്', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='കഫേകളിലും ഹോട്ടലുകളിലും ഹൈജീൻ റേറ്റിംഗ് പ്രദർശിപ്പിക്കുന്നതിനെക്കുറിച്ച് അറിയാം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how hygiene ratings work for cafes and restaurants. Drop your questions in the comments below.',
 cap_mg='കഫേകളിൽ ഹൈജീൻ റേറ്റിംഗ് എത്രത്തോളം പ്രധാനമാണ്? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.')

duo('fsd176', 'cloud_kitchen', 'A', 'classroom', 'പഴയ ലൈസൻസ് പുതിയ കാറ്റഗറിയിലേക്ക്\nമാറ്റാം', [('A', 'wide', 'ആദർശേ, വ്യാപാരം മാറുമ്പോൾ ലൈസൻസും മാറ്റേണ്ടി വരുമോ?'), ('V', 'V', 'നിമ്മീ, ഇപ്പോൾ പോർട്ടലിൽ സെൽഫ് ഡിക്ലറേഷൻ വഴി മാറാം.'), ('A', 'A', 'നമ്പർ മാറില്ല, ഫീസും അഡ്ജസ്റ്റ് ചെയ്തു കിട്ടും.'), ('V', 'wide', 'അധികം ബുദ്ധിമുട്ടില്ലാതെ തന്നെ ഇത് ചെയ്യാം.')],
 'കാറ്റഗറി മാറ്റം\nഇപ്പോൾ വളരെ എളുപ്പം', topics.CTAS['fssai'][0], theme='new',
 cap_ml='FSSAI പുതിയ ഭേദഗതിപ്രകാരം ബിസിനസ് കാറ്റഗറി മാറുന്നവർക്ക് എളുപ്പത്തിൽ മൈഗ്രേറ്റ് ചെയ്യാം. നമ്പർ മാറില്ല.',
 cap_en='Migrating to a new category on the portal is now simple with self-declaration. Your licence number stays the same.',
 cap_mg='FSSAI കാറ്റഗറി മാറ്റത്തെക്കുറിച്ച് അറിയാമോ? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.')


# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('yd199', 'manufacturer', 'A', 'metro', 'ഉദ്യം പുതുക്കേണ്ടി\nവരുമോ?', [('A', 'wide', 'കിരണേ, പഴയ ഉദ്യം നമ്പർ മാറ്റമില്ലാതെ കിടക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് എപ്പോഴും പുതുക്കണോ?'), ('A', 'A', 'ഉദ്യമിന് പുതുക്കൽ ആവശ്യമില്ലെങ്കിലും വിവരങ്ങൾ മാറ്റണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം')],
 'വിവരങ്ങൾ എപ്പോഴും\nപുതുക്കി വെക്കുക', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനിൽ പുതിയ വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്യുക.',
 cap_en='Keep your Udyam registration details updated.',
 cap_mg='Udyam registrationil puthiya vivarangal update cheyyuka.')

duo('yd200', 'loan_seeker', 'A', 'classroom', 'ബാങ്ക് ലോണിന്\nഉദ്യം വേണോ?', [('A', 'wide', 'ആദർശേ, ബാങ്കിൽ ചെന്നപ്പോൾ ഉദ്യം ചോദിക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, ഇത് നിർബന്ധമാണോ?'), ('A', 'A', 'കൊലാറ്ററൽ രില്ലാത്ത ലോണുകൾക്ക് ഇത് സഹായകരമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം')],
 'രേഖകൾ തയ്യാറാക്കുക\nബാങ്കുമായി സംസാരിക്കുക', topics.CTAS['ud'][1], theme='new',
 cap_ml='ബാങ്ക് ലോണുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എങ്ങനെയെന്ന് അറിയൂ.',
 cap_en='Know how Udyam helps in getting bank loans without collateral.',
 cap_mg='Bank loanukalukku Udyam registration enganeyenru ariyu.')


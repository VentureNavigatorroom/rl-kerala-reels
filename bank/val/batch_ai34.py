# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd171', 'share_transfer', 'B', 'home', 'ഷെയർ മാറ്റുമ്പോൾ വാല്യുവേഷൻ\nറിപ്പോർട്ട്?', [('A', 'wide', 'അരുണേ, ഒരാളിൽ നിന്ന് മറ്റൊരാളിലേക്ക് ഷെയർ മാറ്റുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് വാല്യുവേഷൻ റിപ്പോർട്ട് വേണോ?'), ('A', 'A', 'അതെ, നിശ്ചിത രീതിയിലുള്ള മൂല്യനിർണയം വേണം.'), ('V', 'wide', 'ഇത് നിയമപരമായ കാര്യങ്ങൾക്ക് അത്യാവശ്യമാണ്.')],
 'ഷെയർ മാറ്റങ്ങൾ\nകൃത്യമായി ചെയ്യാം', topics.CTAS['val'][0], theme='crm',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് എന്തിനാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Why valuation report is needed during share transfer. Comment below.',
 cap_mg='Share kaimattam cheyyumbol valuation report enthinaan? Comment cheyyu.')

duo('qvd173', 'esop_plan', 'A', 'metro', 'പുതിയ റൗണ്ടിന് പഴയ വാല്യുവേഷൻ\nപറ്റുമോ?', [('A', 'wide', 'കിരണേ, കഴിഞ്ഞ വർഷത്തെ വാല്യുവേഷൻ റിപ്പോർട്ട് കൈവശമുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇത് പുതിയ നിക്ഷേപത്തിന് ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ഇല്ല, ബിസിനസ് വളരുമ്പോൾ ഇത് മാറ്റേണ്ടി വരും.'), ('V', 'wide', 'പുതിയ വിവരങ്ങൾ ചേർത്ത് വീണ്ടും ചെയ്യണം.')],
 'പഴയത് പോരാ\nപുതിയത് വേണം', topics.CTAS['val'][0], theme='faq',
 cap_ml='പുതിയ നിക്ഷേപത്തിന് പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് ഉപയോഗിക്കാൻ പറ്റുമോ? ഈ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you use an old valuation report for a new round? Send this to your entrepreneur friend.',
 cap_mg='Puthiya nikshepathinu pazhaya valuation report upayogikkaan pattumo? Ee koottukarannu ayachu kodukku.')

# val: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd130', 'esop_plan', 'A', 'classroom', 'ടീമിന് ഷെയർ കൊടുക്കും. കണക്ക് ആര്\nചെയ്യും?', [('A', 'wide', 'ആദർശേ, ESOP പോൾ ഉണ്ടാക്കി ടീമിന് ഷെയർ കൊടുക്കാൻ പോകുന്നു.'), ('V', 'V', 'നിമ്മീ, അതെന്തുകൊണ്ട്? ഓരോ ഷെയറിന്റെയും മൂല്യം ഔദ്യോഗികമായി നിർണ്ണയിക്കാൻ വേണം.'), ('A', 'A', 'റജിസ്റ്റേർഡ് വാല്യുവർ അല്ലെങ്കിൽ സെബി റജിസ്റ്റേർഡ് മർച്ചന്റ് ബാങ്കർ വഴി മാത്രമേ ഈ കണക്ക് ചെയ്യാൻ പറ്റൂ.'), ('V', 'wide', 'കേവൽ അനുമാനം അല്ല, ഔദ്യോഗിക രേഖ വേണം.')],
 'ഔദ്യോഗിക രേഖ ഇല്ലാതെ\nഷെയർ കൊടുക്കരുത്.', topics.CTAS['val'][1], theme='new',
 cap_ml='ESOP അനുസരിച്ച് ഷെയർ കൊടുക്കുമ്പോൾ ഔദ്യോഗിക വാല്യുവേഷൻ ആവശ്യമാണ്. റജിസ്റ്റേർഡ് വാല്യുവർ അല്ലെങ്കിൽ മർച്ചന്റ് ബാങ്കർ വഴി മാത്രം. നിങ്ങൾക്കും ടീമിന് ഷെയർ കൊടുക്കാനുണ്ടോ?',
 cap_en='Official valuation is needed when issuing shares via ESOP. Only registered valuers or merchant bankers can do this. Do you have ESOP plans?',
 cap_mg='ESOP anusarikkunne share kodukkumbol official valuation avashyamaanu. Registered valuer-aam merchant banker vaazhi maaraham. Ningalkkum teamku share kodukaananundo?')

duo('qvd131', 'raising_round', 'B', 'metro', 'വാല്യുവേഷൻ റിപ്പോർട്ടിന്റെ കാലാവധി', [('A', 'wide', 'കിരണേ, മുൻ റൗണ്ടിന് വാല്യുവേഷൻ ചെയ്തു. ഇപ്പോൾ പുതിയ റൗണ്ടിന് ആവശ്യമുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, റിപ്പോർട്ടിന്റെ തീയതി നോക്കൂ. അത് സാധാരണയായി ചുരുങ്ങിയ കാലയളവിനാണ് മാത്രം അഫലദായകം.'), ('A', 'A', 'ബിസിനസ് മാറുമ്പോൾ റിപ്പോർട്ട് നവീകരിക്കേണ്ടി വരും. പഴയ കണക്കുകൾ ഇപ്പോഴത്തെ അവസ്ഥയെ പ്രതിഫലിപ്പിക്കില്ല.'), ('V', 'wide', 'പുതിയ ഘട്ടത്തിന് പുതിയ കണക്ക് വേണം.')],
 'പഴയ കണക്കുകൾ\nപിന്നെ ഏത്?', topics.CTAS['val'][0], theme='new',
 cap_ml='വാല്യുവേഷൻ റിപ്പോർട്ടിന് ചുരുങ്ങിയ കാലയളവാണ്. ബിസിനസ് മാറുമ്പോൾ നവീകരിക്കേണ്ടി വരും. നിങ്ങളുടെ റിപ്പോർട്ട് പുതുക്കിയോ?',
 cap_en='Valuation reports have a limited validity. Need updating when business changes. Did you update your report?',
 cap_mg='Valuation reportku churangiya kaalayaveru. Business maarumbol navikerikkendi varum. Ngalude report putukkwayao?')

duo('qvt132', 'esop_plan', 'A', 'gym', '3 കാര്യം: ESOP കണക്കുകൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ESOP പോൾ ഉണ്ടാക്കുമ്പോൾ 3 കാര്യം ഓർക്കുക.'), ('V', 'V', 'റിയാ, ആദ്യം, ഷെയർ മൂല്യം ഔദ്യോഗികമായി നിർണ്ണയിക്കണം.'), ('A', 'A', 'രണ്ടാമതായി, റജിസ്റ്റേർഡ് വാല്യുവർ അല്ലെങ്കിൽ മർച്ചന്റ് ബാങ്കർ വഴി മാത്രം ഈ കണക്ക്.'), ('V', 'wide', 'മൂന്നാമതായി, കണക്ക് വ്യക്തമാക്കി കോംപ്ലൈൻസ് പാലിക്കണം.')],
 'ഔദ്യോഗിക കണക്കുകൾ\nസ്ഥിരമാക്കാൻ', topics.CTAS['val'][1], theme='tip',
 cap_ml='ESOP കണക്കുകൾക്കായി 3 കാര്യം ഓർക്കുക. ഔദ്യോഗിക വാല്യുവേഷൻ, റജിസ്റ്റേർഡ് വാല്യുവർ, കോംപ്ലൈൻസ്. നിങ്ങൾക്കും ESOP പ്ലാൻ ഉണ്ടോ?',
 cap_en='Remember 3 things for ESOP calculations. Official valuation, registered valuer, compliance. Do you have an ESOP plan?',
 cap_mg='ESOP kanakkullaikay 3 kaaryam orkuka. Official valuation, registered valuer, compliance. Ngalukku ESOP plan undo?')


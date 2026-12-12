# iec: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied229', 'first_exporter', 'A', 'office', 'ആദ്യം ബാങ്ക് തരുമോ?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ബില്ലിംഗ് ക്യാഷിയർക്ക് ഐഇസിയോഴ്ക്ക് അരുണ്ടിയും'), ('V', 'V', 'നേഹ, എന്തുകൊണ്ട്? എനിക്ക് അത് വേണ്ടില്ലല്ലോ'), ('A', 'A', 'ഇറക്കുമതിയ്ക്കും കയറ്റുമതിയ്ക്കും 10 അക്ക കോഡ് ബാങ്ക് ചോദിക്കും'), ('V', 'wide', 'അതിനാൽ മുമ്പേ കൈയിൽ വെക്കണം')],
 'ബാങ്ക് ചോദിക്കും\nഡിജിഫ്റ്റി നിറുത്തും', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ബാങ്കിൽ ഇറക്കുമതിയോ കയറ്റുമതിയോ നടത്താൻ ഐഇസി വേണം. 10 അക്ക കോഡ് ഡിജിഫ്റ്റിയിൽ നിന്ന് ലഭിക്കുന്നു. നിങ്ങളുടെ ബാങ്ക് ഇത് ചോദിക്കുമോ?',
 cap_en='Banks require a 10-digit IEC code from DGFT for import or export transactions. It is mandatory for customs and banking processes. Does your bank ask for this?',
 cap_mg='Bank-il irakkumathiyo kattu matheyo nadathaan IEC vendam. 10 akka code DGFT-il ninnu labikkunnu. Ningare bank illu thodikkumo?')

duo('ied230', 'first_import', 'A', 'home', 'പേഴ്സണൽ ഉപയോഗം മാത്രം', [('A', 'wide', 'അരുണേ, മേയ്യിൽ പോയ് പകുതി ഷാർട്ട് വാങ്ങി. കസ്റ്റംസ് ചോദിച്ചോ'), ('V', 'V', 'സ്നേഹേ, ഇല്ല. എനിക്ക് ഐഇസി വേണ്ടായിരുന്നു'), ('A', 'A', 'പേഴ്സണൽ ഉപയോഗത്തിന് മാത്രമുള്ള ഇറക്കുമതിയ്ക്ക് ഐഇസി വേണ്ട'), ('V', 'wide', 'ബിസിനസ്സ് വരുമ്പോഴേ കോഡ് വേണം')],
 'കസ്റ്റംസ് ചോദിക്കില്ല\nബിസിനസ്സിലേക്ക് മാത്രം', topics.CTAS['iec'][0], theme='new',
 cap_ml='പേഴ്സണൽ ഉപയോഗത്തിനുള്ള ഇറക്കുമതിക്ക് ഐഇസി വേണ്ട. ബിസിനസ്സ് ഉദ്ദേശ്യത്തിനുള്ള ഇറക്കുമതിയ്ക്കാണ് ഈ കോഡ് വേണ്ടത്. നിങ്ങൾക്ക് ഇത് വേണോ?',
 cap_en='Personal use imports do not require an IEC. This code is only needed for business purposes. Do you need it for your business?',
 cap_mg='Personal upayogathinulli irakkumathi-kku IEC vendam. Business uddeshyathinullu irakkumathiyaan ee code vendum. Nilakkkil illu venom?')

duo('ied232', 'handicraft_export', 'A', 'rooftop', 'നോർവേയിലേക്ക് 300 കപ്പ്', [('A', 'wide', 'ശ്യാമേ, ചിരട്ട കൊണ്ടുള്ള കപ്പ് വിദേശത്ത് കൊടുക്കുന്നു. ബാങ്ക് നോട്ടീസ് അയച്ചു'), ('V', 'V', 'ആര്യേ, എന്തുകൊണ്ട്? ഐഇസി എടുത്തില്ലേ'), ('A', 'A', 'ബില്ലിംഗ് ഡേറ്റിന് ഐഇസി കൈയിൽ ഉണ്ടായിരിക്കണം'), ('V', 'wide', 'അല്ലെങ്കിൽ ബെനിഫിറ്റ് കിട്ടില്ല')],
 'ബില്ലിംഗ് നാളേക്ക്\nകോഡ് കൈയിൽ', topics.CTAS['iec'][1], theme='crm',
 cap_ml='സേവന കയറ്റുമതിക്ക് ഐഇസി വേണമെങ്കിൽ, ബില്ലിംഗ് ചെയ്യുന്ന ദിവസം കോഡ് കൈയിൽ ഉണ്ടായിരിക്കണം. ലാഭ വരുമാനത്തിന് ഇത് അത്യാവശ്യം. നിങ്ങൾ ബില്ലിംഗ് ചെയ്യുമ്പോൾ കോഡ് ഉണ്ടോ?',
 cap_en='For service exports, the IEC must be active on the date of billing. It is essential to claim benefits. Do you have the code when you bill?',
 cap_mg='Service export-kku IEC verumenkil, billing cheyyunnna divasam code kaiyil undayirikkanam. Labha varumathinillu athishesham. Ningle billing cheyyumbol code undo?')

duo('ied233', 'importer', 'A', 'metro', 'ഏപ്രിൽ മുതൽ ജൂൺ വരെ', [('A', 'wide', 'കിരണേ, ഐഇസി എടുത്തു. ഇനി എന്തും ചെയ്യാൻ വേണ്ട'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല. ആർത്ത് ഡിആക്ടിവേറ്റ് ആവുന്നു'), ('A', 'A', 'ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഓൺലൈൻ അപ്ഡേറ്റ് ചെയ്യണം'), ('V', 'wide', 'അല്ലെങ്കിൽ കോഡ് മരിച്ചുപോകും')],
 'വർഷവും ഒരിക്കൽ\nഓൺലൈൻ അപ്ഡേറ്റ്', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഐഇസി നിലകൊണ്ടിരിക്കാൻ ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഓൺലൈൻ അപ്ഡേറ്റ് ചെയ്യണം. അല്ലെങ്കിൽ കോഡ് ഡിആക്ടിവേറ്റ് ആകും. നിങ്ങൾക്ക് ഓർമ്മയുണ്ടോ?',
 cap_en='To keep IEC active, update it online between April and June. Otherwise, the code gets deactivated. Do you remember to update?',
 cap_mg='IEC nilakondirikkanaan April muthal June ware online update cheyyanam. Allengil code deactivate aakum. Nillingkil ormayundo?')

duo('ied234', 'service_export', 'A', 'gym', 'സേവന കയറ്റുമതിക്ക് IEC?', [('A', 'wide', 'ജസ്റ്റിനേ, സോഫ്റ്റ്വെയർ വിദേശത്തിനായി എഴുതുന്നു. IEC വേണോ'), ('V', 'V', 'റിയാ, നേരിട്ട് സേവനത്തിന് മാത്രം എടുത്താൽ മതി'), ('A', 'A', 'എഫ്ടിപി 2023 പ്രകാരം, ബെനിഫിറ്റ് വേണമെങ്കിൽ കോഡ് വേണം'), ('V', 'wide', 'ബില്ലിംഗ് നാളെ മുതൽ കോഡ് വേണം')],
 'ബെനിഫിറ്റ് വേണം\nകോഡ് വേണം', topics.CTAS['iec'][1], theme='faq',
 cap_ml='സേവന കയറ്റുമതിക്ക് ഐഇസി വേണമെങ്കിൽ, എഫ്ടിപി 2023 പ്രകാരം ബെനിഫിറ്റ് വേണ്ടിയാണ്. ബില്ലിംഗ് ചെയ്യുന്ന ദിവസം കോഡ് ഉണ്ടായിരിക്കണം. നിങ്ങൾക്ക് ഇത് വേണോ?',
 cap_en='IEC is needed for service exports only if you want benefits under FTP 2023. The code must be active on billing date. Do you need this benefit?',
 cap_mg='Service export-kku IEC verumenkil, FTP 2023 prakarap benefit verundanayyaanu. Billing cheyyunnna divasam code undayirikkanam. Nilakkkil illu venom?')

# sui: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud214', 'tech_founder', 'A', 'office', 'ടേൺഓവർ ലിമിറ്റ് മാറി\nഅറിയാമോ? \n200 കോടി', [('A', 'wide', 'രാഹുലേ, 2026 ഫെബ്രുവരി 4 മുതൽ DPIIT-ന്റെ ടേൺഓവർ ലിമിറ്റ് 200 കോടിയായി ഉയർത്തി.'), ('V', 'V', 'നേഹ, എന്റെ കമ്പനി 150 കോടി ചെയ്യുന്നു. ഇപ്പോൾ എന്ത്?'), ('A', 'A', 'ഏതു വർഷവും 200 കോടിയധികം ടേൺഓവർ ഇല്ലാതെ വേണം.'), ('V', 'wide', '10 വർഷത്തിനുള്ളിൽ ഈ ലിമിറ്റ് ക്രോസ് ചെയ്തില്ലെങ്കിൽ DPIIT നിലനിൽക്കും.')],
 '200 കോടി കടന്നാൽ\nDPIIT നഷ്ടം', topics.CTAS['sui'][1], theme='new',
 cap_ml='DPIIT-ന്റെ ടേൺഓവർ ലിമിറ്റ് ഇപ്പോൾ 200 കോടിയാണ്. ഏതു വർഷവും ഇത് കടന്നാൽ അംഗീകാരം നഷ്ടപ്പെടും. നിങ്ങളുടെ ടേൺഓവർ എത്ര?',
 cap_en='DPIIT turnover limit is now 200 Cr. If crossed in any year, recognition is lost. What is your turnover?',
 cap_mg='DPIIT-nte turnover limit ipole 200 Cr. Ethu varshamum ithu karanal angikaram nashtappetum. Your turnover entha?')

duo('ud215', 'student_founder', 'B', 'classroom', 'അച്ഛൻ പറഞ്ഞത്\nപ്രൈവറ്റ് ലിമിറ്റഡാക്കി\nഎടുക്കുന്നി', [('A', 'wide', 'ആദർശേ, അച്ഛൻ പറഞ്ഞത് പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയാക്കി എടുക്കണമെന്ന്. എനിക്ക് LLP മതിയാണെന്ന് തോന്നുന്നു.'), ('V', 'V', 'നിമ്മീ, എന്തുകൊണ്ട് LLP മതിയാണെന്ന് വിശദീകരിക്കൂ.'), ('A', 'A', 'LLP-ക്കും DPIIT കിട്ടും. പക്ഷേ ഡബിൾ ടാക്സേഷൻ ഇല്ല. സാമ്പത്തികം ലാഭം.'), ('V', 'wide', 'അച്ഛന്റെ ശീലം ശരിയാ. പക്ഷേ നിങ്ങളുടെ സ്കെയിലിംഗ് പ്ലാനിനനുസരിച്ച് തിരഞ്ഞെടുക്കൂ.')],
 'അച്ഛൻ ശരിയാ\nനിങ്ങൾ ശരിയാ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP: എന്ത് തിരഞ്ഞെടുക്കണം? DPIIT-ന് രണ്ടിനും അർഹതയുണ്ട്. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ എന്ത്?',
 cap_en='Pvt Ltd vs LLP: Which to choose? Both are eligible for DPIIT. What is your business plan?',
 cap_mg='Private limited ane LLP: entha thinthekukkam? DPIIT-ku rendinum arthatu. Your business plan entha?')

duo('ud216', 'investor_ready', 'A', 'rooftop', 'DPIIT കിട്ടി\nടാക്സ് ഓഫ്? \nഇല്ല', [('A', 'wide', 'ശ്യാമേ, DPIIT കിട്ടിയാൽ ടാക്സ് ഓഫ് ഓട്ടോമാറ്റിക്കായി വരുമെന്ന് കരുതുന്നവർ ഉണ്ട്.'), ('V', 'V', 'ആര്യേ, അത് ശരിയല്ല. എന്താണ് ശരി?'), ('A', 'A', 'ടാക്സ് ഹോളിഡേ തനിയെ അപേക്ഷിക്കണം. ടാക്സ് ട്രീറ്റ്മെന്റ് ഭിന്നമാണ്.'), ('V', 'wide', 'DPIIT കിട്ടിയാൽ ടാക്സ് ഹോളിഡേ തനിയെ അപേക്ഷിക്കണം.')],
 'DPIIT ≠ ടാക്സ് ഓഫ്\nതനിയെ അപേക്ഷ', topics.CTAS['sui'][1], theme='faq',
 cap_ml='DPIIT കിട്ടിയാൽ ടാക്സ് ഓഫ് ഓട്ടോമാറ്റിക്കല്ല. ടാക്സ് ഹോളിഡേ തനിയെ അപേക്ഷിക്കണം. നിങ്ങൾ അറിഞ്ഞിരുന്നോ?',
 cap_en='DPIIT does not give automatic tax holiday. You must apply separately. Did you know?',
 cap_mg='DPIIT kityal tax off automaticalla. Tax holiday thanye appeshikkam. Njiyari nnirunna?')

duo('ud217', 'grant_seeker', 'B', 'beach', 'സർക്കാർ ടെൻഡർ\nDPIIT ഇല്ലാതെ\nപിടിക്കാൻ കഴിയില്ല', [('A', 'wide', 'നിഖിലേ, സർക്കാർ ടെൻഡറുകൾക്ക് DPIIT അംഗീകാരം വേണമെന്ന് പലരും അറിയില്ല.'), ('V', 'V', 'ദിവ്യേ, അത് വേണോ? ഏതൊക്കെ ടെൻഡറുകൾക്ക്?'), ('A', 'A', 'മിക്ക സെൻട്രൽ, സ്റ്റേറ്റ് സ്കീമുകൾക്കും ടെൻഡറുകൾക്കും DPIIT അംഗീകാരം വേണം.'), ('V', 'wide', 'DPIIT കിട്ടിയാൽ സർക്കാർ ടെൻഡറുകളിൽ മത്സരിക്കാൻ എളുപ്പമാകും.')],
 'DPIIT കിട്ടിയാൽ\nടെൻഡർ എളുപ്പം', topics.CTAS['sui'][1], theme='new',
 cap_ml='DPIIT അംഗീകാരം വേണമെങ്കിൽ സർക്കാർ ടെൻഡറുകളിൽ മത്സരിക്കാൻ എളുപ്പമാകും. നിങ്ങൾ ടെൻഡറുകളിൽ താൽപര്യമുണ്ടോ?',
 cap_en='DPIIT recognition helps you compete in government tenders. Are you interested in tenders?',
 cap_mg='DPIIT angikaram venam engel varshamum government tenders-il mathirikkaan eluppam. You interested in tenders?')

duo('ud218', 'traditional_innovator', 'A', 'home', 'അമ്മാവൻ പറഞ്ഞത്\nDPIIT ചെയ്യൂ\nഎന്ന്', [('A', 'wide', 'അരുണേ, അമ്മാവൻ പറഞ്ഞത് DPIIT ചെയ്യാമെന്ന്. എനിക്ക് എന്ത് ചെയ്യണം?'), ('V', 'V', 'സ്നേഹേ, അമ്മാവൻ ശരിയിൽ പറഞ്ഞു. DPIIT-ന് എന്തെല്ലാം വേണം?'), ('A', 'A', 'പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP, 10 വർഷത്തിൽ കിടന്ന്, ടേൺഓവർ 200 കോടിയധികം ഇല്ല.'), ('V', 'wide', 'അമ്മാവൻ പറഞ്ഞത് ശരിയാ. DPIIT-ന് കമ്പനി അല്ലെങ്കിൽ LLP വേണം.')],
 'അമ്മാവൻ ശരിയാ\nDPIIT ചെയ്യൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='അമ്മാവൻ പറഞ്ഞത് ശരിയാ. DPIIT-ന് കമ്പനി അല്ലെങ്കിൽ LLP വേണം. നിങ്ങൾക്ക് DPIIT വേണോ?',
 cap_en='Uncle was right. DPIIT needs Pvt Ltd or LLP. Do you want DPIIT?',
 cap_mg='Ammaan parannathu sariya. DPIIT-ku company ane LLP venum. You want DPIIT?')

duo('ut219', 'tech_founder', 'B', 'gym', '3 കാര്യം:\nDPIIT-ന്\nഅറിഞ്ഞിരിക്കണം', [('A', 'wide', 'ജസ്റ്റിനേ, DPIIT-ന് 3 കാര്യം അറിഞ്ഞിരിക്കണം. ഒന്ന്: കമ്പനി അല്ലെങ്കിൽ LLP.'), ('V', 'V', 'റിയാ, രണ്ട് എന്താണ്?'), ('A', 'A', 'രണ്ട്: 10 വർഷത്തിൽ കിടന്ന്. മൂന്ന്: ടേൺഓവർ 200 കോടിയധികം ഇല്ല.'), ('V', 'wide', 'ഈ 3 കാര്യം പാലിച്ചാൽ DPIIT അപേക്ഷിക്കാം.')],
 'ഈ 3 കാര്യം പാലിക്കൂ\nDPIIT-ന്', topics.CTAS['sui'][0], theme='tip',
 cap_ml='DPIIT-ന് 3 കാര്യം: 1) കമ്പനി/LLP, 2) 10 വർഷത്തിൽ കിടന്ന്, 3) ടേൺഓവർ 200 കോടിയധികം ഇല്ല. നിങ്ങൾക്ക് DPIIT വേണോ?',
 cap_en='3 things for DPIIT: 1) Pvt Ltd/LLP, 2) Under 10 years, 3) Turnover < 200 Cr. Do you want DPIIT?',
 cap_mg='3 things for DPIIT: 1) Pvt Ltd/LLP, 2) Under 10 years, 3) Turnover < 200 Cr. You want DPIIT?')


# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd221', 'nri_investor', 'B', 'rooftop', 'വിദേശത്തു നിന്ന് പണം അയക്കുമ്പോൾ\nFC-GPR റിപ്പോർട്ട് ചെയ്യണം.', [('A', 'wide', 'ശ്യാമേ, ഗൾഫിൽ നിന്നുള്ള കസിൻ സ്റ്റാർട്ടപ്പിലേക്ക് പണം അയച്ചു.'), ('V', 'V', 'ആര്യേ, ഇനി റിസർവ് ബാങ്കിലേക്ക് എന്തെങ്കിലും ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഓഹരികൾ നൽകി മുപ്പത് ദിവസത്തിനകം FC-GPR റിപ്പോർട്ട് ചെയ്യണം.'), ('V', 'wide', 'മതിയായ മൂല്യനിർണ്ണയ റിപ്പോർട്ടും ഇതിനായി ആവശ്യമാണ്.')],
 'വിദേശ നിക്ഷേപങ്ങൾക്ക്\nകൃത്യമായ രേഖകൾ വേണം', topics.CTAS['inv'][1], theme='new',
 cap_ml='വിദേശത്തു നിന്നുള്ള നിക്ഷേപങ്ങൾക്ക് ആർബിഐ നിയമങ്ങൾ പാലിക്കണം. FC-GPR റിപ്പോർട്ട് കൃത്യസമയത്ത് സമർപ്പിക്കുക.',
 cap_en='Foreign investments require RBI compliance. Submit the FC-GPR report on time.',
 cap_mg='Videshathu ninnulla nkshepangalkku RBI niyamangal paalikanam. FC-GPR report kruthyasamyathu samarpikkuka.')

duo('vt223', 'cofounder_split', 'B', 'classroom', '3 കാര്യം: ഷെയർഹോൾഡേഴ്സ് കരാറും\nആർട്ടിക്കിൾസും തമ്മിൽ.', [('A', 'wide', 'ആദർശേ, കരാറിൽ എഴുതിയ കാര്യങ്ങൾ കമ്പനിയെ ബാധിക്കുമോ?'), ('V', 'V', 'നിമ്മീ, ഷെയർഹോൾഡേഴ്സ് കരാറിലെ കാര്യങ്ങൾ ആർട്ടിക്കിൾസിൽ എഴുതണം.'), ('A', 'A', 'എങ്കിൽ മാത്രമേ നിയമപരമായി കമ്പനിയെ പൂർണ്ണമായി ബാധിക്കൂ.'), ('V', 'wide', 'രേഖകളിലെ വ്യക്തത ഭാവിയിലെ പ്രശ്നങ്ങൾ ഒഴിവാക്കും.')],
 'കരാറിലെ നിബന്ധനകൾ\nആർട്ടിക്കിൾസിൽ ഉൾപ്പെടുത്തുക', topics.CTAS['inv'][0], theme='tip',
 cap_ml='കരാറിലെ പ്രധാനപ്പെട്ട അവകാശങ്ങൾ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ ഉൾപ്പെടുത്താൻ ശ്രദ്ധിക്കുക.',
 cap_en='Ensure important rights from the agreement are included in the Articles of Association.',
 cap_mg='Karaarile pradhanappetta avakaashangal Articles of Association-il ulppaduthtാൻ shraddikkuka.')

duo('vd224', 'founder_raising', 'B', 'metro', 'ടേം ഷീറ്റിലെ വ്യവസ്ഥകൾ പൂർണ്ണമായി\nബാധകമാണോ?', [('A', 'wide', 'കിരണേ, ഇൻവെസ്റ്ററുമായി ടേം ഷീറ്റിൽ ഒപ്പിട്ടു കഴിഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, ഇതിലെ എല്ലാ കാര്യങ്ങളും തുടക്കം മുതൽ കർശനമാണോ?'), ('A', 'A', 'ഇത് മിക്കവാറും ബാധകമല്ലാത്ത കരാറാണ്, എങ്കിലും ചിലത് ബാധകമാകും.'), ('V', 'wide', 'രഹസ്യസ്വഭാവവും എക്സ്ക്ലൂസീവിറ്റിയും ഒപ്പിട്ട ഉടൻ ബാധകമാണ്.')],
 'ടേം ഷീറ്റ് വ്യവസ്ഥകൾ\nശ്രദ്ധിച്ച് വായിക്കുക', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ടേം ഷീറ്റ് ഒപ്പിടുമ്പോൾ രഹസ്യസ്വഭാവവും മറ്റ് നിബന്ധനകളും ശ്രദ്ധിക്കുക. പൂർണ്ണ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Pay attention to confidentiality terms when signing a term sheet. Comment below for details.',
 cap_mg='Term sheet oppidumbol rahasyaswabhavavum matra nibandhanakalum shraddikkuka. Poorna vivarangalkku thazhe comment cheyyoo.')

duo('vd225', 'family_money', 'B', 'hospital', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ നാട്ടിൽ\nനിന്ന് പണം വാങ്ങുമ്പോൾ.', [('A', 'wide', 'ജോസഫേ, ബിസിനസ്സ് വളർത്താൻ നാട്ടിലുള്ള ബന്ധുവിന്റെ സഹായം തേടി.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് സുഹൃത്തുക്കൾക്കും കുടുംബത്തിനും അയച്ചു കൊടുക്കാമോ?'), ('A', 'A', 'ബിസിനസ്സ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.'), ('V', 'wide', 'ശരിയായ രീതിയിൽ രേഖകൾ ഉണ്ടാക്കാൻ ഇത് സഹായിക്കും.')],
 'ബിസിനസ്സ് തുടങ്ങുന്ന\nചങ്ങാതിക്ക് അയച്ചു കൊടുക്കൂ', topics.CTAS['inv'][0], theme='crm',
 cap_ml='ബിസിനസ്സ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വിവരം ഷെയർ ചെയ്തു നൽകൂ.',
 cap_en='Share this information with your friends who are preparing to start a business.',
 cap_mg='Business thudangാൻ thayyaaredunna ningalude kootukaarkku ee vivaram share cheythu nalkoo.')

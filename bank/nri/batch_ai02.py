# nri: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd105', 'nri_investing', 'B', 'home', 'കസിൻ ഗൾഫിൽ നിന്ന്\nപൈസ ഇട്ടു;\nഷെയർ കൊടുത്തു!', [('A', 'wide', 'അരുണേ, കസിൻ ബിസിനസ്സിൽ പൈസ ഇട്ടു, പകരമായി പത്ത് ശതമാനം ഷെയർ കൊടുത്തു.'), ('V', 'V', 'സ്നേഹേ, ബാങ്ക് വഴി ഫോം FC-GPR ഫയൽ ചെയ്തോ?'), ('A', 'A', 'അതെന്താണ്? ഞങ്ങൾ വെറുതെ ഷെയർ ട്രാൻസ്ഫർ ചെയ്തതാണ്.'), ('V', 'wide', 'പ്രവാസികൾക്ക് ഷെയർ നൽകുമ്പോൾ 30 ദിവസത്തിനുള്ളിൽ അത് ചെയ്തിരിക്കണം.')],
 'NRI ഷെയർ നൽകുമ്പോൾ\nFEMA നിയമങ്ങൾ പാലിക്കണം', topics.CTAS['nri'][0], theme='faq',
 cap_ml='ഒരു വിദേശ മലയാളിക്ക് കമ്പനിയിൽ ഷെയർ നൽകുമ്പോൾ FC-GPR എന്ന ഫോം ബാങ്ക് വഴി ഫയൽ ചെയ്യണം. ഇത് 30 ദിവസത്തിനുള്ളിൽ ചെയ്തിരിക്കണം. നിങ്ങൾ ഇത് ശ്രദ്ധിച്ചിരുന്നോ?',
 cap_en='When issuing shares to an NRI, filing Form FC-GPR via your bank is mandatory within 30 days. FEMA compliance is crucial for foreign investments. Have you filed yours?',
 cap_mg='NRI share issue cheyyumbol FC-GPR form bank vazhi file cheyyanam. 30 days time limit undu. Have you filed yours?')

duo('pvd109', 'gulf_returnee', 'A', 'beach', 'ഗൾഫിൽ നിന്ന് വന്ന്\nതുടങ്ങിയ കട;\nസബ്സിഡി കിട്ടിയില്ല!', [('A', 'wide', 'നിഖിലേ, ഞാൻ കട തുടങ്ങിയിട്ട് മാസങ്ങളായി, സബ്സിഡി ഒന്നും വന്നില്ല.'), ('V', 'V', 'ദിവ്യേ, ലോൺ തിരിച്ചടവ് മുടക്കം കൂടാതെ ചെയ്യുന്നുണ്ടോ?'), ('A', 'A', 'ഇടയ്ക്ക് രണ്ട് മാസം മുടങ്ങിയിരുന്നു, അത് കുഴപ്പമാണോ?'), ('V', 'wide', 'അതെ, കൃത്യമായി തിരിച്ചടച്ചാൽ മാത്രമേ പലിശ സബ്സിഡി ലഭിക്കൂ.')],
 'തിരിച്ചടവ് മുടങ്ങിയാൽ\nപലിശ സബ്സിഡി നഷ്ടപ്പെടും', topics.CTAS['nri'][1], theme='crm',
 cap_ml='NORKA NDPREM സ്കീമിൽ കൃത്യമായി ലോൺ തിരിച്ചടയ്ക്കുന്നവർക്ക് മാത്രമാണ് 3 ശതമാനം പലിശ സബ്സിഡി ലഭിക്കുന്നത്. തിരിച്ചടവ് മുടങ്ങിയാൽ ഈ ആനുകൂല്യം പോകുമെന്ന് ഓർക്കുക. ഗൾഫിൽ നിന്ന് വന്ന ഈ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Interest subsidy of 3% in NORKA NDPREM is only for those who repay on time. Missing installments will lead to losing this benefit. Send this to a friend who returned from the Gulf.',
 cap_mg='NORKA NDPREM interest subsidy kittan loan repayment krithyamayirikkanam. Send this to a friend who returned from the Gulf.')

duo('pvt110', 'returnee_loan', 'B', 'library', '3 കാര്യം: PMEGP\nലോൺ എടുക്കാൻ\nശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'അനൂപേ, പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് മാത്രമേ ഈ ലോൺ കിട്ടൂ.'), ('V', 'V', 'ഗ്രീഷ്മേ, പഴയ ബിസിനസ് മാറ്റം വരുത്തി എടുക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഇല്ല, പുതിയ യൂണിറ്റുകൾക്ക് മാത്രമാണ് ഇതിൽ സബ്സിഡി ഉള്ളത്.'), ('V', 'wide', 'അതുപോലെ എട്ടാം ക്ലാസ് പാസായിരിക്കണം എന്ന നിയമവും ഉണ്ട്.')],
 'പുതിയ യൂണിറ്റുകൾക്ക്\nമാത്രമാണ് സബ്സിഡി അർഹത', topics.CTAS['nri'][0], theme='tip',
 cap_ml='PMEGP സ്കീമിൽ അപേക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. നിലവിലുള്ള ബിസിനസ്സുകൾക്ക് ഇത് കിട്ടില്ല. നിങ്ങളുടെ പ്രോജക്ട് കോസ്റ്റ് അനുസരിച്ച് വിദ്യാഭ്യാസ യോഗ്യതയും നിർബന്ധമാണ്. ഈ കാര്യങ്ങൾ അറിയാമായിരുന്നോ?',
 cap_en='PMEGP is only for new units, not existing ones. Depending on the project cost, minimum education like passing 8th standard is required. Did you know these points?',
 cap_mg='PMEGP puthiya unitsinu mathrame kittu. Project cost anusarichu education qualification nirbandhamanu. Did you know these points?')

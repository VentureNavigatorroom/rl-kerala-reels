# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd079', 'family_money', 'B', 'home', 'കൂട്ടുകാരുടെ പണവും\nഒരു നിക്ഷേപമാണ്.', [('A', 'wide', 'അരുണേ, സുഹൃത്തുക്കളുടെ പണം കടമായി വാങ്ങാമോ?'), ('V', 'V', 'സ്നേഹേ, അത് നിക്ഷേപമായി കണക്കാക്കാം.'), ('A', 'A', 'ഷെയറുകളും കരാറുകളും ആവശ്യമാണ്.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ പാലിക്കണം.')],
 'വ്യക്തത വേണം\nബന്ധങ്ങൾ സുരക്ഷിതം.', topics.CTAS['inv'][0], theme='faq',
 cap_ml='സുഹൃത്തുക്കളിൽ നിന്നും കുടുംബത്തിൽ നിന്നും പണം വാങ്ങിയാലും അത് നിക്ഷേപമാണ്. സാധാരണ നിക്ഷേപം പോലെ തന്നെ കരാറുകളും രേഖകളും ആവശ്യമാണ്. സൗഹൃദം പോലെ ബിസിനസ്സും വ്യക്തമായി സൂക്ഷിക്കൂ.',
 cap_en='Money from friends and family is still an investment. Shares, agreements and filings are needed the same way. Keep your business dealings clear.',
 cap_mg='Friends and family-il ninnu panam vangiyal athum nishedham aanu. Sharesum agreementum ivideyum venam. Clear aayi karyangal cheyyu.')

duo('vd080', 'cofounder_split', 'B', 'metro', 'ഷെയർഹോൾഡേഴ്സ് കരാർ\nമാത്രം പോരാ.', [('A', 'wide', 'കിരണേ, കരാർ ഒപ്പിട്ടാൽ കമ്പനിക്ക് ബാധകമാണോ?'), ('V', 'V', 'അഞ്ജലീ, ആർട്ടിക്കിൾസിൽ എഴുതണം.'), ('A', 'A', 'അപ്പോൾ മാത്രമേ കമ്പനിയെ ബാധിക്കൂ.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി ഭേദഗതി ചെയ്യണം.')],
 'രേഖകൾ കൃത്യം\nതർക്കങ്ങൾ ഒഴിവാക്കാം.', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ഷെയർഹോൾഡേഴ്സ് കരാറിലെ അവകാശങ്ങൾ കമ്പനിയെ ബാധിക്കണമെങ്കിൽ അത് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ ഉൾപ്പെടുത്തണം. അതിനായി ആർട്ടിക്കിൾസ് ഭേദഗതി ചെയ്യേണ്ടതുണ്ട്. നിങ്ങളുടെ കരാറുകൾ കമ്പനി രേഖകളിൽ ഉണ്ടോ?',
 cap_en='Shareholders agreement rights bind the company only if written into the Articles of Association. You must amend the AoA. Are your terms properly updated?',
 cap_mg='SHA rights company-kku baadakam aakanam enkil AoA-yil ezhuthanam. Articles of Association amend cheyyuka theerumanam aanu. Ningal ithu cheythitundo?')

duo('vd081', 'founder_raising', 'A', 'office', 'പണം അക്കൗണ്ടിൽ വന്നു;\nഅടുത്തത് എന്ത്?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപം വന്ന ഉടനെ ഉപയോഗിക്കാമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, പാസ്-ത്രീ ഫയൽ ചെയ്യണം.'), ('A', 'A', 'അതിന് മുമ്പ് പണം തൊടരുത്.'), ('V', 'wide', 'കൃത്യസമയത്ത് രേഖകൾ നൽകുക.')],
 'നിയമപരമായ ക്രമം\nപിഴകൾ ഒഴിവാക്കാം.', topics.CTAS['inv'][1], theme='new',
 cap_ml='നിക്ഷേപത്തിന്റെ പണം അക്കൗണ്ടിൽ വന്നാൽ അപ്പോൾ തന്നെ അത് ഉപയോഗിക്കാൻ പാടില്ല. പാസ്-ത്രീ ഫയൽ ചെയ്ത ശേഷമേ പണം ഉപയോഗിക്കാവൂ. നിക്ഷേപ തുക സ്വീകരിക്കുമ്പോൾ ഈ നിയമം ഓർക്കുക.',
 cap_en='Money cannot be used until PAS-3 is filed. You must allot within sixty days and file returns on time. Do you know the exact timeline for filings?',
 cap_mg='Panaum account-il vannu udane use cheyyan patilla. PAS-3 file cheyyunnathu vare aa panam edukkan padilla. Rules strict aayirikkum.')

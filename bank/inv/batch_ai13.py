# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd114', 'family_money', 'A', 'home', 'വീട്ടുകാരുടെ പണം വാങ്ങിയാൽ\nഅങ്ങനെ തന്നെ വെക്കാമോ?', [('A', 'wide', 'അരുണേ, അച്ഛൻ തന്ന പണം കൊണ്ട് ബിസിനസ് തുടങ്ങി, പേപ്പറുകൾ ഒന്നും വേണോ?'), ('V', 'V', 'സ്നേഹേ, പിന്നില്ലാതെ, വീട്ടുകാരുടെ പണവും നിക്ഷേപം തന്നെയാണ്.'), ('A', 'A', 'അതായത് ഷെയറും കരാറും വേണമെന്നാണോ?'), ('V', 'wide', 'തീർച്ചയായും, നിയമപരമായി തന്നെ മുന്നോട്ട് പോകണം.')],
 'കുടുംബത്തിന്റെ പണവും\nകരാറിലൂടെ നൽകുക', topics.CTAS['inv'][0], theme='crm',
 cap_ml='സുഹൃത്തുക്കളുടെയും കുടുംബത്തിന്റെയും പണം വാങ്ങുമ്പോൾ പോലും കൃത്യമായ കരാറും ഷെയറും നൽകണം. ഇതുപോലെയുള്ള കാര്യങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Money from friends and family is still an investment requiring proper agreements. Do you follow this?',
 cap_mg='Friendsteyum familydethum panam vangumbolum krithyamaaya kararum shareum nalkanam. Ithu poleyulla kaaryangal sradhikkaarundo?')

duo('vt115', 'angel', 'A', 'library', '3 കാര്യം:\nടേം ഷീറ്റിൽ എന്തൊക്കെ ബാധകം?', [('A', 'wide', 'അനൂപേ, ടേം ഷീറ്റിൽ ഒപ്പിട്ടു, ഇനി പൂർണ്ണമായും നിയമം ബാധകമാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ഇതിലെ മിക്ക വ്യവസ്ഥകളും നോൺ-ബൈൻഡിങ് ആണ്.'), ('A', 'A', 'പിന്നെ എന്തൊക്കെയാണ് കർശനമായി പാലിക്കേണ്ടത്?'), ('V', 'wide', 'രഹസ്യസ്വഭാവവും എക്സ്ക്ലൂസീവിറ്റിയും തുടക്കം മുതലേ ബാധകമാണ്.')],
 'ടേം ഷീറ്റിലെ നിയമങ്ങൾ\nശ്രദ്ധിച്ച് വായിക്കുക', topics.CTAS['inv'][1], theme='tip',
 cap_ml='ടേം ഷീറ്റിലെ എല്ലാ കാര്യങ്ങളും ഒപ്പുവെച്ച ഉടൻ ബാധകമാകണമെന്നില്ല. നിക്ഷേപവുമായി ബന്ധപ്പെട്ട സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Not all clauses in a term sheet are legally binding from day one. Ask your investment doubts.',
 cap_mg='Term sheetile ella karyangalum oppu vecha udan badhakamakanamenilla. Nishedhathumayi bandhapetta sanchayangal chodikkuk.')

duo('vd116', 'cofounder_split', 'B', 'metro', 'ഷെയർഹോൾഡേഴ്സ് കരാർ ഒപ്പിട്ടു.\nപക്ഷേ കമ്പനി പാലിക്കില്ല!', [('A', 'wide', 'കിരണേ, ഞങ്ങൾ തമ്മിൽ SHA ഒപ്പിട്ടു, പിന്നെ എന്താ പ്രശ്നം?'), ('V', 'V', 'അഞ്ജലീ, ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ എഴുതിയാൽ മാത്രമേ കമ്പനിക്ക് ബാധകമാകൂ.'), ('A', 'A', 'അപ്പോൾ കരാർ മാത്രം പോരെന്നാണോ?'), ('V', 'wide', 'തീർച്ചയായും, ആർട്ടിക്കിൾസ് കൂടി ഭേദഗതി ചെയ്യണം.')],
 'കരാർ മാത്രം പോരാ\nആർട്ടിക്കിൾസിൽ മാറ്റം വേണം', topics.CTAS['inv'][0], theme='crm',
 cap_ml='ഷെയർഹോൾഡേഴ്സ് കരാറിലെ കാര്യങ്ങൾ കമ്പനിയെ ബാധിക്കണമെങ്കിൽ ആർട്ടിക്കിൾസിൽ ഉൾപ്പെടുത്തണം. ഈ നിയമം അറിയാമായിരുന്നോ?',
 cap_en='SHA rights bind the company only if written into the Articles of Association. Did you know this rule?',
 cap_mg='Shareholders kararrILE karyangal companye badhikkanamenkil Articlesil ulppaduthanam. Ee niyamam ariyaamayirunno?')

duo('vd117', 'founder_raising', 'A', 'classroom', 'പണം അക്കൗണ്ടിൽ വന്നു.\nപിന്നീട് എന്ത് ചെയ്യണം?', [('A', 'wide', 'ആദർശേ, ഇൻവെസ്റ്ററുടെ പണം ബാങ്കിൽ എത്തി, അടുത്ത പടി എന്താണ്?'), ('V', 'V', 'നിമ്മീ, അറുപത് ദിവസത്തിനകം ഷെയർ അലോട്ട് ചെയ്യണം.'), ('A', 'A', 'പണം അതുവരെ എടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'ഇല്ല, പാസ്-ത്രീ ഫയൽ ചെയ്യുന്നതുവരെ ആ തുക ഉപയോഗിക്കാൻ പാടില്ല.')],
 'പാസ്-ത്രീ ഫയൽ ചെയ്യാതെ\nപണം ഉപയോഗിക്കരുത്', topics.CTAS['inv'][1], theme='faq',
 cap_ml='നിക്ഷേപമായി ലഭിച്ച പണം PAS-3 ഫയൽ ചെയ്യുന്നതുവരെ ഉപയോഗിക്കാൻ പാടില്ല. ഇതുപോലെ നിയമങ്ങൾ പാലിക്കുന്നുണ്ടോ?',
 cap_en='Funds received cannot be used until PAS-3 is filed. Are you following all compliance rules?',
 cap_mg='Nishedhamaayi labhicha panam PAS-3 file cheyyunathu vare upayogikkaan paadilla. Ithu pole niyamangal palikkunundo?')

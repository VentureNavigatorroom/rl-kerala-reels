# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd202', 'home_baker', 'A', 'home', '1.5 കോടി വരെ ടേൺഓവർ\nFSSAI രജിസ്ട്രേഷൻ മതിയോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർക്ക് സംശയം.'), ('V', 'V', 'സ്നേഹേ, പഴയ പരിധി മാറിയോ?'), ('A', 'A', 'ഇപ്പോൾ 1.5 കോടി വരെ രജിസ്ട്രേഷൻ മതി.'), ('V', 'wide', 'വർഷംതോറും റിന്യൂവൽ ചെയ്യേണ്ടതില്ല.')],
 'പുതിയ നിയമത്തിൽ\nരജിസ്ട്രേഷൻ എളുപ്പമാണ്', topics.CTAS['fssai'][0], theme='new',
 cap_ml='വീട്ടിൽ നിന്ന് ബിസിനസ് ചെയ്യുന്നവർക്ക് FSSAI രജിസ്ട്രേഷൻ പരിധി മാറിയത് എങ്ങനെയെന്ന് അറിയാമോ? ഈ റീൽ ഷെയർ ചെയ്യൂ.',
 cap_en='Did you know the turnover limit for basic FSSAI registration has changed? Watch this to understand the current rules.',
 cap_mg='Home baker-ku FSSAI limit enna ariyamo? Ingane check cheyyu.')

duo('fsd203', 'spice_exporter', 'A', 'library', 'കയറ്റുമതി ചെയ്യാൻ\nഏത് FSSAI ലൈസൻസ് വേണം?', [('A', 'wide', 'അനൂപേ, കയറ്റുമതി ബിസിനസ് തുടങ്ങാൻ നോക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഏത് തരം ലൈസൻസ് എടുക്കണം?'), ('A', 'A', 'ഇംപോർട്ടർമാർക്ക് എപ്പോഴും സെൻട്രൽ ലൈസൻസ് വേണം.'), ('V', 'wide', 'ഫോസ്കോസ് പോർട്ടലിൽ കാറ്റഗറി പരിശോധിക്കുക.')],
 'ഇംപോർട്ടർമാർക്ക്\nസെൻട്രൽ ലൈസൻസ് നിർബന്ധം', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷ്യ ഉൽപ്പന്നങ്ങൾ കയറ്റുമതി ചെയ്യുമ്പോൾ ആവശ്യമായ FSSAI ലൈസൻസിനെക്കുറിച്ച് അറിയേണ്ട കാര്യങ്ങൾ.',
 cap_en='Planning to export food products? Here is how to figure out the right FSSAI license category for your business.',
 cap_mg='Export cheyyan ethu FSSAI license venam? FoSCoS-ൽ nokku.')

duo('fsd204', 'cafe_owner', 'B', 'rooftop', 'FSSAI നമ്പർ ഇല്ലാതെ\nപാക്കറ്റ് ഫുഡ് വിറ്റാൽ?', [('A', 'wide', 'ശ്യാമേ, പാക്കറ്റുകളിൽ FSSAI നമ്പർ കാണുന്നില്ല.'), ('V', 'V', 'ആര്യേ, ഇത് വലിയ പ്രശ്നമാണോ?'), ('A', 'A', '14 ഡിജിറ്റ് നമ്പർ നിർബന്ധമായും പ്രിന്റ് ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ വലിയ തടവും പിഴയും വരാം.')],
 'പാക്കറ്റിൽ നമ്പർ\nനിർബന്ധമായും വേണം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ FSSAI നമ്പർ നൽകേണ്ടതിന്റെ പ്രാധാന്യത്തെക്കുറിച്ചുള്ള പ്രധാന വിവരങ്ങൾ.',
 cap_en='Selling packaged food items without a proper FSSAI number? Read this important compliance rule.',
 cap_mg='Packet food-ൽ FSSAI number illengil enna sambhavikkum? Nokku.')

duo('fsd205', 'packaged_food', 'B', 'classroom', 'ഏപ്രിൽ 2026 മുതൽ\nFSSAI ലൈസൻസ് പുതുക്കൽ വേണ്ടേ?', [('A', 'wide', 'ആദർശേ, പുതിയ ഭേദഗതി വന്നതിന് ശേഷം സംശയങ്ങൾ ഏറെ.'), ('V', 'V', 'നിമ്മീ, എല്ലാ ലൈസൻസിനും ഇത് ബാധകമാണോ?'), ('A', 'A', 'പുതിയ ലൈസൻസുകൾക്ക് പെർപെച്വൽ വാലിഡിറ്റിയാണ്.'), ('V', 'wide', 'എന്നാൽ പഴയ ലൈസൻസുകാർ കാലാവധി പരിശോധിക്കണം.')],
 'വാർഷിക ഫീസ്\nതുടർന്നും അടയ്ക്കണം', topics.CTAS['fssai'][1], theme='new',
 cap_ml='FSSAI ലൈസൻസ് പുതുക്കുന്നതുമായി ബന്ധപ്പെട്ട പുതിയ നിയമങ്ങളെക്കുറിച്ച് അറിയാൻ ഈ വീഡിയോ കാണൂ.',
 cap_en='Confused about the new FSSAI validity rules introduced recently? Here is a simple breakdown for business owners.',
 cap_mg='FSSAI license renewal marumo? Puthiya rules engane ariyamo?')

duo('fsd206', 'cloud_kitchen', 'A', 'metro', 'ബിസിനസ് അഡ്രസ് മാറിയാൽ\nFSSAI നമ്പർ മാറുമോ?', [('A', 'wide', 'കിരണേ, സ്ഥലം മാറിയപ്പോൾ ലൈസൻസ് മാറ്റണം.'), ('V', 'V', 'അഞ്ജലീ, പുതിയ നമ്പർ എടുക്കേണ്ടി വരുമോ?'), ('A', 'A', 'അഡ്രസ് മാറ്റിയാലും പഴയ നമ്പർ തന്നെ നിലനിൽക്കും.'), ('V', 'wide', 'മോഡിഫിക്കേഷൻ അപേക്ഷ നൽകിയാൽ മതി.')],
 'അഡ്രസ് മാറ്റിയാലും\nനമ്പർ മാറില്ല', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='സ്ഥാപനത്തിന്റെ മേൽവിലാസം മാറ്റുമ്പോൾ FSSAI ലൈസൻസിൽ ചെയ്യേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Changing your business location? Here is what happens to your existing FSSAI registration number.',
 cap_mg='Address mariyal FSSAI number marumo? Modification engane cheyyu.')

duo('fst207', 'home_baker', 'B', 'home', '3 കാര്യം: FSSAI ലൈസൻസിൽ\nശ്രദ്ധിക്കേണ്ട പ്രധാന നിയമങ്ങൾ', [('A', 'wide', 'അരുണേ, ലൈസൻസ് എടുക്കുമ്പോൾ പലരും വരുത്തുന്ന തെറ്റുകൾ.'), ('V', 'V', 'സ്നേഹേ, ഇത് ബിസിനസിനെ ബാധിക്കുമോ?'), ('A', 'A', 'ഫോസ്കോസ് പോർട്ടൽ വഴി കൃത്യമായി കാറ്റഗറി തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'ലേബലുകളിൽ വിവരങ്ങൾ വ്യക്തമായി നൽകുക.')],
 'ശരിയായ രീതിയിൽ\nഅപേക്ഷ സമർപ്പിക്കുക', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='FSSAI രജിസ്ട്രേഷനും ലൈസൻസിനും അപേക്ഷിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='3 essential things to keep in mind while applying for your FSSAI registration or license online.',
 cap_mg='3 karyangal: FSSAI license edukkumbol ariyendathu enthellam?')


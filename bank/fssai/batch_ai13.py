# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd084', 'spice_exporter', 'A', 'library', 'പുതിയ നിയമം. ലൈസൻസ് കാലാവധി മാറിയോ?', [('A', 'wide', 'അനൂപേ, പുതിയ ലൈസൻസുകൾക്ക് മാറ്റമുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്ങനെയാണ്?'), ('A', 'A', 'ഇനി പുതുക്കൽ വേണ്ട.'), ('V', 'wide', 'റദ്ദാക്കുന്നത് വരെ കാലാവധിയുണ്ട്.')],
 'പുതിയ ലൈസൻസുകൾക്ക്\nകാലാവധി തീരുത്തില്ല.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='പുതിയതായി എടുക്കുന്ന ലൈസൻസുകൾക്ക് ഇനി പുതുക്കൽ ആവശ്യമില്ല. കൃത്യമായി നിയമങ്ങൾ അറിയുക. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='New licenses issued now do not need periodic renewal. Know the rules clearly. Ask your questions.',
 cap_mg='Puthiyayi edukkunna licensukalku ini puthukkal avashyamyilla. Niyamangal manassilakkuka.')

duo('fsd086', 'cafe_owner', 'B', 'metro', 'ടേൺഓവർ കൂടി. ലൈസൻസ് മാറ്റേണ്ടതുണ്ടോ?', [('A', 'wide', 'കിരണേ, വരുമാനം ഒന്നര കോടി കവിഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, ഇപ്പോൾ എന്ത് വേണം?'), ('A', 'A', 'സ്റ്റേറ്റ് ലൈസൻസിലേക്ക് മാറണം.'), ('V', 'wide', 'ഫൊസ്കോസ് പോർട്ടൽ വഴി ചെയ്യാം.')],
 'വരുമാനത്തിന് അനുസരിച്ച്\nലൈസൻസ് മാറ്റുക.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ബിസിനസ് വളരുമ്പോൾ ലൈസൻസും മാറ്റി നൽകേണ്ടതുണ്ട്. നിങ്ങളുടെ ടേൺഓവർ പരിശോധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='As your business grows, upgrade your license category based on turnover. Check your limits. Comment FOOD for details.',
 cap_mg='Business valarumbol license category maattendi varum. Ningalude turnover parishodhikkuka.')

duo('fst087', 'home_baker', 'A', 'home', '3 കാര്യം: കേക്ക് ബിസിനസ് തുടങ്ങാൻ.', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, രജിസ്ട്രേഷൻ വേണോ?'), ('A', 'A', 'ഒന്നര കോടി വരെ രജിസ്ട്രേഷൻ മതി.'), ('V', 'wide', 'കൃത്യമായ നമ്പർ ലേബലിൽ വേണം.')],
 'ചെറുകിട ബിസിനസിനും\nരജിസ്ട്രേഷൻ വേണം.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='വീട്ടിലിരുന്ന് കേക്ക് ഉണ്ടാക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ലൈസൻസിനെക്കുറിച്ചുള്ള സംശയങ്ങൾ തീർക്കൂ.',
 cap_en='Important things home bakers should know about food registration. Clear your doubts.',
 cap_mg='Veettilirunnu cake undakkunnavar arinjirikkenda karyangal. Sangshayangal pariharikku.')

duo('fsd088', 'cloud_kitchen', 'B', 'classroom', 'വരുമാനം കുറഞ്ഞു. പഴയ ലൈസൻസ് മതിയോ?', [('A', 'wide', 'ആദർശേ, കച്ചവടം കുറഞ്ഞ് താഴേക്ക് വന്നു.'), ('V', 'V', 'നിമ്മീ, ഇപ്പോൾ ലൈസൻസ് മാറ്റാമോ?'), ('A', 'A', 'താഴ്ന്ന വിഭാഗത്തിലേക്ക് മാറാം.'), ('V', 'wide', 'സർക്കാർ പോർട്ടലിൽ ചെയ്യാം.')],
 'അർഹതപ്പെട്ട വിഭാഗത്തിലേക്ക്\nമാറ്റം വരുത്താം.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ബിസിനസ് ടേൺഓവർ മാറുമ്പോൾ അനുയോജ്യമായ വിഭാഗത്തിലേക്ക് മാറാൻ സാധിക്കും. പുതിയ മാറ്റങ്ങൾ അറിയുക. കൂടുതൽ അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='You can move to a lower category if your turnover drops. Know the updates. Comment FOOD for details.',
 cap_mg='Turnover kuranjal thazhnna vibhagathilekku maaravunnatheyanu. Puthiya mattangal ariyan FOOD ennnu comment cheyyu.')

duo('fsd089', 'spice_exporter', 'B', 'beach', 'കയറ്റുമതിക്ക് ഏത് ലൈസൻസ് വേണം?', [('A', 'wide', 'നിഖിലേ, സുഗന്ധവ്യഞ്ജനങ്ങൾ പുറത്തേക്ക് അയക്കുന്നു.'), ('V', 'V', 'ദിവ്യേ, ഏത് ലൈസൻസ് എടുക്കണം?'), ('A', 'A', 'ഇറക്കുമതി കയറ്റുമതിക്ക് സെൻട്രൽ വേണം.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഇത് നോക്കുക.')],
 'കയറ്റുമതിക്ക് സെൻട്രൽ\nലൈസൻസ് നിർബന്ധം.', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='കയറ്റുമതി ബിസിനസ് നടത്തുമ്പോൾ ഏത് തരം ലൈസൻസ് വേണമെന്ന് വ്യക്തമായി മനസ്സിലാക്കുക. സുരക്ഷിതമായി ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകൂ.',
 cap_en='Understand which license category is needed when you do export business. Run your business safely.',
 cap_mg='Kayattamathi business nadathumbol ethu tharam license venamennu manassilakkuka.')

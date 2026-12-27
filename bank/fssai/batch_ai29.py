# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd166', 'cloud_kitchen', 'B', 'office', 'കിച്ചൺ മാറ്റിയാൽ\nFSSAI നമ്പർ\nമാറുമോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ സ്ഥലത്തേക്ക് കിച്ചൺ മാറ്റുകയാണ്.'), ('V', 'V', 'നേഹ, ലൈസൻസ് നമ്പർ വീണ്ടും എടുക്കണോ?'), ('A', 'A', 'അഡ്രസ് മാറ്റിയാലും പഴയ നമ്പർ തന്നെ നിലനിൽക്കും.'), ('V', 'wide', 'ഫോഷ്കോസ് പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്താൽ മതി.')],
 'അഡ്രസ് മാറ്റം\nപോർട്ടലിൽ അറിയിക്കുക', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='കിച്ചൺ വേറൊരു സ്ഥലത്തേക്ക് മാറ്റുമ്പോൾ നമ്പർ മാറ്റേണ്ടതുണ്ടോ? പുതിയ സ്ഥലത്തേക്ക് മാറുമ്പോൾ പഴയ നമ്പർ തന്നെ ഉപയോഗിക്കാം. ഫോഷ്കോസ് പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്താൽ മതി.',
 cap_en='Shifting your kitchen to a new location? You can keep the same FSSAI number by updating the address on the FoSCoS portal.',
 cap_mg='Kitchen marumbol FSSAI number marumo? Address change cheythalum old number thanne use cheyyam.')

duo('fsd167', 'packaged_food', 'B', 'library', 'പാക്കറ്റ് ഫുഡിൽ\n14 ഡിജിറ്റ് നമ്പർ\nഇല്ലെങ്കിൽ?', [('A', 'wide', 'അനൂപേ, പാക്കറ്റ് ഫുഡ് വിൽക്കാൻ വെച്ചിട്ടുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ലബലിൽ എന്ത് നമ്പർ വേണം?'), ('A', 'A', '14 ഡിജിറ്റ് FSSAI നമ്പർ നിർബന്ധമായും പ്രിന്റ് ചെയ്യണം.'), ('V', 'wide', 'അില്ലെങ്കിൽ വലിയ തുക പിഴ വരാം.')],
 'പാക്കറ്റിൽ നമ്പർ\nഉറപ്പായും ചേർക്കുക', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ലേബലിൽ 14 ഡിജിറ്റ് FSSAI നമ്പർ നിർബന്ധമായും ഉണ്ടാകണം.',
 cap_en='Selling packaged food items? Make sure to print the 14-digit FSSAI number clearly on the product label.',
 cap_mg='Packaged food vilkkumbol 14 digit FSSAI number labelil undakanam. Illengil penalty varam.')

duo('fsd168', 'spice_exporter', 'B', 'rooftop', 'ഇറക്കുമതിക്കാർക്ക്\nഎല്ലാക്കാലത്തും\nഎന്ത് ലൈസൻസ്?', [('A', 'wide', 'ശ്യാമേ, പുതിയ കയറ്റുമതി ബിസിനസ് തുടങ്ങുകയാണ്.'), ('V', 'V', 'ആര്യേ, ഏത് ലൈസൻസ് എടുക്കണം?'), ('A', 'A', 'ഇറക്കുമതി ചെയ്യുന്നവർക്ക് സെൻട്രൽ ലൈസൻസ് വേണം.'), ('V', 'wide', 'ടേൺഓവർ എത്രയായാലും ഇത് ബാധകമാണ്.')],
 'ഇറക്കുമതിക്കാർക്ക്\nസെൻട്രൽ ലൈസൻസ്', topics.CTAS['fssai'][0], theme='new',
 cap_ml='ഇറക്കുമതി ബിസിനസ് ചെയ്യുന്നവർക്ക് ലൈസൻസ് ഏത് വേണം? ടേൺഓവർ നോക്കാതെ സെൻട്രൽ ലൈസൻസ് എടുക്കേണ്ടിവരും.',
 cap_en='Importers need a central FSSAI licence regardless of their annual turnover amount.',
 cap_mg='Import cheyyunnavar turnover nokkathe central licence edukkanam.')

duo('fsd169', 'home_baker', 'A', 'home', 'വീട്ടിൽ കേക്ക്\nവിൽക്കുന്നവർക്ക്\nഏത് ലൈസൻസ്?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ലൈസൻസ് വേണോ?'), ('A', 'A', 'ഒന്നര കോടി വരെ ടേൺഓവർ ഉള്ളവർക്ക് രജിസ്ട്രേഷൻ മതി.'), ('V', 'wide', 'ഇത് ഹോം ബേക്കർമാർക്കും ബാധകമാണ്.')],
 'ചെറിയ സംരംഭകർക്ക്\nരജിസ്ട്രേഷൻ മതി', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='വീട്ടിൽ നിന്ന് കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർക്ക് ലൈസൻസ് വേണമോ? ഒന്നര കോടി വരെ ടേൺഓവർ ഉള്ളവർക്ക് അടിസ്ഥാന രജിസ്ട്രേഷൻ എടുത്താൽ മതി.',
 cap_en='Home bakers with a turnover up to 1.5 crore rupees only need a basic FSSAI registration.',
 cap_mg='Veetil cake undakki vilkkunnavarkku turnover 1.5 crore vare undengil basic registration mathi.')

duo('fsd170', 'packaged_food', 'B', 'classroom', 'വെള്ളത്തിന്റെ ഗുണനിലവാരം\nഎങ്ങനെ പരിശോധിക്കണം?', [('A', 'wide', 'ആദർശേ, ഭക്ഷണത്തിൽ ഉപയോഗിക്കുന്ന വെള്ളം പരിശോധിക്കണം.'), ('V', 'V', 'നിമ്മീ, എത്ര തവണ പരിശോധിക്കണം?'), ('A', 'A', 'സാമഗ്രിയായി ഉപയോഗിക്കുന്ന വെള്ളം വർഷത്തിലൊരിക്കൽ പരിശോധിക്കണം.'), ('V', 'wide', 'മുൻസിപ്പൽ സപ്ലൈ ആണെങ്കിൽ ബിൽ സൂക്ഷിച്ചാൽ മതി.')],
 'വെള്ളത്തിന്റെ പരിശോധന\nവർഷത്തിലൊരിക്കൽ ചെയ്യുക', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഭക്ഷണത്തിൽ ഉപയോഗിക്കുന്ന വെള്ളത്തിന്റെ പരിശോധന എങ്ങനെയാണ്? വർഷത്തിലൊരിക്കൽ പരിശോധന നടത്തണം അല്ലെങ്കിൽ മുൻസിപ്പൽ ബിൽ സൂക്ഷിക്കണം.',
 cap_en='Water used as an ingredient must be tested yearly, or municipal bills can be kept as proof.',
 cap_mg='Vellam yearil orikkal test cheyyanam, illengil municipal bill sookshichal mathi.')

duo('fst171', 'cloud_kitchen', 'A', 'hospital', '3 കാര്യം:\nക്ലൗഡ് കിച്ചൺ\nലൈസൻസ് നിയമങ്ങൾ', [('A', 'wide', 'ജോസഫേ, ക്ലൗഡ് കിച്ചൺ തുടങ്ങാൻ പ്ലാനുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ യൂണിറ്റിനും ലൈസൻസ് വേണോ?'), ('A', 'A', 'ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'ഒരു കെട്ടിടത്തിൽ ഒന്നിൽ കൂടുതൽ ലൈസൻസ് അനുവദിക്കില്ല.')],
 'ഓരോ യൂണിറ്റിനും\nപ്രത്യേകം ലൈസൻസ്', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ക്ലൗഡ് കിച്ചൺ തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.',
 cap_en='Cloud kitchens need separate licences for each unit, and no premises can hold more than one licence.',
 cap_mg='Cloud kitchen thudangumbol oro unitinum separate licence or registration edukkanam.')

desk('fsk004', 'cloud_kitchen', 'A', 'പുതിയ കിച്ചണിന്\nലൈസൻസ് വേണോ?', [('W', 'wide', 'ഞാൻ പുതിയൊരു കിച്ചൺ കൂടി തുടങ്ങുന്നു, പഴയ FSSAI ലൈസൻസ് മതിയോ?'), ('K', 'react:shock', 'ഇല്ല. ഓരോ പുതിയ യൂണിറ്റിനും അല്ലെങ്കിൽ കെട്ടിടത്തിനും പ്രത്യേകം ലൈസൻസ് വേണം.'), ('W', 'close', 'അപ്പോൾ നേഹ രണ്ടാമത്തെ യൂണിറ്റ് തുടങ്ങിയപ്പോൾ എന്ത് ചെയ്തു?'), ('K', 'panel:office', 'അവൾ ഓരോ പ്രിമിസസിനും പുതിയ ലൈസൻസുകൾ എടുത്തു.'), ('K', 'panel:tick', 'ഒരു പ്രിമിസസിന് ഒരു ലൈസൻസ് എന്ന നിയമമാണ് ഇവിടെ ബാധകമാകുന്നത്.'), ('W', 'think:laptop', 'ലൈസൻസിൽ പുതിയ ഉൽപ്പന്നങ്ങൾ ചേർക്കാൻ എന്ത് ചെയ്യണം?'), ('K', 'panel:docs', 'ഫോർകോസ് പോർട്ടൽ വഴി മോഡിഫിക്കേഷൻ അപേക്ഷ നൽകി ഇത് ചേർക്കാം.'), ('K', 'wide', 'പുതിയ ഉൽപ്പന്നങ്ങൾ നിർമ്മിക്കും മുൻപ് ലൈസൻസിൽ ഇത് എൻഡോർസ് ചെയ്യണം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ വലിയ കുഴപ്പമാകുമായിരുന്നല്ലോ.'), ('K', 'wide', 'ഓരോ യൂണിറ്റിന്റെയും അനുമതികൾ കൃത്യമായി പാലിക്കുന്നത് ബിസിനസിന് നല്ലതാണ്.'), ('W', 'close', 'ഞാൻ ഉടൻ തന്നെ പുതിയ യൂണിറ്റിനായി അപേക്ഷിക്കാം.')],
 'ഓരോ യൂണിറ്റിനും\nവേണം ലൈസൻസ്.', topics.CTAS['fssai'][1], example='നേഹ', theme='faq', opener='shop',
 cap_ml='ഓരോ പുതിയ പ്രിമിസസിനും അല്ലെങ്കിൽ കിച്ചണിനും പ്രത്യേകം FSSAI ലൈസൻസ് ആവശ്യമാണ്. പുതിയ ഉൽപ്പന്നങ്ങൾ നിർമ്മിക്കുന്നതിന് മുൻപ് പോർട്ടൽ വഴി ലൈസൻസിൽ മോഡിഫിക്കേഷൻ വരുത്തേണ്ടതാണ്.',
 cap_en='Each separate kitchen or unit requires its own FSSAI licence. New products must be endorsed through a modification application before production.',
 cap_mg='FOOD എന്ന് കമന്റ് ചെയ്യൂ')


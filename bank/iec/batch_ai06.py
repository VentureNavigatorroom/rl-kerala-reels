# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied246', 'first_exporter', 'A', 'office', 'ആദ്യമായി കയറ്റുമതി ചെയ്യുമ്പോൾ\nIEC നമ്പർ വേണോ?', [('A', 'wide', 'രാഹുലേ, പുറത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ IEC കോഡ് നിർബന്ധമാണ്.'), ('V', 'V', 'നേഹ, ഇത് ബിസിനസ് പാനുമായി ബന്ധിപ്പിച്ച പത്ത് അക്ക നമ്പറാണ്.'), ('A', 'A', 'ഡിജിഎഫ് ടി പോർട്ടലിൽ അപേക്ഷിച്ചാൽ ഇത് ലഭ്യമാകും.'), ('V', 'wide', 'കസ്റ്റംസ് ക്ലിയറൻസിനും ബാങ്ക് ഇടപാടുകൾക്കും ഇത് വേണം.')],
 'കയറ്റുമതിക്ക്\nതുടക്കമിടാം', topics.CTAS['iec'][0], theme='faq',
 cap_ml='വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ ആഗ്രഹിക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Everything you need to know about getting your first Import Export Code for sending goods abroad.',
 cap_mg='Videshathekku sadhanangal ayakkan agrahikkunnavar arinjirikkenda karyangal. Commentsil chothikkoo.')

duo('ied247', 'importer', 'A', 'rooftop', 'ചൈനയിൽ നിന്ന് തുണികൾ\nഇറക്കുമതി ചെയ്യുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, സാധനങ്ങൾ തുറമുഖത്ത് എത്തിയപ്പോൾ കൂടുതൽ കടമ്പകൾ.'), ('V', 'V', 'ആര്യേ, IEC നമ്പർ മാത്രം പോരെ, കസ്റ്റംസ് ക്ലിയറൻസ് വേണം.'), ('A', 'A', 'എച്ച്എസ് കോഡ് നോക്കി ബാധകമായ ഡ്യൂട്ടി കണക്കാക്കണം.'), ('V', 'wide', 'ബില്ല് ഓഫ് എൻട്രി ഐസ്ഗേറ്റ് പോർട്ടലിൽ ഫയൽ ചെയ്യണം.')],
 'ശരിയായ രീതിയിൽ\nഇറക്കുമതി ചെയ്യാം', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഇറക്കുമതി ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കസ്റ്റംസ് നടപടികളെക്കുറിച്ചറിയാൻ എക്സ്പോർട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Important custom clearance steps and landed cost details when importing goods into India.',
 cap_mg='Irakkumathi cheyyumbol sraddhikkenda karyangal. Export ennu comment cheyyoo.')

duo('ied248', 'first_import', 'B', 'home', 'സ്വകാര്യ ഉപയോഗത്തിന് സാധനം\nവാങ്ങുമ്പോൾ IEC വേണോ?', [('A', 'wide', 'അരുണേ, വ്യക്തിഗത ആവശ്യങ്ങൾക്ക് വിദേശത്തുനിന്ന് സാധനങ്ങൾ വാങ്ങുന്നു.'), ('V', 'V', 'സ്നേഹേ, വ്യക്തിഗത ഉപയോഗത്തിനുള്ള ഇറക്കുമതിക്ക് ഈ കോഡ് ആവശ്യമില്ല.'), ('A', 'A', 'എന്നാൽ വാണിജ്യ ആവശ്യങ്ങൾക്ക് ഇത് കർശനമായും വേണം.'), ('V', 'wide', 'ബാങ്ക് ഇടപാടുകൾക്കും കസ്റ്റംസിനും ഈ നമ്പർ നിർബന്ധമാണ്.')],
 'നിയമങ്ങൾ\nമനസ്സിലാക്കൂ', topics.CTAS['iec'][0], theme='new',
 cap_ml='വ്യക്തിഗത ഇറക്കുമതിക്കും വാണിജ്യ ഇറക്കുമതിക്കും ഇടയിലുള്ള പ്രധാന വ്യത്യാസങ്ങൾ മനസ്സിലാക്കാം.',
 cap_en='Understanding when an Import Export Code is strictly required versus personal use.',
 cap_mg='Vyathiyasangal manassilakkuka. Sanchayangal comment cheyyoo.')

duo('ied249', 'spice_trade', 'A', 'gym', 'കുരുമുളക് കയറ്റുമതി ചെയ്യാൻ\nപാൻ കാർഡ് മതിയോ?', [('A', 'wide', 'ജസ്റ്റിനേ, സുഗന്ധവ്യഞ്ജനങ്ങൾ വിദേശത്തേക്ക് അയക്കാൻ പദ്ധതിയുണ്ട്.'), ('V', 'V', 'റിയാ, ബിസിനസ് പാൻ കാർഡുമായി ബന്ധിപ്പിച്ച കോഡ് വേണം.'), ('A', 'A', 'ഡിജിഎഫ് ടി വഴിയാണ് ഈ പത്ത് അക്ക കോഡ് നൽകുന്നത്.'), ('V', 'wide', 'ഒരു പാനിൽ ഒരു കോഡ് മാത്രമാണ് അനുവദിക്കുന്നത്.')],
 'ബിസിനസ്\nവളർത്താം', topics.CTAS['iec'][1], theme='faq',
 cap_ml='സുഗന്ധവ്യഞ്ജന കയറ്റുമതിക്ക് ആവശ്യമായ രജിസ്ട്രേഷനെക്കുറിച്ച് അറിയാൻ എക്സ്പോർട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Step by step details on linking your PAN for spice export registration.',
 cap_mg='Spices export registration kurichariyandathu. Export ennu comment cheyyoo.')

duo('iet250', 'handicraft_export', 'A', 'metro', '3 കാര്യം:\nകൈത്തറി കയറ്റുമതിയുടെ ചട്ടങ്ങൾ', [('A', 'wide', 'കിരണേ, കൈത്തറി ഉൽപ്പന്നങ്ങൾ വിദേശത്ത് വിൽക്കാൻ ആഗ്രഹിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ആദ്യം ബിസിനസ് പാൻ ഉപയോഗിച്ച് നമ്പർ എടുക്കണം.'), ('A', 'A', 'ഓരോ വർഷവും ഏപ്രിൽ ജൂൺ മാസങ്ങളിൽ ഇത് അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ നമ്പർ പ്രവർത്തനരഹിതമാകും.')],
 'കൃത്യമായി\nഅപ്ഡേറ്റ് ചെയ്യാം', topics.CTAS['iec'][0], theme='tip',
 cap_ml='കൈത്തറി കയറ്റുമതിക്കാർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന അപ്ഡേറ്റ് നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ?',
 cap_en='Three essential compliance tips for handicraft exporters regarding annual updates.',
 cap_mg='Handicraft export niyamangal. Commentsil chothikkoo.')

duo('ied251', 'service_export', 'B', 'library', 'വിദേശ ക്ലയന്റുകൾക്ക് സേവനം\nനൽകുമ്പോൾ IEC എപ്പോൾ വേണം?', [('A', 'wide', 'അനൂപേ, സോഫ്റ്റ്\u200cവെയർ സേവനങ്ങൾ വിദേശത്തേക്ക് നൽകി വരുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, വിദേശ വ്യാപാര നയപ്രകാരം ആനുകൂല്യങ്ങൾ നേടാനാണ് ഇത്.'), ('A', 'A', 'സേവനം നൽകുന്ന തീയതിയിൽ തന്നെ ഈ കോഡ് കയ്യിൽ ഉണ്ടാകണം.'), ('V', 'wide', 'ബില്ലിംഗ് നടത്തുന്നതിന് മുൻപ് തന്നെ ഇത് വാങ്ങി വെക്കണം.')],
 'സേവനങ്ങൾ\nതുടരാം', topics.CTAS['iec'][1], theme='crm',
 cap_ml='സേവന കയറ്റുമതിക്ക് എപ്പോഴാണ് കോഡ് ആവശ്യമായി വരുന്നത് എന്നറിയാൻ എക്സ്പോർട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When service exporters need to secure their code under current foreign trade policies.',
 cap_mg='Sevana export kurichu ariyan Export ennu comment cheyyoo.')

duo('ied252', 'first_exporter', 'A', 'beach', 'കയറ്റുമതി കോഡിന്റെ കാലാവധി\nഎന്ന് തീരും?', [('A', 'wide', 'നിഖിലേ, പൂജ്യത്തിൽ തുടങ്ങി പുതിയ ബിസിനസ് ആരംഭിച്ചിട്ടുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, ഈ കോഡിന് പ്രത്യേക കാലാവധി അവസാനിക്കുന്ന തീയതി ഇല്ല.'), ('A', 'A', 'എന്നാൽ എല്ലാ വർഷവും ഓൺലൈനായി ഇത് പുതുക്കണം.'), ('V', 'wide', 'ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള മാസങ്ങളിൽ ഇത് ചെയ്യണം.')],
 'സുഹൃത്തിന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['iec'][0], theme='new',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this important update rule with a friend who is planning to start exporting soon.',
 cap_mg='Puthiya business thudangunna suhruthinu ee video ayachu kodukkoo.')


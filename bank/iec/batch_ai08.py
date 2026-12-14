# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied255', 'first_exporter', 'B', 'office', 'കയറ്റുമതിക്ക് IEC മാത്രം മതിയോ?', [('A', 'wide', 'രാഹുലേ, സാധനങ്ങൾ വിദേശത്തേക്ക് അയക്കാൻ IEC വേണം.'), ('V', 'V', 'നേഹ, ഇത് പാൻ കാർഡുമായി ബന്ധിപ്പിച്ച കോഡ് അല്ലേ?'), ('A', 'A', 'അതെ, ഡയറക്ടറേറ്റ് ജനറൽ ഓഫ് ഫോറിൻ ട്രേഡ് നൽകുന്ന നമ്പർ.'), ('V', 'wide', 'കസ്റ്റംസ് ക്ലിയറൻസിന് ഇത് നിർബന്ധമാണ്.')],
 'കയറ്റുമതിക്ക് തുടക്കത്തിൽ\nIEC അത്യന്താപേക്ഷിതം.', topics.CTAS['iec'][0], theme='faq',
 cap_ml='വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യം. കസ്റ്റംസ് പരിശോധനയ്ക്ക് ഈ കോഡ് നിർബന്ധമാണ്. നിങ്ങളുടെ ബിസിനസ്സ് സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential things to know when exporting goods abroad. This code is mandatory for customs clearance. Send this to your business friends.',
 cap_mg='Videshathekku sadhanangal ayakkumbol arinjirikkenda pradhana karyam. Customs parisodhanakku ee code nirbandhamanu. Ningalude business suhruthukkalukku ithu ayachu kodukku.')

duo('ied256', 'spice_trade', 'A', 'library', 'കുരുമുളക് കയറ്റുമതിക്ക് പുതിയ കോഡ്?', [('A', 'wide', 'അനൂപേ, ഞങ്ങൾ സുഗന്ധവ്യഞ്ജനങ്ങൾ വിദേശത്തേക്ക് അയക്കാൻ നോക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഓരോ ഉൽപ്പന്നത്തിനും വെവ്വേറെ കോഡ് വേണോ?'), ('A', 'A', 'ഇല്ല, പാൻ കാർഡിന് കീഴിൽ ഒരു കോഡ് മതിയാകും.'), ('V', 'wide', 'അത് ഉപയോഗിച്ച് പല സാധനങ്ങളും കയറ്റി അയക്കാം.')],
 'ഒരു പാൻ കാർഡിന്\nഒരു കോഡ് മാത്രം.', topics.CTAS['iec'][1], theme='faq',
 cap_ml='വ്യത്യസ്ത ഉൽപ്പന്നങ്ങൾ കയറ്റുമതി ചെയ്യാൻ പ്രത്യേക കോഡുകൾ ആവശ്യമുണ്ടോ? സംശയങ്ങൾക്കുള്ള ലളിതമായ മറുപടി.',
 cap_en='Are special codes required to export different products? A simple answer to your doubts.',
 cap_mg='Vyathyastha ulppannangal kayratumathi cheyyan prathyeka kodukkal avasyamundo? Samshayangalkkulla lalithamaya marupadi.')

duo('iet257', 'service_export', 'A', 'metro', '3 കാര്യം: സർവീസ് കയറ്റുമതി', [('A', 'wide', 'കിരണേ, സോഫ്റ്റ്\u200cവെയർ സേവനങ്ങൾ വിദേശത്തേക്ക് നൽകുന്നുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് IEC നിർബന്ധമാണോ?'), ('A', 'A', 'ആനുകൂല്യങ്ങൾ നേടാനാണെങ്കിൽ സേവനം നൽകുന്ന തീയതിക്ക് മുൻപ് വേണം.'), ('V', 'wide', 'ബില്ലിംഗ് നടത്തുന്നതിന് മുൻപ് തന്നെ ഇത് എടുക്കണം.')],
 'സേവന കയറ്റുമതിക്ക്\nകൃത്യസമയത്ത് കോഡ് സ്വന്തമാക്കുക.', topics.CTAS['iec'][0], theme='tip',
 cap_ml='സർവീസ് എക്സ്പോർട്ട് ചെയ്യുന്നവർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന നിയമങ്ങൾ. വിദേശ ക്ലയന്റുകൾക്ക് ബില്ല് നൽകുന്നതിന് മുൻപ് നടപടികൾ പൂർത്തിയാക്കുക.',
 cap_en='Important rules service exporters should know. Complete procedures before billing foreign clients.',
 cap_mg='Service export cheyyunnavar arinjirikkenda pradhana niyamangal. Videsha clients-ku bill nalkunnadinu munpu nadapatikal poorthiyakkuka.')

duo('ied258', 'handicraft_export', 'B', 'hospital', 'കൈത്തറി സാധനങ്ങൾ അയക്കാൻ ആശങ്ക', [('A', 'wide', 'ജോസഫേ, വീട്ടിലിരുന്ന് ചെയ്യുന്ന ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക് വിൽക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, ഇതിന് രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'കസ്റ്റംസ് ക്ലിയറൻസിന് പാൻ അടിസ്ഥാനമാക്കിയുള്ള കോഡ് വേണം.'), ('V', 'wide', 'ബാങ്ക് ഇടപാടുകൾക്കും ഈ നമ്പർ ചോദിക്കാറുണ്ട്.')],
 'ചെറുകിട കയറ്റുമതിക്കാർക്കും\nഈ കോഡ് ആവശ്യമാണ്.', topics.CTAS['iec'][1], theme='crm',
 cap_ml='കൈത്തറി ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക് അയക്കാൻ ആഗ്രഹിക്കുന്നവർക്കായി. കയറ്റുമതി രംഗത്തേക്ക് ചുവടുവെക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='For those wishing to export handicrafts abroad. Send this to friends stepping into the export field.',
 cap_mg='Kaithari ulppannangal videshathekku ayakkan agrahikkunnavarkkayi. Kayratumathi rangathekku chuvaduvekkunna suhruthukkalukku ithu ayachukodukku.')

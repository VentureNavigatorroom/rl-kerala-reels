# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied222', 'first_exporter', 'A', 'office', 'ബിസിനസ് പാൻ കാർഡിൽ ഒരു IEC', [('A', 'wide', 'രാഹുലേ, പാൻ കാർഡിൽ ഒരെണ്ണം മാത്രമാണ് കിട്ടുക.'), ('V', 'V', 'നേഹ, രണ്ട് ബിസിനസ് ഉണ്ടെങ്കിൽ വേറെ വേണോ?'), ('A', 'A', 'പാൻ ഒന്നുറുമെങ്കിൽ ഒരെണ്ണം മതിയേ.'), ('V', 'wide', 'കയറ്റുമതിക്ക് ഈ നമ്പർ നിർബന്ധമാണ്.')],
 'പാൻ ഒന്നിന്\nഒരു കോഡ് മാത്രം', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ഒരു പാൻ കാർഡിൽ എത്ര സ്ഥാപനം നടത്തിയാലും ഒരൊറ്റ IEC മതിയാകും.',
 cap_en='You only need one IEC linked to your business PAN regardless of multiple units.',
 cap_mg='ഒരു പാൻ കാർഡിൽ എത്ര സ്ഥാപനം നടത്തിയാലും ഒരൊറ്റ IEC മതിയാകും.')

duo('ied223', 'importer', 'B', 'home', 'ഡിസംബറിൽ സാധനം വന്നു, ഡിആക്ടിവേറ്റഡ്!', [('A', 'wide', 'അരുണേ, ഇറക്കുമതി ചെയ്ത സാധനം തുറമുഖത്ത് കിടക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, നമ്പർ എന്താ പെട്ടെന്ന് ബ്ലോക്ക് ആയത്?'), ('A', 'A', 'വർഷം തോറും ഓൺലൈനിൽ അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ.'), ('V', 'wide', 'ഏപ്രിൽ മുതൽ ജൂൺ വരെയാണ് അപ്ഡേറ്റ്.')],
 'വർഷം തോറും\nഅപ്ഡേറ്റ് ചെയ്യണം', topics.CTAS['iec'][0], theme='crm',
 cap_ml='എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള സമയത്ത് അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ കോഡ് പ്രവർത്തനരഹിതമാകും.',
 cap_en='If not updated online every year between April and June, the code gets deactivated.',
 cap_mg='എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള സമയത്ത് അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ കോഡ് പ്രവർത്തനരഹിതമാകും.')

duo('ied224', 'first_import', 'B', 'library', 'കോഡ് കിട്ടി, സാധനം ഇറക്കുമതി ചെയ്തു', [('A', 'wide', 'അനൂപേ, കോഡ് എടുത്ത ഉടനെ ചൈനയിൽ നിന്ന് തുണി ഇറക്കുമതി ചെയ്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി തുറമുഖത്ത് നിന്ന് എന്ത് ചെയ്യണം?'), ('A', 'A', 'ഐസ്ഗേറ്റിൽ ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'കസ്റ്റംസ് ബ്രോക്കർ വഴിയാണ് സാധാരണ ചെയ്യാറുള്ളത്.')],
 'ഐസ്ഗേറ്റ് വഴി\nഫയൽ ചെയ്യണം', topics.CTAS['iec'][1], theme='new',
 cap_ml='ഇറക്കുമതിക്ക് ഐസ്ഗേറ്റ് പോർട്ടലിൽ ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്യേണ്ടതുണ്ട്.',
 cap_en='For imports, a Bill of Entry must be filed on the ICEGATE portal.',
 cap_mg='ഇറക്കുമതിക്ക് ഐസ്ഗേറ്റ് പോർട്ടലിൽ ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്യേണ്ടതുണ്ട്.')

duo('ied225', 'spice_trade', 'A', 'metro', 'കുരുമുളകിന് ഒരു കോഡ് വേണോ?', [('A', 'wide', 'കിരണേ, കുരുമുളക് കയറ്റി അയക്കാൻ ഒരു കോഡ്.'), ('V', 'V', 'അഞ്ജലീ, പിന്നെ കാപ്പി കയറ്റാൻ വേറെ വേണോ?'), ('A', 'A', 'രണ്ടിനും കൂടി പ്രത്യേക നമ്പറുകൾ വേണ്ടാ.'), ('V', 'wide', 'ബിസിനസ് പാനിൽ ഒരെണ്ണം മതിയാകും.')],
 'പാൻ ഒന്നിന്\nഒരൊറ്റ നമ്പർ', topics.CTAS['iec'][0], theme='faq',
 cap_ml='വ്യത്യസ്ത സാധനങ്ങൾ കയറ്റി അയക്കാൻ വേറെ വേറെ നമ്പറുകൾ ആവശ്യമില്ല.',
 cap_en='You do not need separate numbers to export different types of goods.',
 cap_mg='വ്യത്യസ്ത സാധനങ്ങൾ കയറ്റി അയക്കാൻ വേറെ വേറെ നമ്പറുകൾ ആവശ്യമില്ല.')

duo('iet228', 'first_exporter', 'B', 'home', '3 കാര്യം: കയറ്റുമതി തുടങ്ങും മുൻപ്', [('A', 'wide', 'അരുണേ, ബിസിനസ് പാനുമായി നമ്പർ ബന്ധിപ്പിച്ചിരിക്കണം.'), ('V', 'V', 'സ്നേഹേ, കസ്റ്റംസ് പരിശോധനയ്ക്ക് ഇത് കാണിക്കേണ്ടി വരും.'), ('A', 'A', 'ഓൺലൈൻ വഴി വളരെ എളുപ്പത്തിൽ ലഭിക്കും.'), ('V', 'wide', 'എല്ലാ വർഷവും ഇത് അപ്ഡേറ്റ് ചെയ്യണം.')],
 'വർഷം തോറും\nഅപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['iec'][1], theme='tip',
 cap_ml='ഇറക്കുമതിക്കും കയറ്റുമതിക്കും ഈ നമ്പർ നിർബന്ധമായും അറിഞ്ഞിരിക്കേണ്ടതാണ്.',
 cap_en='This code is essential to know for all import and export activities.',
 cap_mg='ഇറക്കുമതിക്കും കയറ്റുമതിക്കും ഈ നമ്പർ നിർബന്ധമായും അറിഞ്ഞിരിക്കേണ്ടതാണ്.')

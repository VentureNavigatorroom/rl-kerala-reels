# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('ied326', 'first_exporter', 'B', 'office', 'വർഷം തോറും IEC\nഅപ്ഡേറ്റ് ചെയ്യണമെന്നോ?', [('A', 'wide', 'രാഹുലേ, കയറ്റുമതി തുടങ്ങി 2 വർഷമായി, ഇപ്പോൾ DGFT പോർട്ടലിൽ IEC ഇൻആക്ടീവ് ആയി കാണിക്കുന്നു.'), ('V', 'V', 'നേഹ, സാധനം അയക്കാൻ കസ്റ്റംസിൽ തടസ്സപ്പെട്ടോ?'), ('A', 'A', 'ഒരു PAN-ൽ ഒരു IEC ആണ് ഉള്ളത്, പക്ഷേ എല്ലാ വർഷവും ഏപ്രിൽ-ജൂൺ മാസങ്ങളിൽ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'IEC എല്ലാ വർഷവും\nഅപ്ഡേറ്റ് ചെയ്യണം', topics.CTAS['iec'][0], theme='faq',
 cap_ml='കയറ്റുമതി ബിസിനസ് ചെയ്യുന്നവർ Import Export Code (IEC) എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള മാസങ്ങളിൽ അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്. അല്ലാത്തപക്ഷം നിങ്ങളുടെ കോഡ് ഡിആക്റ്റിവേറ്റ് ആകാൻ സാധ്യതയുണ്ട്. കയറ്റുമതി സംശയങ്ങൾക്ക് ഇൻബോക്സ് ചെയ്യൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ബോക്സിൽ വ്യക്തമാക്കാമോ?',
 cap_en='Import Export Code (IEC) must be updated annually between April and June on the DGFT portal. Failure to do so can deactivate your code. Got questions about export documentation? What compliance doubts do you have right now?',
 cap_mg='Kayattamathi business cheyyunnavar IEC ella varshamum April muthal June vare ullal maasangalil update cheyyanam. Doubts ullavar comment cheyyoo. Ningalkk eth compliance-il aanu samayam vendath?')

duo('ied327', 'importer', 'B', 'rooftop', 'ചൈനയിൽ നിന്ന് കവർ\nഇറക്കുമതി ചെയ്യുമ്പോൾ ജാഗ്രത!', [('A', 'wide', 'ശ്യാമേ, മൊബൈൽ കവർ ചൈനയിൽ നിന്ന് കൊണ്ടുവരാൻ IEC എടുത്തു, പക്ഷേ കസ്റ്റംസിൽ അധിക ഡ്യൂട്ടി വന്നു.'), ('V', 'V', 'ആര്യേ, പെട്ടെന്ന് നികുതി തുക കൂടിയത് എങ്ങനെയെന്ന് മനസ്സിലായില്ലേ?'), ('A', 'A', '2026 ഡിസംബർ മുതൽ ചില മൊബൈൽ കവറുകൾക്ക് 5 വർഷത്തേക്ക് ആന്റി ഡംപിങ് ഡ്യൂട്ടി നിലവിലുണ്ട്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['iec'][1], theme='new',
 cap_ml='ചൈനയിൽ നിന്ന് ചില വസ്തുക്കൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ ആന്റി ഡംപിങ് ഡ്യൂട്ടി നൽകേണ്ടി വന്നേക്കാം. മൊബൈൽ കവറുകൾ ഇറക്കുമതി ചെയ്യുന്നതിന് മുൻപ് ശരിയായ നികുതി വ്യവസ്ഥകൾ മനസ്സിലാക്കുക. ഇമ്പോർട്ട് ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന ഗൾഫിലുള്ള സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Importing mobile covers from China may attract anti-dumping duties depending on official notifications. Always verify landed costs before placing orders. Send this reel to a friend planning an import business.',
 cap_mg='China-yil ninnu mobile covers import cheyyumbol anti-dumping duty varam. Trade thudangan agrahikkunna Gulf-il ulla suhruthin ee reel ayachu kodukkoo.')

duo('ied329', 'service_export', 'B', 'library', 'സോഫ്റ്റ്\u200cവെയർ എക്സ്പോർട്ടിന്\nIEC ആവശ്യമുണ്ടോ?', [('A', 'wide', 'അനൂപേ, സർവീസ് വിദേശത്തേക്ക് കൊടുക്കാൻ IEC വേണമോ എന്നറിയാതെ ബില്ലിംഗ് തടസ്സപ്പെട്ടു.'), ('V', 'V', 'ഗ്രീഷ്മേ, സോഫ്റ്റ്\u200cവെയർ അയക്കാൻ IEC നിർബന്ധമാണോ?'), ('A', 'A', 'FTP 2023 അനുസരിച്ച് ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ സർവീസ് കൊടുക്കുന്ന തീയതിയിൽ IEC ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വിദേശ ബില്ലിംഗിന് മുൻപ്\nIEC എടുക്കൂ', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഫോറിൻ ട്രേഡ് പോളിസി ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ സർവീസ് എക്സ്പോർട്ട് ചെയ്യുന്നവർക്ക് സേവനം നൽകുന്ന തീയതിയിൽ തന്നെ IEC ഉണ്ടായിരിക്കണം. ക്ലയന്റുകൾക്ക് ബിൽ ചെയ്യുന്നതിന് മുൻപ് ആവശ്യമായ രജിസ്ട്രേഷനുകൾ പൂർത്തിയാക്കുക. സഹായത്തിന് ചാറ്റ് ചെയ്യൂ. നിങ്ങളും ഇത് നേരിട്ടിട്ടുണ്ടോ?',
 cap_en='Under Foreign Trade Policy 2023, service exporters must hold an active IEC on the date the service is rendered to claim applicable policy benefits. Reach out to get your documentation ready. Have you faced issues with foreign billing?',
 cap_mg='Service export cheyyunnavarkk Foreign Trade Policy benefits kittan invoice thiyathiyil IEC venam. Samshayam ullavar message cheyyoo. Ningalkk ith direct anubhavam ullathano?')

duo('iet331', 'first_exporter', 'A', 'classroom', '3 കാര്യം:\nIEC എടുക്കുമ്പോൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'ആദർശേ, വിദേശത്തേക്ക് ഉൽപ്പന്നം അയക്കാൻ IEC എടുക്കുമ്പോൾ പലരും ചില കാര്യങ്ങൾ അപ്ഡേറ്റ് ചെയ്യാറില്ല.'), ('V', 'V', 'നിമ്മീ, എന്തൊക്കെ കാര്യങ്ങളിലാണ് തെറ്റ് വരുന്നത്?'), ('A', 'A', 'PAN അധിഷ്ഠിതമായ കോഡാണ് IEC, എല്ലാ വർഷവും അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ റദ്ദാകും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കോഡ് എടുത്തു കഴിഞ്ഞാലും\nഅപ്ഡേറ്റ് ചെയ്യൂ', topics.CTAS['iec'][0], theme='tip',
 cap_ml='കയറ്റുമതി ആരംഭിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. 1. IEC നിങ്ങളുടെ ബിസിനസ് PAN-മായി ബന്ധിപ്പിച്ചതാണ്. 2. വർഷത്തിലൊരിക്കൽ അപ്ഡേറ്റ് ചെയ്യണം. 3. സർവീസ് വിദേശത്തേക്ക് നൽകുന്നവർക്കും ആനുകൂല്യങ്ങൾക്ക് കോഡ് വേണം. കൂടുതൽ വിവരങ്ങൾക്ക് ബന്ധപ്പെടൂ. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential tips for getting your IEC: Linked to PAN, mandatory annual online update between April and June, and required for service exports claiming FTP benefits. Comment your doubts below for our next reel.',
 cap_mg='IEC edukkoombol dhyanikkenda 3 karyangal. PAN linked aanu, yearly update venam, service export-inum aavashyamanu. Ningalude doubt comment cheyyoo.')

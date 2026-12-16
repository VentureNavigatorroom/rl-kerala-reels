# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied286', 'first_exporter', 'A', 'office', 'IEC രജിസ്ട്രേഷൻ ബിസിനസിന്\nഒരു വട്ടം മതിയോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ IEC രജിസ്ട്രേഷൻ ഓരോ വർഷവും പുതുക്കണോ?'), ('V', 'V', 'നേഹ, ഇല്ല, ലൈസൻസിന് കാലാവധി ഇല്ല.'), ('A', 'A', 'പക്ഷേ ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഓൺലൈനായി അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ അത് ഡിആക്ടിവേറ്റ് ആകും.')],
 'കാലാവധി ഇല്ലെങ്കിലും\nവർഷവും അപ്ഡേറ്റ് ചെയ്യണം', topics.CTAS['iec'][1], theme='faq',
 cap_ml='ഇമ്പോർട്ട് എക്സ്പോർട്ട് കോഡിന് കാലാവധി ഉണ്ടാകാറില്ല. എന്നാൽ എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള മാസങ്ങളിൽ ഇത് ഓൺലൈനായി അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്. അപ്ഡേറ്റ് ചെയ്യാതിരുന്നാൽ കോഡ് ഡിആക്ടിവേറ്റ് ആകാൻ സാധ്യതയുണ്ട്. താങ്കൾ കയറ്റുമതി തുടങ്ങാൻ ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='Import Export Code does not expire. However, it must be updated online every year between April and June to remain active. Deactivation happens if you skip it. Are you planning to start exporting?',
 cap_mg='Import Export Code-n kaalavadhi undakaarilla. Ennaal ella varshavum April muthal June vare ulla maasangalil ithu online-ayi update cheyyendathund. Update cheyyaathirunnaal code deactivate aakan saadhyatha und. Thaangal kayattumathi thudangan aagrahikkunnundo?')

duo('ied287', 'importer', 'A', 'home', 'ചൈന തുണി ഇറക്കുമതി:\nകസ്റ്റംസ് നികുതി അറിയാതെ പണി കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, ചൈനയിൽ നിന്ന് തുണി കൊണ്ടുവരാൻ IEC മാത്രം മതിയോ?'), ('V', 'V', 'സ്നേഹേ, പോരാ, വരാൻ പോകുന്ന ചിലവുകൾ മുൻകൂട്ടി കണക്കാക്കണം.'), ('A', 'A', 'കസ്റ്റംസ് ഡ്യൂട്ടിയും സുരക്ഷാ സർചാർജും IGST യും വരും.'), ('V', 'wide', 'ശരിയായ HS കോഡ് വച്ച് ലാന്റഡ് കോസ്റ്റ് മുൻകൂട്ടി കാണണം.')],
 'IEC മാത്രം പോരാ\nനികുതി മുൻകൂട്ടി കാണണം', topics.CTAS['iec'][0], theme='crm',
 cap_ml='വിദേശത്ത് നിന്ന് സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ കോഡ് മാത്രം പോരാ. കസ്റ്റംസ് ഡ്യൂട്ടി, സുരക്ഷാ സർചാർജ്, IGST എന്നിവ ചേർത്തുള്ള മൊത്തം തുക മുൻകൂട്ടി കണക്കാക്കണം. ചില തുണിത്തരങ്ങൾക്ക് പ്രത്യേക നിബന്ധനകളും ഉണ്ടാകാം. വിദേശത്ത് നിന്ന് സാധനങ്ങൾ വരുത്താൻ പദ്ധതിയുണ്ടോ?',
 cap_en='Getting an IEC is just the first step for imports. You must calculate the total landed cost including basic duty, surcharge, and IGST beforehand. Certain fabrics also attract additional safety charges. Are you planning an import business?',
 cap_mg='Videshathu ninnu saadhanangal irakkumathi cheyyumpol code maathram pora. Customs duty, surcharge, IGST enniva cherthulla motham thuka munkootti kanakkaakkanam. Chilathukalkku prathyeka nibhanthanakalum undaakaam. Videshathu ninnu saadhanangal varuthan paddhathiyundo?')

duo('ied288', 'first_import', 'A', 'rooftop', 'പോർട്ടിൽ എത്തിയ സാധനങ്ങൾക്ക്\nഫൈൻ ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ശ്യാമേ, കപ്പൽ പോർട്ടിൽ എത്തുന്നതിന് മുൻപ് ബിൽ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ആര്യേ, അതെ, എത്തിച്ചേരുന്നതിന് മുൻപേ പോർട്ടലിൽ നൽകാറുണ്ട്.'), ('A', 'A', 'വൈകിയാൽ പോർട്ടിൽ ദിവസേന അധിക വാടക നൽകേണ്ടി വരും.'), ('V', 'wide', 'മുൻകൂട്ടി രേഖകൾ തയ്യാറാക്കി കസ്റ്റംസ് തടസ്സം ഒഴിവാക്കാം.')],
 'ഷിപ്പ്മെന്റ് എത്തും മുൻപ്\nരേഖകൾ തയ്യാറാക്കാം', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഇറക്കുമതി ചെയ്ത സാധനങ്ങൾ അടങ്ങിയ കപ്പൽ എത്തുന്നതിന് മുൻപ് തന്നെ രേഖകൾ പോർട്ടലിൽ സമർപ്പിക്കാം. സമയം വൈകിയാൽ തുറമുഖത്ത് വാടകയും മറ്റ് പിഴകളും നൽകേണ്ടി വരും. അതിനാൽ സാധനങ്ങൾ പുറപ്പെടുന്ന സമയം തന്നെ രേഖകൾ ശരിയാക്കണം. ഇത്തരം സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='You can file the Bill of Entry on the port system up to 30 days in advance. Late filings after the arrival date lead to heavy daily storage and container charges at the port. Ensure all paperwork matches properly. Do you need details on import rules?',
 cap_mg='Irakkumathi cheytha saadhanangal adangiya kappal ethunnathinu munpu thanne rekhakal portal-il samarpikkaam. Samayam vaikiyaal thuramughathu vaadaka nalkaendivarum. Athinaal rekhakal neraththe thayyaaraakkukayaanu nallathu. Ithrathaaram samsayangal undo?')

duo('ied289', 'spice_trade', 'A', 'beach', 'ഗൾഫിലേക്ക് സുഗന്ധവ്യഞ്ജനം അയക്കാൻ\nകസ്റ്റംസ് നമ്പർ നിർബന്ധമാണോ?', [('A', 'wide', 'നിഖിലേ, നാട്ടിൽ നിന്നും ഏലയ്ക്ക എക്സ്പോർട്ട് ചെയ്യാൻ കോഡ് വേണോ?'), ('V', 'V', 'ദിവ്യേ, അതെ, പത്തോൺ ബിസിനസ് ഐഡി കസ്റ്റംസിനും ബാങ്കിനും വേണം.'), ('A', 'A', 'പാൻ കാർഡുമായി ബന്ധിപ്പിച്ചാണ് ഈ നമ്പർ നൽകുന്നത്.'), ('V', 'wide', 'ഒരു പാൻ കാർഡിൽ ഒരു നമ്പർ മാത്രമേ ലഭിക്കൂ.')],
 'പാൻ കാർഡിന് ഒരു\nകയറ്റുമതി കോഡ് മാത്രം', topics.CTAS['iec'][1], theme='faq',
 cap_ml='നാട്ടിൽ നിന്നും മറ്റ് രാജ്യങ്ങളിലേക്ക് സാധനങ്ങൾ കയറ്റി അയക്കാൻ കോഡ് നിർബന്ധമാണ്. ബിസിനസിന്റെ പാൻ വിവരങ്ങൾ വച്ചാണ് ഇത് അനുവദിക്കുന്നത്. ഒരു പാനിന് ഒരു നമ്പർ മാത്രമേ ലഭിക്കുകയുള്ളൂ. ഗൾഫിലേക്ക് എക്സ്പോർട്ട് ബിസിനസ് തുടങ്ങാൻ പ്ലാനുണ്ടോ?',
 cap_en='To export spices or goods from Kerala, a 10-digit code linked to your business PAN is required by customs and banks. Only one code is issued per PAN card. Send this reel to your friend who is starting a spice trade.',
 cap_mg='Naattil ninnu mattu raajyangalilekku saadhanangal kayatti ayakkaan code nirbanthamaanu. Business PAN vivarangal vachaanu ithu labhikkunnath. Oru PAN-n oru number maathrame labhikkukayullu. Ithu ningaluda vyapaaram thudangunna suhruthinu ayachu kodukku.')

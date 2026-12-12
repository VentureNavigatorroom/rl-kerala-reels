# iec: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied235', 'service_export', 'B', 'home', 'വിദേശ ക്ലയന്റിന് ബില്ല് അയച്ചു\nഇനി IEC എടുത്താൽ മതിയോ', [('A', 'wide', 'അരുണേ, സേവനം കൊടുത്തു കഴിഞ്ഞു ഇനി എടുത്താൽ ആനുകൂല്യം കിട്ടുമോ'), ('V', 'V', 'സ്നേഹേ, ഇല്ല സേവനം നൽകുന്ന ദിവസം തന്നെ കയ്യിൽ IEC ഉണ്ടായിരിക്കണം'), ('A', 'A', 'പുതിയ എഫ് ടി പി 2023 നിയമപ്രകാരം ആനുകൂല്യങ്ങൾ കിട്ടാൻ ഇത് നിർബന്ധമാണ്'), ('V', 'wide', 'വിദേശത്തേക്ക് സർവീസ് തുടങ്ങും മുൻപ് തന്നെ കോഡ് എടുക്കുന്നതാണ് ബുദ്ധി')],
 'ബില്ല് ചെയ്യുന്നതിന് മുൻപ്\nIEC കയ്യിൽ കരുതുക', topics.CTAS['iec'][1], theme='faq',
 cap_ml='വിദേശ ക്ലയന്റുകൾക്ക് സർവീസ് നൽകുന്നവർ ശ്രദ്ധിക്കുക. എഫ് ടി പി 2023 പ്രകാരം ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ സേവനം നൽകുന്ന തീയതിയിൽ തന്നെ IEC ഉണ്ടായിരിക്കണം. പണ്ട് ഉണ്ടായിരുന്ന SEIS ആനുകൂല്യങ്ങൾ ഇപ്പോൾ നിലവിലില്ല. നിങ്ങൾ സർവീസ് എക്സ്പോർട്ട് തുടങ്ങുകയാണോ?',
 cap_en='Service exporters take note: under FTP 2023, you must hold an IEC on the date the service is rendered to claim benefits. The old SEIS incentives are no longer active. Are you planning to start exporting services?',
 cap_mg='Videsha clientukalkku service nalkunnavar sradhikkuka. FTP 2023 prakaram aanukoolyangal labhikkan sevanam nalkunna thiyathiyil thanne IEC undayirikkanam. Pandu undayirunna SEIS aanukoolyangal ippo nilavililla. Ningal service export thudangukayano?')

duo('ied236', 'first_exporter', 'B', 'metro', 'പഴയ IEC ഉണ്ടല്ലോ\nഎന്തിനാ പേടിക്കുന്നത്', [('A', 'wide', 'കിരണേ, പത്ത് കൊല്ലം മുൻപ് എടുത്തതാണ് ഇന്നും അത് നടക്കില്ലേ'), ('V', 'V', 'അഞ്ജലീ, നടക്കും പക്ഷേ എല്ലാ വർഷവും ഇത് അപ്\u200cഡേറ്റ് ചെയ്യണം'), ('A', 'A', 'ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള സമയത്ത് ഓൺലൈനായി വിവരങ്ങൾ പുതുക്കണം'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കോഡ് ഡിആക്ടിവേറ്റഡ് ആകും പിന്നെ ഒന്നും നടക്കില്ല')],
 'എല്ലാ വർഷവും അപ്\u200cഡേറ്റ്\nമറന്നാൽ കോഡ് പോകും', topics.CTAS['iec'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പാൻ കാർഡുമായി ലിങ്ക് ചെയ്ത IEC ഒരിക്കലും കാലാവധി തീരില്ല. പക്ഷേ എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള സമയത്ത് ഇത് ഓൺലൈനായി അപ്\u200cഡേറ്റ് ചെയ്യണം. നിങ്ങളുടെ കോഡ് ഈ വർഷം പുതുക്കിയോ?',
 cap_en='Your business IEC linked to your PAN never expires, but it must be updated online every year between April and June. Failure to update will lead to deactivation. Have you updated yours this year?',
 cap_mg='Ningalude business PAN card-umayi link cheytha IEC orikkalum kalavadhi theerilla. Pakshe ella varshavum April muthal June vareyulla samayathu ithu online aayi update cheyanam. Ningalude code ee varsham puthukkiyo?')

duo('ied237', 'importer', 'A', 'library', 'ഷിപ്പ് എത്തുന്നതിന് മുൻപ്\nബില്ല് ഫയൽ ചെയ്യണം', [('A', 'wide', 'അനൂപേ, സാധനം വന്നിട്ട് ബില്ല് കൊടുത്താൽ പോരെ എന്തിനാ ഇത്ര ധൃതി'), ('V', 'V', 'ഗ്രീഷ്മേ, കപ്പലോ വിമാനമോ എത്തുന്നതിന്റെ തലേദിവസമെങ്കിലും ഫയൽ ചെയ്യണം'), ('A', 'A', 'ലേറ്റ് ആയാൽ ഓരോ ദിവസവും സർക്കാരിന് പിഴ അടയ്\u200cക്കേണ്ടി വരും'), ('V', 'wide', 'ഐസ്\u200cഗേറ്റ് പോർട്ടലിൽ ബില്ല് ഓഫ് എൻട്രി കൃത്യസമയത്ത് നൽകണം')],
 'നേരത്തെ ഫയൽ ചെയ്യൂ\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['iec'][1], theme='new',
 cap_ml='ഇറക്കുമതി ചെയ്യുന്ന സാധനങ്ങൾ എത്തുന്നതിന് മുൻപ് തന്നെ ബില്ല് ഓഫ് എൻട്രി ഫയൽ ചെയ്യണം. കപ്പലോ വിമാനമോ എത്തുന്നതിന്റെ തലേദിവസം കഴിഞ്ഞാൽ വൈകുന്ന ഓരോ ദിവസത്തിനും പിഴ നൽകേണ്ടി വരും. ഐസ്\u200cഗേറ്റ് വഴിയുള്ള ഈ നടപടിക്രമങ്ങൾ നിങ്ങൾക്ക് അറിയാമോ?',
 cap_en='File your Bill of Entry on ICEGATE by the end of the day before your shipment arrives. Late filing attracts daily charges and port storage costs. Are you familiar with these customs clearance steps?',
 cap_mg='Irakkumathi cheyyunna sadhanangal ethunnathinu munpu thanne Bill of Entry file cheyanam. Kappalo vimanamo ethunnathinte thaledivasam kazhinjal vaikunna oro divasathinum pizha nalkendi varum. ICEGATE vazhiyulla ee nadapadikramangal ningalkku ariyamo?')

duo('ied239', 'handicraft_export', 'A', 'beach', 'കയറ്റുമതി കൂടുമ്പോൾ\nസർക്കാർ അംഗീകാരം കിട്ടുമോ', [('A', 'wide', 'നിഖിലേ, നല്ല ബിസിനസ് ചെയ്യുന്നവർക്ക് പ്രത്യേക പദവി ഉണ്ടെന്ന് കേട്ടു'), ('V', 'V', 'ദിവ്യേ, അതെ എഫ് ടി പി 2023 പ്രകാരം സ്റ്റാറ്റസ് ഹോൾഡർ ആകാം'), ('A', 'A', 'കൂടുതൽ കയറ്റുമതി നടത്തുന്നവർക്ക് ഇതിലൂടെ പല ആനുകൂല്യങ്ങളും ലഭിക്കും'), ('V', 'wide', 'ബിസിനസ് വളരുമ്പോൾ ഇത്തരം അംഗീകാരങ്ങൾ വലിയ ഗുണമാകും')],
 'വലിയ നേട്ടങ്ങൾക്ക്\nസ്റ്റാറ്റസ് ഹോൾഡർ ആകാം', topics.CTAS['iec'][1], theme='new',
 cap_ml='നിങ്ങളുടെ എക്സ്പോർട്ട് ബിസിനസ് വളരുമ്പോൾ എഫ് ടി പി 2023 പ്രകാരം സ്റ്റാറ്റസ് ഹോൾഡർ എന്ന പദവി സ്വന്തമാക്കാം. ഇത് വഴി കസ്റ്റംസ് ക്ലിയറൻസിലും മറ്റും പ്രത്യേക പരിഗണനകൾ ലഭിക്കും. നിങ്ങളുടെ ബിസിനസ് ഈ ലക്ഷ്യത്തിലേക്ക് വളരുകയാണോ?',
 cap_en='As your export business grows, you can be recognized as a Status Holder under FTP 2023. This status provides various privileges and faster clearances. Is your business aiming for this growth milestone?',
 cap_mg='Ningalude export business valarumbol FTP 2023 prakaram Status Holder enna padhavi swanthamakkam. Ithu vazhi customs clearance-ilum mattum prathyekha parigananakal labhikkum. Ningalude business ee lakshyathilekku valarukayano?')

# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied309', 'first_exporter', 'A', 'office', 'ദുബായ് കടയിലേക്ക് 50 സാരി അയച്ചു', [('A', 'wide', 'രാഹുലേ, ദുബായ് കടയിലേക്ക് 50 സാരി അയച്ചു'), ('V', 'V', 'നേഹ, കയറ്റുമതിക്ക് IEC നമ്പർ നിർബന്ധമാണോ?'), ('A', 'A', 'പാൻ കാർഡുമായി ബന്ധപ്പെട്ട പത്ത് അക്ക കോഡ് വേണം'), ('V', 'wide', 'കസ്റ്റംസ് ക്ലിയറൻസിന് ഇത് ഉറപ്പായും ആവശ്യമാണ്')],
 'കയറ്റുമതി തുടങ്ങാൻ\nകോഡ് എടുക്കൂ', topics.CTAS['iec'][0], theme='crm',
 cap_ml='ദുബായിലേക്ക് സാധനങ്ങൾ അയക്കുമ്പോൾ ഐഇസി കോഡ് നിർബന്ധമാണ്. ഡിജിഎഫ്റ്റി പോർട്ടലിൽ ഇത് എടുക്കാം.',
 cap_en='Import Export Code is mandatory for shipping goods abroad. Get it before your first export.',
 cap_mg='Dubaiyileku goods ayakkumbol IEC code compulsory aanu. DGFT portal vazhi edukkam.')

duo('ied311', 'service_export', 'A', 'rooftop', 'അമേരിക്കൻ ക്ലയന്റിന് സോഫ്റ്റ്\u200cവെയർ\nനൽകി', [('A', 'wide', 'ശ്യാമേ, അമേരിക്കൻ ക്ലയന്റിന് സോഫ്റ്റ്\u200cവെയർ നൽകി'), ('V', 'V', 'ആര്യേ, സേവന കയറ്റുമതിക്ക് ഐഇസി എപ്പോഴാണ് വേണ്ടത്?'), ('A', 'A', 'വിദേശ നയത്തിന്റെ ആനുകൂല്യങ്ങൾ എടുക്കുമ്പോൾ വേണം'), ('V', 'wide', 'ബില്ലിംഗ് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഇത് എടുക്കണം')],
 'സേവന കയറ്റുമതിക്കും\nവേണം അനുമതി', topics.CTAS['iec'][0], theme='new',
 cap_ml='വിദേശത്തേക്ക് സേവനങ്ങൾ നൽകുമ്പോൾ ആനുകൂല്യങ്ങൾക്കായി ഐഇസി മുൻകൂട്ടി വാങ്ങിയിരിക്കണം.',
 cap_en='Service exporters need an IEC before claiming benefits under foreign trade policy.',
 cap_mg='Service export cheyyumbol benefits edukkan IEC munkootti vangiyirikkanam.')

duo('iet312', 'first_import', 'A', 'library', '3 കാര്യം: ഇറക്കുമതി ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കൂ', [('A', 'wide', 'അനൂപേ, 3 കാര്യം: ഇറക്കുമതി ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കൂ'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇറക്കുമതിക്ക് മുന്നേ ഇത് അറിയാമോ?'), ('A', 'A', 'ശരിയായ എച്ച്എസ് കോഡും മൊത്തത്തിലുള്ള ചെലവും നോക്കണം'), ('V', 'wide', 'ബിൽ ഓഫ് എൻട്രി കൃത്യമായി ഫയൽ ചെയ്യുക')],
 'ചെലവുകൾ കൃത്യമായി\nകണക്കാക്കൂ', topics.CTAS['iec'][1], theme='tip',
 cap_ml='സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ എച്ച്എസ് കോഡും മൊത്തം ചെലവും ലേബലിംഗും പരിശോധിക്കുക.',
 cap_en='Check HS code, total landed cost, and labeling before importing any goods.',
 cap_mg='Goods import cheyyumbol HS code-um total cost-um labeling-um check cheyyuka.')

duo('ied313', 'spice_trade', 'A', 'metro', 'യൂറോപ്പിലേക്ക് കുരുമുളക് കയറ്റി\nഅയച്ചു', [('A', 'wide', 'കിരണേ, യൂറോപ്പിലേക്ക് കുരുമുളക് കയറ്റി അയച്ചു'), ('V', 'V', 'അഞ്ജലീ, പാൻ കാർഡ് മാറാതെ പുതിയ കോഡ് കിട്ടുമോ?'), ('A', 'A', 'ഒരു പാൻ കാർഡിന് ഒരു ഐഇസി മാത്രമേ ഉള്ളൂ'), ('V', 'wide', 'ഓൺലൈൻ വഴി വർഷം തോറും ഇത് പുതുക്കണം')],
 'വർഷം തോറും\nകോഡ് പുതുക്കൂ', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഒരു പാൻ നമ്പറിന് ഒരു ഐഇസി മാത്രമേ അനുവദിക്കൂ. അത് എല്ലാ വർഷവും ഓൺലൈനായി അപ്ഡേറ്റ് ചെയ്യണം.',
 cap_en='Only one IEC is issued per PAN card and it must be updated online every year.',
 cap_mg='Oru PAN number-nu oru IEC mathram ollu.athu oru varsham thorum update cheyyanam.')

duo('ied314', 'handicraft_export', 'A', 'hospital', 'കൈത്തറി ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക്\nവിറ്റു', [('A', 'wide', 'ജോസഫേ, കൈത്തറി ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക് വിറ്റു'), ('V', 'V', 'ലക്ഷ്മീ, ഐഇസി നമ്പർ എവിടെ നിന്നാണ് ലഭിക്കുന്നത്?'), ('A', 'A', 'ഡിജിഎഫ്റ്റി പോർട്ടൽ വഴി ഓൺലൈനായി അപേക്ഷിക്കാം'), ('V', 'wide', 'പത്തു ദിവസത്തിനകം നമ്പർ ലഭ്യമാകും')],
 'ഡിജിഎഫ്റ്റി പോർട്ടലിൽ\nഅപേക്ഷ നൽകൂ', topics.CTAS['iec'][1], theme='faq',
 cap_ml='ഡയറക്ടറേറ്റ് ജനറൽ ഓഫ് ഫോറിൻ ട്രേഡ് പോർട്ടൽ വഴി ഐഇസി ഓൺലൈനായി എളുപ്പത്തിൽ നേടാം.',
 cap_en='Apply for your Import Export Code online through the DGFT portal easily.',
 cap_mg='DGFT portal vazhi IEC online-il aayi apply cheythu edukkam.')

duo('ied315', 'first_exporter', 'A', 'gym', 'ഗൾഫിലേക്ക് കയറ്റുമതി തുടങ്ങാൻ\nനോക്കുന്ന സുഹൃത്ത്', [('A', 'wide', 'ജസ്റ്റിനേ, ഗൾഫിലേക്ക് കയറ്റുമതി തുടങ്ങാൻ നോക്കുന്ന സുഹൃത്ത്'), ('V', 'V', 'റിയാ, ആദ്യമായി കയറ്റുമതി ചെയ്യുമ്പോൾ എന്താണ് വേണ്ടത്?'), ('A', 'A', 'ബിസിനസ് പാൻ കാർഡും ബാങ്ക് അക്കൗണ്ടും വേണം'), ('V', 'wide', 'ഐഇസി കോഡ് എടുത്താൽ കയറ്റുമതി തുടങ്ങാം')],
 'ഇത് കയറ്റുമതി ചെയ്യുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഗൾഫിലേക്ക് കയറ്റുമതി തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is planning to start exporting to the Gulf.',
 cap_mg='Gulf-ileku export thudangaan agrahikkunna friend-nu ee reel aychu kodukkuka.')

desk('iek009', 'first_exporter', 'A', 'ഫിദ കയറ്റുമതിക്ക്\nIEC എടുത്തു, പക്ഷേ\nഐഡി ഡീആക്റ്റിവേറ്റ്\nആകുമോ?', [('W', 'wide', 'ഫിദ കയറ്റുമതിക്ക് IEC എടുത്തു, പക്ഷേ ഐഡി ഡീആക്റ്റിവേറ്റ് ആകുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ ഇത് കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യണം.'), ('W', 'close', 'എപ്പോഴാണ് ഈ അപ്ഡേഷൻ ചെയ്യേണ്ടത്?'), ('K', 'panel:calendar', 'എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ മാസം വരെ ഓൺലൈൻ വഴി ഇത് ചെയ്യണം.'), ('K', 'panel:tick', 'ബിസിനസ് പാൻ കാർഡുമായി ബന്ധിപ്പിച്ച ഈ കോഡ് ഒരു വർഷം കൂടുമ്പോൾ അപ്ഡേറ്റ് ചെയ്യണം.'), ('W', 'think:notice', 'ഇത് ചെയ്യാതിരുന്നാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടാകുമോ?'), ('K', 'panel:cross', 'നിശ്ചിത സമയത്തിനുള്ളിൽ അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ ഐഡി ഡീആക്റ്റിവേറ്റ് ചെയ്യപ്പെടും.'), ('K', 'panel:shield', 'കസ്റ്റംസ് നടപടികൾക്കും ബാങ്ക് ഇടപാടുകൾക്കും ഈ കോഡ് നിർബന്ധമാണ്.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും!'), ('K', 'react:laugh', 'കൃത്യസമയത്ത് അപ്ഡേറ്റ് ചെയ്താൽ പ്രശ്നങ്ങളൊന്നുമില്ലാതെ മുന്നോട്ട് പോകാം.')],
 'IEC അപ്ഡേറ്റ്;\nവർഷത്തിലൊരിക്കൽ.', topics.CTAS['iec'][0], example='ഫിദ', theme='faq', opener='phone',
 cap_ml='ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ് ഓരോ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള മാസങ്ങളിൽ ഓൺലൈനായി അപ്ഡേറ്റ് ചെയ്യണം. അല്ലെങ്കിൽ ഐഡി ഡീആക്റ്റിവേറ്റ് ആകാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Import Export Code must be updated online every year between April and June to avoid deactivation. What is your doubt on this?',
 cap_mg='ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ് അപ്ഡേറ്റ് ചെയ്യുന്നതിൽ എന്തെങ്കിലും സംശയമുണ്ടോ?')


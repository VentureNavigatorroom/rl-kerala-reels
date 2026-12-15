# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied266', 'spice_trade', 'B', 'home', 'കഴിഞ്ഞ വർഷത്തെ IEC ഇപ്പോഴും സജീവമാണോ?', [('A', 'wide', 'അരുണേ, യൂറോപ്പിലേക്ക് മസാലപ്പൊടികൾ അയക്കാൻ പഴയ IEC മതിയോ?'), ('V', 'V', 'സ്നേഹേ, ഇല്ല, എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'A', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ കോഡ് പ്രവർത്തനരഹിതമാകും.'), ('V', 'wide', 'ഓൺലൈനായി തന്നെയാണ് അപ്ഡേറ്റ് ചെയ്യേണ്ടത്.')],
 'വർഷത്തിലൊരിക്കൽ IEC\nകൃത്യമായി അപ്ഡേറ്റ് ചെയ്യൂ.', topics.CTAS['iec'][1], theme='crm',
 cap_ml='മുമ്പ് എടുത്ത IEC ആണെങ്കിലും എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള മാസങ്ങളിൽ അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്. ഇല്ലെങ്കിൽ കോഡ് റദ്ദാക്കപ്പെടാൻ സാധ്യതയുണ്ട്. വിദേശത്തേക്ക് മസാലകളും മറ്റും അയക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even if you already have an IEC, it must be updated online every year between April and June. Failure to do so will deactivate the code. Share this with spice exporters.',
 cap_mg='Mumbu edutha IEC aanengilum ella varshavum April muthal June vare update cheyyaanam. Illel code deactivate aakum. Ee vivaram mattedutheku ayachu kodukkoo.')

desk('iek001', 'importer', 'A', 'ചൈനയിൽ നിന്ന് തുണി ഇറക്കുമതി.\nIEC ഉണ്ടെങ്കിൽ മതിയോ?', [('W', 'wide', 'IEC കിട്ടിയാൽ ചൈനയിൽ നിന്ന് തുണി കൊണ്ടുവരാൻ പറ്റുമോ?'), ('K', 'react:mouth', 'ഇല്ല. IEC എന്നത് ഒരു തുടക്കം മാത്രമാണ്.'), ('W', 'close', 'കോഡ് കിട്ടിയാൽ കസ്റ്റംസ് ക്ലിയറൻസ് ഈസിയാകില്ലേ?'), ('K', 'panel:delivery', 'ടോണി തുണി കൊണ്ടുവന്നപ്പോൾ HS കോഡ് നോക്കാത്തത് പ്രശ്നമായി.'), ('K', 'panel:warning', 'ബേസിക് കസ്റ്റംസ് ഡ്യൂട്ടിക്ക് പുറമെ IGST-യും നൽകണം.'), ('W', 'think:search', 'മറ്റു ചിലവുകൾ വേറെയും വരുമെന്നാണോ?'), ('K', 'panel:notice', 'ചില ഉൽപ്പന്നങ്ങൾക്ക് BIS സർട്ടിഫിക്കറ്റ് ആവശ്യമാണ്.'), ('K', 'panel:bank', 'ബിൽ ഓഫ് എൻട്രി വൈകിയാൽ പിഴയും ചാർജും വരും.'), ('W', 'gag:shake', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കാനുണ്ടോ!'), ('K', 'react:laugh', 'മുൻകൂട്ടി പ്ലാൻ ചെയ്താൽ ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം.'), ('W', 'close', 'ശരി, ഇനിമുതൽ ഓരോ സ്റ്റെപ്പും ശ്രദ്ധിക്കാം.')],
 'ഇറക്കുമതിക്ക് IEC മാത്രം പോരാ\nചിലവുകൾ മുൻകൂട്ടി കണക്കാക്കുക', topics.CTAS['iec'][0], example='ടോണി', theme='new', opener='notice',
 cap_ml='ഇറക്കുമതി ചെയ്യുമ്പോൾ IEC മാത്രം പോരാ. ഓരോ ഉൽപ്പന്നത്തിന്റെയും HS കോഡ്, കസ്റ്റംസ് ഡ്യൂട്ടി, BIS നിബന്ധനകൾ എന്നിവ മുൻകൂട്ടി പരിശോധിക്കണം. കൃത്യസമയത്ത് ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്തില്ലെങ്കിൽ വലിയ തുക പിഴ വരാൻ സാധ്യതയുണ്ട്.',
 cap_en='IEC is just the start of importing. You must check HS codes, customs duties, and BIS quality orders beforehand. Delayed filing of the Bill of Entry on ICEGATE can lead to heavy storage charges.',
 cap_mg='Irakkumathi cheyyan IEC mathram pora. HS code, customs duty, BIS rules ennivaye kurichu munkootti ariyanam. Bill of Entry vaikiyaal piza varum.')


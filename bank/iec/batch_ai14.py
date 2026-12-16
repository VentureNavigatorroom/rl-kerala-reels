# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied283', 'importer', 'B', 'home', 'ഇറക്കുമതി ചെയ്യുമ്പോൾ IEC മാത്രം പോരാ', [('A', 'wide', 'അരുണേ, ചൈനയിൽ നിന്ന് തുണി ഇറക്കുമതി ചെയ്തു, കസ്റ്റംസ് തടഞ്ഞു.'), ('V', 'V', 'സ്നേഹേ, ഐഇസി ഇല്ലേ പിന്നെ എന്താ പ്രശ്നം?'), ('A', 'A', 'എച്ച് എസ് കോഡും നികുതിയും കൃത്യമായി നോക്കണം.'), ('V', 'wide', 'രേഖകൾ ശരിയായില്ലെങ്കിൽ സാധനം തുറമുഖത്ത് കിടക്കും.')],
 'ശരിയായ രേഖകൾ\nതുറമുഖത്ത് തടസ്സമില്ല', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഇറക്കുമതി ചെയ്യുമ്പോൾ ഐഇസി മാത്രം ഉണ്ടായിട്ട് കാര്യമില്ല. മറ്റ് അനുബന്ധ രേഖകളും നികുതി കണക്കുകളും വളരെ പ്രധാനമാണ്. ഈ വിവരം കയറ്റുമതി ഇറക്കുമതി ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Importing goods needs more than just an IEC code. Check HS codes and duties carefully. Send this to someone who imports products.',
 cap_mg='ഇറക്കുമതി ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('ied285', 'spice_trade', 'A', 'rooftop', 'ഐഇസി വർഷം തോറും അപ്ഡേറ്റ് ചെയ്യണം', [('A', 'wide', 'ശ്യാമേ, ഈ വർഷം കയറ്റുമതി ഒന്നും ചെയ്തില്ല, അപ്ഡേറ്റ് വേണോ?'), ('V', 'V', 'ആര്യേ, കച്ചവടം നടന്നില്ലെങ്കിലും അപ്ഡേറ്റ് ചെയ്യേണ്ടേ?'), ('A', 'A', 'ഏപ്രിൽ മുതൽ ജൂൺ മാസത്തിനുള്ളിൽ ഓൺലൈൻ വഴി പുതുക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ നമ്പർ പ്രവർത്തനരഹിതമാകും.')],
 'ഓരോ വർഷവും\nതീർച്ചയായും അപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['iec'][1], theme='faq',
 cap_ml='കയറ്റുമതി നടന്നില്ലെങ്കിലും ഐഇസി വർഷം തോറും പുതുക്കണം. ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള മാസങ്ങളിലാണ് ഇത് ചെയ്യേണ്ടത്. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='IEC must be updated every year between April and June, even if no shipments were made. Send this to a business partner.',
 cap_mg='ഐഇസി വർഷം തോറും അപ്ഡേറ്റ് ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ. ഇത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.')

duo('ied286', 'handicraft_export', 'A', 'metro', 'കൈത്തറി കയറ്റുമതിക്ക് ഐഇസി നിർബന്ധം', [('A', 'wide', 'കിരണേ, കൈത്തറി ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക് അയക്കണം.'), ('V', 'V', 'അഞ്ജലീ, ബാങ്ക് ഇടപാടുകൾക്ക് എന്തൊക്കെ വേണം?'), ('A', 'A', 'ഡിജിഎഫ്ടി പോർട്ടലിൽ നിന്ന് ഐഇസി എടുക്കണം.'), ('V', 'wide', 'കസ്റ്റംസ് ക്ലിയറൻസിന് ഈ നമ്പർ വേണം.')],
 'കൈത്തറി കയറ്റുമതി\nഐഇസി നിർബന്ധം', topics.CTAS['iec'][0], theme='crm',
 cap_ml='കൈത്തറി ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക് കയറ്റി അയക്കാൻ ആഗ്രഹിക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം കരകൗശല വ്യാപാരം ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Exporting handicrafts needs proper registration. Know the basic requirement. Send this to someone in export business.',
 cap_mg='കൈത്തറി ഉൽപ്പന്നങ്ങൾ കയറ്റി അയക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ടത്. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('ied287', 'service_export', 'B', 'gym', 'സേവന കയറ്റുമതിക്ക് എപ്പോൾ ഐഇസി വേണം', [('A', 'wide', 'ജസ്റ്റിനേ, വിദേശത്തേക്ക് ഐടി സേവനങ്ങൾ നൽകുന്നുണ്ട്.'), ('V', 'V', 'റിയാ, സേവനങ്ങൾക്ക് ഐഇസി ആവശ്യമില്ലേ?'), ('A', 'A', 'ആനുകൂല്യങ്ങൾ നേടാനാണെങ്കിൽ കോഡ് വേണം.'), ('V', 'wide', 'ബില്ല് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഇത് എടുക്കണം.')],
 'സേവന കയറ്റുമതി\nസമയത്ത് എടുക്കുക', topics.CTAS['iec'][1], theme='new',
 cap_ml='സേവന കയറ്റുമതി ചെയ്യുന്നവർ എപ്പോഴാണ് ഐഇസി എടുക്കേണ്ടത് എന്ന് നോക്കാം. ഈ വിവരം ഫ്രീലാൻസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Service exporters need IEC when claiming policy benefits. Get it before billing foreign clients. Send this to a freelancer friend.',
 cap_mg='സേവന കയറ്റുമതി ചെയ്യുന്നവർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യം. ഇത് നിങ്ങളുടെ ഫ്രീലാൻസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

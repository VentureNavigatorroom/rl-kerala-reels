# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd150', 'manufacturer', 'A', 'library', 'ബിൽ തുക നൽകാൻ വൈകുന്നോ?\nഉദ്യം യൂണിറ്റുകൾക്ക് കർശന നിയമമുണ്ട്', [('A', 'wide', 'അനൂപേ, ഉൽപ്പന്നങ്ങൾ നൽകി മാസങ്ങൾ കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പണം തരാൻ ബയർ തയ്യാറാകുന്നില്ല.'), ('A', 'A', 'പരമാവധി 45 ദിവസത്തിനകം പണം നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ വലിയ പലിശ നൽകേണ്ടി വരും.')],
 'കൃത്യസമയത്ത് പണം\nനൽകിയില്ലെങ്കിൽ നിയമപരമായ\nനടപടികൾ നേരിടാം', topics.CTAS['ud'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ യൂണിറ്റിന് ഈ നിയമം ബാധകമാണ്. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Understand payment rules for manufacturing units under MSME.',
 cap_mg='Payment rules for units. Comment MSME.')

duo('yt151', 'loan_seeker', 'B', 'metro', '3 കാര്യം: ഉദ്യം രജിസ്ട്രേഷൻ\nചെയ്യുമ്പോൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'കിരണേ, ആധാർ വിവരങ്ങൾ കൃത്യമായി നൽകുക.'), ('V', 'V', 'അഞ്ജലീ, പാൻ നമ്പറും ജിഎസ്ടിയും ചേർക്കുക.'), ('A', 'A', 'സ്വയം സാക്ഷ്യപ്പെടുത്തൽ മാത്രമാണ്.'), ('V', 'wide', 'പുതുക്കൽ ആവശ്യമില്ലാത്ത സംവിധാനം.')],
 'വിവരങ്ങൾ എപ്പോഴും\nകൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ചെയ്യേണ്ട രീതികൾ. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Three key things to keep in mind during Udyam registration.',
 cap_mg='Three tips for udyam. Comment MSME.')

duo('yd152', 'service_unit', 'A', 'home', 'സേവന മേഖലയിലെ സ്ഥാപനങ്ങൾക്ക്\nഉദ്യം എങ്ങനെ സഹായകരമാകും?', [('A', 'wide', 'അരുണേ, സർക്കാർ ടെൻഡറുകളിൽ മുൻഗണന കിട്ടും.'), ('V', 'V', 'സ്നേഹേ, വായ്പകൾ എളുപ്പത്തിൽ ലഭിക്കാൻ സഹായിക്കും.'), ('A', 'A', 'മൈക്രോ സ്മാൾ വിഭാഗങ്ങൾ മാറിയേക്കാം.'), ('V', 'wide', 'നിക്ഷേപവും വിറ്റുവരവുമാണ് മാനദണ്ഡം.')],
 'നിങ്ങളുടെ സ്ഥാപനത്തിന്റെ പരിധി\nശരിയായി മനസ്സിലാക്കുക', topics.CTAS['ud'][0], theme='faq',
 cap_ml='സേവന മേഖലയിലെ സംരംഭകർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='How service units benefit from proper classification.',
 cap_mg='Service unit benefits. Comment udyam.')

duo('yd153', 'manufacturer', 'A', 'hospital', 'വ്യവസായം വളരുമ്പോൾ\nനിക്ഷേപ പരിധി ശ്രദ്ധിക്കുക', [('A', 'wide', 'ജോസഫേ, വിറ്റുവരവ് കൂടിയാൽ വിഭാഗം മാറും.'), ('V', 'V', 'ലക്ഷ്മീ, മൈക്രോയിൽ നിന്ന് സ്മാോളിലേക്ക് വരാം.'), ('A', 'A', 'രണ്ട് പരിധികളും ഒരേസമയം ബാധകമാണ്.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ സൂക്ഷിക്കുക.')],
 'സ്ഥാപനത്തിന്റെ വളർച്ച\nഅനുസരിച്ച് വിഭാഗങ്ങൾ\nമാറിയേക്കാം', topics.CTAS['ud'][1], theme='crm',
 cap_ml='നിക്ഷേപവും വിറ്റുവരവും പരിശോധിക്കുന്ന വിധം. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Check your business classification limits carefully.',
 cap_mg='Check limits. Comment MSME.')

duo('yd154', 'trader_ud', 'A', 'classroom', 'കടയ്ക്ക് ഉദ്യം എടുത്താൽ\nആർക്കൊക്കെ അയച്ചു കൊടുക്കണം?', [('A', 'wide', 'ആദർശേ, വ്യാപാരികൾക്ക് ഉദ്യം എടുക്കാം.'), ('V', 'V', 'നിമ്മീ, എന്നാൽ ആനുകൂല്യങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.'), ('V', 'wide', 'വിവരങ്ങൾ എല്ലാവരിലേക്കും എത്തിക്കൂ.')],
 'ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ\nകൂട്ടുകാരന് ഇത് അയച്ചു\nകൊടുക്കൂ', topics.CTAS['ud'][0], theme='new',
 cap_ml='ഈ വിവരം പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this important business update with your friends.',
 cap_mg='Share with your friend starting a shop.')


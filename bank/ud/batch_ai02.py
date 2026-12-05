# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('yd064', 'service_unit', 'B', 'library', 'ഉദ്യമിന് പുതുക്കൽ വേണോ?\nഅറിയാമോ ശരി.', [('A', 'wide', 'അനൂപേ, ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ വേണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, പുതുക്കൽ ആവശ്യമില്ല.'), ('A', 'A', 'പക്ഷേ വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഓൺലൈൻ വഴി മാറ്റങ്ങൾ വരുത്താം.')],
 'കാലഹരണപ്പെടാത്ത സർട്ടിഫിക്കറ്റ്\nവിവരങ്ങൾ കൃത്യമായി സൂക്ഷിക്കുക.', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ആവശ്യമില്ല. എന്നാൽ വിവരങ്ങൾ ഓൺലൈനിൽ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്. ഇക്കാര്യം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Udyam registration does not require renewal, but details must be updated online. Do you keep your details up to date?',
 cap_mg='Udyam registration-nu renewal avashyamilla. Pakshe vivarangal online-il update cheyyendi varum. Ningal ivede nokkarundo?')

duo('yd065', 'manufacturer', 'A', 'home', 'സ്ഥാപനത്തിന്റെ ടേൺഓവർ\nമാറിയാൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'അരുണേ, വരുമാനം കൂടിയാൽ ക്ലാസിഫിക്കേഷൻ മാറുമോ?'), ('V', 'V', 'സ്നേഹേ, നിക്ഷേപവും ടേൺഓവറും പരിശോധിക്കണം.'), ('A', 'A', 'രണ്ടും പരിധി കടന്നാൽ തരം മാറും.'), ('V', 'wide', 'പോർട്ടലിൽ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക.')],
 'ബിസിനസ് വളരുമ്പോൾ\nവിവരങ്ങൾ പുതുക്കുക.', topics.CTAS['ud'][1], theme='new',
 cap_ml='ബിസിനസ്സിന്റെ നിക്ഷേപവും വിറ്റുവരവും മാറുമ്പോൾ ഉദ്യം പോർട്ടലിൽ വിവരങ്ങൾ സ്വയം അപ്ഡേറ്റ് ചെയ്യേണ്ടതാണ്. വിവരങ്ങൾ കൃത്യമായി സൂക്ഷിക്കുക.',
 cap_en='When investment and turnover change, update your details on the Udyam portal. Keep your business data accurate.',
 cap_mg='Investmentum turnover-um marumbol Udyam portal-il details update cheyyuka. Vivarangal sariyayi nookuka.')

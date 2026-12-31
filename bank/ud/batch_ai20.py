# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd147', 'supplier_unpaid', 'B', 'home', 'ബിൽ തുക നൽകാൻ വൈകിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'അരുണേ, പതിനഞ്ച് ദിവസത്തിനകം പണം നൽകേണ്ടതാണ്.'), ('V', 'V', 'സ്നേഹേ, പരമാവധി നാൽപ്പത്തിയഞ്ച് ദിവസം വരെയാകാം.'), ('A', 'A', 'അതിന് ശേഷം ഉയർന്ന പലിശ നൽകേണ്ടി വരും.'), ('V', 'wide', 'എംഎസ്എംഇ സമാധാൻ പോർട്ടലിൽ പരാതി നൽകാം.')],
 'കൃത്യസമയത്ത് പണം നൽകുക\nനിയമപരമായ പരിഹാരം തേടുക', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ബിൽ തുക നൽകാൻ വൈകിയാൽ സ്വീകരിക്കേണ്ട നടപടികൾ എന്തൊക്കെയാണെന്ന് അറിയുക. പോർട്ടൽ വഴിയുള്ള പരാതികൾ പരിശോധിക്കുക.',
 cap_en='Know the steps to take if bill payments are delayed. Check the portal for filing complaints.',
 cap_mg='ബിൽ തുക നൽകാൻ വൈകിയാൽ സ്വീകരിക്കേണ്ട നടപടികൾ എന്തൊക്കെയാണെന്ന് അറിയുക. പോർട്ടൽ വഴിയുള്ള പരാതികൾ പരിശോധിക്കുക.')

duo('yt148', 'loan_seeker', 'A', 'classroom', '3 കാര്യം: ഉദ്യം രജിസ്ട്രേഷന്റെ\nപ്രധാന നേട്ടങ്ങൾ', [('A', 'wide', 'ആദർശേ, ആദ്യം തന്നെ ആധാർ അടിസ്ഥാനമാക്കിയുള്ളതാണ്.'), ('V', 'V', 'നിമ്മീ, രണ്ടാമത് കൊളാറ്ററൽ രഹിത ലോണുകൾക്ക് സഹായിക്കും.'), ('A', 'A', 'മൂന്നാമത് സർക്കാർ ടെൻഡറുകളിൽ മുൻഗണന കിട്ടും.'), ('V', 'wide', 'ഇത് ബിസിനസ് വളർച്ചയ്ക്ക് സഹായകരമാണ്.')],
 'രേഖകൾ തയ്യാറാക്കുക\nനേട്ടങ്ങൾ പ്രയോജനപ്പെടുത്തുക', topics.CTAS['ud'][0], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ടുള്ള പ്രധാന നേട്ടങ്ങൾ എന്തൊക്കെയാണെന്ന് മൂന്ന് കാര്യങ്ങളിലൂടെ മനസ്സിലാക്കുക. സുഹൃത്തുക്കൾക്കായി ഷെയർ ചെയ്യൂ.',
 cap_en='Understand the main benefits of Udyam registration in three simple points. Share with friends.',
 cap_mg='ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ടുള്ള പ്രധാന നേട്ടങ്ങൾ എന്തൊക്കെയാണെന്ന് മൂന്ന് കാര്യങ്ങളിലൂടെ മനസ്സിലാക്കുക. സുഹൃത്തുക്കൾക്കായി ഷെയർ ചെയ്യൂ.')

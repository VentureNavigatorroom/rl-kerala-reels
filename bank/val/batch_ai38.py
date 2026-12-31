# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd183', 'nri_share_issue', 'A', 'home', 'പ്രവാസികൾ നിക്ഷേപിക്കുമ്പോൾ ഫെയർ\nവാല്യു വേണോ?', [('A', 'wide', 'അരുണേ, വിദേശത്തുനിന്നും പ്രവാസികളിൽ നിന്നും നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ നിയമങ്ങളുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഷെയറുകൾ നൽകാൻ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'ഫെയർ വാല്യുവേഷനിൽ കുറയാത്ത രീതിയിൽ വേണം ഓഹരികൾ നൽകാൻ.'), ('V', 'wide', 'ചാർട്ടേർഡ് അക്കൗണ്ടന്റിന്റെ സർട്ടിഫിക്കറ്റ് ഇതിന് ആവശ്യമാണ്.')],
 'പ്രവാസി നിക്ഷേപത്തിന്\nഫെയർ വാല്യു നിർബന്ധം', topics.CTAS['val'][0], theme='crm',
 cap_ml='പ്രവാസികളിൽ നിന്നും വിദേശത്തു നിന്നും നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ ഫെയർ വാല്യു എത്രയെന്ന് അറിഞ്ഞിരിക്കണം.',
 cap_en='Important rules for accepting investments from NRIs and foreign investors regarding share valuation.',
 cap_mg='Pravasikal nishedhippu nadathumbol fair value ethreyennu ariyunnathegane? Comment cheyyu.')

duo('qvt185', 'raising_round', 'A', 'gym', '3 കാര്യം: നിക്ഷേപത്തിന് മുൻപ്\nവാല്യുവേഷൻ', [('A', 'wide', 'ജസ്റ്റിനേ, സ്റ്റാർട്ടപ്പ് വളർച്ചയ്ക്ക് നിക്ഷേപം തേടുമ്പോൾ ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'റിയാ, ഏതൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'മാർക്കറ്റ് പൊട്ടൻഷ്യൽ, ബിസിനസ് മോഡൽ, പ്രൊജക്ഷൻസ് എന്നിവ അടിസ്ഥാനമാക്കുക.'), ('V', 'wide', 'കൃത്യമായ ഉദ്ദേശ്യത്തോടെയുള്ള വാല്യുവേഷൻ റിപ്പോർട്ട് തയ്യാറാക്കുക.')],
 'നിക്ഷേപത്തിന് മുൻപ്\nമൂല്യം കൃത്യമാക്കുക', topics.CTAS['val'][0], theme='tip',
 cap_ml='നിക്ഷേപത്തിനായി തയ്യാറെടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ഈ അറിവ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three essential things to keep in mind regarding company valuation before meeting investors.',
 cap_mg='Nishepattinayi thayarakkumbol arinjirikkenda munnu karyangal ithanennu manasvilakkuka.')

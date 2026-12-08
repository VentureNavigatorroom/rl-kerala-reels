# sui: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud107', 'tech_founder', 'B', 'office', 'DPIIT കിട്ടിയാൽ എല്ലാം സ്മൂത്ത് ആകുമോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ സ്റ്റാർട്ടപ്പിന് DPIIT സർട്ടിഫിക്കറ്റ് വേണം, പക്ഷേ സമയമില്ല.'), ('V', 'V', 'നേഹ, എന്താണ് തടസ്സം?'), ('A', 'A', 'പ്രോപ്രൈറ്റർഷിപ്പ്\u202fDPIIT‑ക്ക്\u202fഅർഹമല്ല, പ്രൈവറ്റ്\u202fലിമിറ്റഡ്\u202fഅല്ലെങ്കിൽ\u202fLLP\u202fതെരഞ്ഞെടുക്കൂ.'), ('V', 'wide', 'കമ്പനി തരം മാറ്റി, വിജയദിശയിൽ.')],
 'തരം മാറ്റം\nവിജയ മാർഗം', topics.CTAS['sui'][0], theme='crm',
 cap_ml='DPIIT സർട്ടിഫിക്കറ്റ് നേടാൻ കമ്പനി തരം മാറ്റണം, പ്രോപ്രൈറ്റർഷിപ്പ് അർഹമല്ല. ഇത് ചെയ്യുമ്പോൾ മറ്റ് കേന്ദ്ര സ്കീമുകളും ലഭിക്കാൻ സാധ്യത. നിങ്ങൾക്കും ഇത് പരീക്ഷിക്കാൻ താൽപ്പര്യമുണ്ടോ?',
 cap_en='To get DPIIT certification you need to switch company type. Proprietorship isn’t eligible. Doing this may also unlock other central schemes. Are you interested in trying this?',
 cap_mg='DPIIT certificate venamengil company type maatti, proprietorship eligible alla. Ithu cheyyumbozhe central schemes kittan sadhyatha. Ningalum try cheyyan ready ano?')

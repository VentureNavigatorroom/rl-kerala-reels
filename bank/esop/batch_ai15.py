# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd163', 'esop_employee', 'A', 'office', 'ഓപ്ഷൻ എക്സർസൈസ് ചെയ്താൽ നികുതി\nവരുമോ?', [('A', 'wide', 'രാഹുലേ, വിലയും വിപണി മൂല്യവും തമ്മിലുള്ള വ്യത്യാസം വരുമാനമാണ്.'), ('V', 'V', 'നേഹ, ഈ തുകയ്ക്ക് ശമ്പളമായി നികുതി നൽകേണ്ടി വരും.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ക്യാപിറ്റൽ ഗെയ്ൻസ് ടാബ് വരുന്നത്?'), ('V', 'wide', 'ആ ഓഹരികൾ പിന്നീട് വിൽക്കുമ്പോഴാണ് അത് ബാധകമാകുന്നത്.')],
 'എക്സർസൈസ് ചെയ്യുമ്പോൾ ശമ്പള\nനികുതി; വിൽക്കുമ്പോൾ\nക്യാപിറ്റൽ ഗെയ്ൻസ്.', topics.CTAS['esop'][1], theme='faq',
 cap_ml='ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോഴും പിന്നീട് വിൽക്കുമ്പോഴും ഉള്ള നികുതി ഘടന എങ്ങനെയാണെന്ന് അറിയാമോ? സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Tax applies at exercise as salary perquisite, and later as capital gains on sale. Share your thoughts.',
 cap_mg='Option exercise cheythaal nikuthi varumo? Salary tax and capital gains apply.')


# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivt241', 'build_first', 'A', 'metro', '3 കാര്യം: വാല്യുവേഷൻ', [('A', 'wide', 'കിരണേ, വരുമാനമില്ലാത്ത സ്റ്റാർട്ടപ്പുകൾക്ക്?'), ('V', 'V', 'അഞ്ജലീ, വാല്യുവേഷൻ എങ്ങനെ കാണും?'), ('A', 'A', 'പ്രൊജക്ഷൻസും മാർക്കറ്റും നോക്കണം.'), ('V', 'wide', 'ഇത് ഒരു ഡേറ്റിലേക്കുള്ളതാണ്.')],
 'ബിസിനസ് മാറുന്നതനുസരിച്ച്\nവാല്യുവേഷൻ മാറും.', topics.CTAS['idea'][0], theme='tip',
 cap_ml='വരുമാനമില്ലാത്ത സ്റ്റാർട്ടപ്പുകളുടെ വാല്യുവേഷൻ എങ്ങനെയാണ് കണക്കാക്കുന്നത്? ഈ പ്രധാന വിവരങ്ങൾ അറിയുക.',
 cap_en='How is the valuation of pre-revenue startups calculated? Know these key details.',
 cap_mg='Varumanamillatha startups-nte valuation enganeyaanu kanakkakkunnathu? Ee pradhana vivarangal ariyuka.')


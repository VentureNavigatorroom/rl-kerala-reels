# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd179', 'app_idea', 'B', 'classroom', 'ഡൊമെയ്ൻ നെയിം സ്വന്തം പേരിൽ അല്ലേ?', [('A', 'wide', 'ആദർശേ, വെബ്സൈറ്റിന്റെ ഡൊമെയ്ൻ വേറെ ആരുടെയോ പേരിലാണ്.'), ('V', 'V', 'നിമ്മീ, ഡെവലപ്പറുടെ പേരിൽ ഡൊമെയ്ൻ രജിസ്റ്റർ ചെയ്താൽ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'നാളെ ഡെവലപ്പറെ കിട്ടിയില്ലെങ്കിൽ സൈറ്റ് നഷ്ടപ്പെടും.'), ('V', 'wide', 'അഡ്മിൻ ആക്സസും ഡൊമെയ്നും നിങ്ങളുടെ പേരിൽ തന്നെ വേണം.')],
 'സ്വന്തം പേരിൽ ഡൊമെയ്ൻ\nബിസിനസ് സുരക്ഷിതം.', topics.CTAS['web'][0], theme='faq',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റിന്റെ ഡൊമെയ്ൻ, കോഡ്, അഡ്മിൻ ആക്സസ് എന്നിവയെല്ലാം നിങ്ങളുടെ സ്വന്തം പേരിൽ തന്നെ രജിസ്റ്റർ ചെയ്യുക.',
 cap_en='Make sure your website domain, code, and admin access are registered in your own business name.',
 cap_mg='Website domain, code, admin access ellam ningalude peril thanne register cheyyuka.')


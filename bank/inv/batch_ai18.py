# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd136', 'cofounder_split', 'A', 'metro', 'ഷെയർ കൈമാറാൻ നിയമങ്ങൾ ഉണ്ടോ?', [('A', 'wide', 'കിരണേ, എന്റെ ഷെയർ ഞാൻ മറ്റൊരാൾക്ക് കൊടുക്കും.'), ('V', 'V', 'അഞ്ജലീ, അത് കമ്പനിയുടെ നിയമങ്ങൾ അനുസരിച്ചാണോ?'), ('A', 'A', 'അതൊക്കെ ആര് നോക്കുന്നു.'), ('V', 'wide', 'ആർട്ടിക്കിൾസിൽ വ്യവസ്ഥകൾ ഉണ്ടാകണം.')],
 'ഓഹരി കൈമാറ്റം\nചട്ടങ്ങൾക്ക് വിധേയമാണ്.', topics.CTAS['inv'][0], theme='crm',
 cap_ml='ഷെയറുകൾ കൈമാറുന്നതിന് കമ്പനിയുടെ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ വ്യക്തമായ നിബന്ധനകൾ ഉണ്ടായിരിക്കണം. അല്ലെങ്കിൽ നിയമപരമായ പ്രശ്നങ്ങൾ വരാം.',
 cap_en='Share transfers must follow the limits and rules written into the articles of association. Check your company documents before making changes.',
 cap_mg='Shares transfer cheyyumbol company-ude rules and articles of association anusarichu mathram cheyyuka.')

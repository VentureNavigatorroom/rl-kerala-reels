# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd060', 'freelancer_itr', 'A', 'rooftop', 'ഐ.ടി.ആർ വൈകിയാൽ എത്രയാണ് ലേറ്റ് ഫീ?', [('A', 'wide', 'ശ്യാമേ, വരുമാന കണക്കുകൾ വൈകിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആര്യേ, വൈകി ഫയൽ ചെയ്താൽ ലേറ്റ് ഫീ നൽകേണ്ടി വരും.'), ('A', 'A', 'വരുമാനത്തിന്റെ അളവനുസരിച്ച് തുക മാറും.'), ('V', 'wide', 'കൃത്യസമയത്ത് ഐ.ടി.ആർ നൽകുന്നതാണ് നല്ലത്.')],
 'വൈകാതെ നൽകൂ\nലേറ്റ് ഫീ ഒഴിവാക്കൂ', topics.CTAS['acc'][0], theme='faq',
 cap_ml='വരുമാന നികുതി റിട്ടേൺ വൈകിപ്പിച്ചാൽ ലേറ്റ് ഫീ നൽകേണ്ടി വരും. ഇത് ഒഴിവാക്കാൻ കൃത്യസമയത്ത് ഫയൽ ചെയ്യുക. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Filing your income tax returns late attracts a late fee. Send this reel to a friend who needs to file ITR on time.',
 cap_mg='ITR vaykiyal late fee varum. Send this reel to your friend who needs to file tax returns soon.')

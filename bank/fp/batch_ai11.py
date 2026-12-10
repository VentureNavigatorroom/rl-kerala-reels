# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd062', 'investor_pitch', 'B', 'office', 'ബാങ്ക് ലോണിന് പ്രൊജക്ഷൻ ചോദിച്ചു.\nകണക്ക് എവിടെ കൊടുക്കും?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ വർഷം മാസം തോറും കണക്ക് വേണം.'), ('V', 'V', 'നേഹ, മൂന്ന് വർഷത്തേക്കല്ലേ പ്രൊജക്ഷൻ?'), ('A', 'A', 'അതെ, വരുമാനവും ചെലവും കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'യഥാർത്ഥ കണക്കുകൾ മാത്രം നൽകുക.')],
 'കൃത്യമായ കണക്കുകൾ\nവിശ്വാസം തരും.', topics.CTAS['fp'][0], theme='crm',
 cap_ml='ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend.',
 cap_mg='Ee reel ningalude koottukaranu ayach kodukkoo.')

duo('fpd063', 'grant_application', 'A', 'rooftop', 'ഗ്രാന്റ് പാനൽ ചോദിച്ചു,\nബ്രേക്ക് ഈവൻ എപ്പോഴാകും?', [('A', 'wide', 'ശ്യാമേ, ക്യാഷ് ഫ്ലോയും പി ആൻഡ് എല്ലും കൊടുത്തു.'), ('V', 'V', 'ആര്യേ, നമ്പർ കൂടുതൽ കാണിച്ചാൽ പ്രശ്നമാണോ?'), ('A', 'A', 'വളരെ കൃത്യമായിരിക്കണം, ഇല്ലെങ്കിൽ വിശ്വാസം പോകും.'), ('V', 'wide', 'ട്രാക്ഷനുമായി ബന്ധപ്പെട്ടതായിരിക്കണം.')],
 'യഥാർത്ഥ കണക്കുകൾ\nപാനലിന് വേണം.', topics.CTAS['fp'][0], theme='new',
 cap_ml='ഈ റീൽ ഗ്രാന്റിനായി ശ്രമിക്കുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend trying for a grant.',
 cap_mg='Ee reel grant-inayi sramikkunna koottukaranu ayach kodukkoo.')

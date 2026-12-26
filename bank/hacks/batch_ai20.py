# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd079', 'proprietor', 'B', 'office', 'ഹോം ബേക്കറി തുടങ്ങുമ്പോൾ ആളുകളോട്\nചോദിച്ചോ?', [('A', 'wide', 'രാഹുലേ, ആളുകളോട് ചോദിക്കാതെ സ്റ്റോക്ക് വാങ്ങി വലിയ കടമായി.'), ('V', 'V', 'നേഹ, വിപണിയിൽ ആവശ്യക്കാരില്ലാത്തതുകൊണ്ടാണോ?'), ('A', 'A', 'സിബി ഇൻസൈറ്റ്സിന്റെ പഠനത്തിൽ നാൽപ്പത്തിരണ്ട് ശതമാനം പരാജയകാരണം വിപണി ആവശ്യമില്ലാത്തതാണ്.'), ('V', 'wide', 'തുടങ്ങും മുൻപ് യഥാർത്ഥ കസ്റ്റമറോട് സംസാരിക്കുക.')],
 'ആവശ്യമറിഞ്ഞ് മാത്രം\nഉൽപ്പന്നം ഇറക്കുക', topics.CTAS['hacks'][1], theme='new',
 cap_ml='കൊച്ചിയിലെ ഹോം ബേക്കർ ഉൽപ്പന്നം ഉണ്ടാക്കും മുൻപ് വിപണി പരിശോധിക്കണം. സിബി ഇൻസൈറ്റ്സ് പഠനം ഇത് വ്യക്തമാക്കുന്നു. കസ്റ്റമർ ആവശ്യമുണ്ടോ എന്ന് എങ്ങനെ അറിയാം?',
 cap_en='A Kochi home baker should check the market before making products. CB Insights research shows why. How do you test customer demand?',
 cap_mg='Kochiyile home baker product undakkum munp market parisodhikkanam. CB Insights study ithu vyakthamakkunnu.')

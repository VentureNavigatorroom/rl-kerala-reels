# acc: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd184', 'nil_filer', 'B', 'gym', 'പോർട്ടൽ ബ്ലോക്ക്. \nമൂന്ന് വർഷം. \nഎന്ത് ചെയ്യും?', [('A', 'wide', 'ജസ്റ്റിനേ, 2025 ജൂലൈ മുതൽ മൂന്ന് വർഷം കഴിഞ്ഞ റിട്ടേൺ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യുന്നു. എന്ത് ചെയ്യും?'), ('V', 'V', 'റിയാ, അത് ശരിയാ. മൂന്ന് വർഷത്തിന് ശേഷം പോർട്ടൽ തുറക്കില്ല. ഇത് ഓർക്കുക.'), ('A', 'A', 'പഴയ റിട്ടേണുകൾ നൽകാനായിരുന്നു പോയതെങ്കിൽ, മറ്റ് വഴികൾ ഉണ്ട്. വിദഗ്ദരോട് ചോദിക്കുക.'), ('V', 'wide', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ, പോർട്ടൽ ഇല്ല.')],
 'മൂന്ന് വർഷം ശരി. \nപോർട്ടൽ ബ്ലോക്ക്.', topics.CTAS['acc'][1], theme='crm',
 cap_ml='2025 ജൂലൈ മുതൽ മൂന്ന് വർഷം കഴിഞ്ഞ GST റിട്ടേൺ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യുന്നു. ഇത് അറിയാത്തവർക്ക് പ്രശ്നങ്ങൾ ഉണ്ടാകാം. നിങ്ങൾക്ക് പഴയ റിട്ടേണുകൾ ഫയൽ ചെയ്യാൻ പറ്റിയോ?',
 cap_en='From July 2025, the portal blocks GST returns older than three years. This can cause issues for those unaware. Were you able to file your old returns?',
 cap_mg='2025 July muthal munnu varsham kazhinja GST return portal block cheyyunnu. Ith ariyatha varkku prashnangal undaanam. Ninnukkum pelayy returns file cheyyaan pattiyao?')


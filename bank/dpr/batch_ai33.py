# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd336', 'pmegp_dpr', 'B', 'library', 'പദ്ധതി റിപ്പോർട്ടിലെ മാർജിൻ മണി\nഎന്താണ്?', [('A', 'wide', 'അനൂപേ, ലോൺ തുകയിൽ പ്രൊമോട്ടർ മുടക്കേണ്ട സ്വന്തം വിഹിതമാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് ബാങ്ക് ലോണിനൊപ്പം പ്രൊജക്ട് റിപ്പോർട്ടിൽ കാണിക്കണോ?'), ('A', 'A', 'അതെ, പദ്ധതി ചിലവിന്റെ ഭാഗമായി ഇത് കൃത്യമായി ചേർക്കണം.'), ('V', 'wide', 'മീൻസ് ഓഫ് ഫിനാൻസിൽ ഇത് പ്രധാനപ്പെട്ട ഒരു ഘട്ടമാണ്.')],
 'സ്വന്തം മുതൽ മുടക്ക്\nറിപ്പോർട്ടിൽ വ്യക്തമാക്കുക', topics.CTAS['dpr'][0], theme='faq',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിൽ മാർജിൻ മണി എങ്ങനെയാണ് കണക്കാക്കുന്നത്? സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='How is margin money calculated in a project report? Clear your doubts by commenting below.',
 cap_mg='Project reportil margin money enganeyanu kanakkakkunnathu? Samshyangal comment cheyyoo.')

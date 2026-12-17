# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd252', 'term_loan', 'B', 'office', 'ബാങ്ക് ലോണിന് ഡി.പി.ആർ ചോദിച്ചോ?', [('A', 'wide', 'രാഹുലേ, ലോൺ ചോദിച്ചപ്പോൾ ബാങ്ക് പ്രൊജക്ട് റിപ്പോർട്ട് ചോദിച്ചു.'), ('V', 'V', 'നേഹ, പ്രൊജക്ട് റിപ്പോർട്ടിൽ എന്തൊക്കെയാണ് ഉണ്ടാകേണ്ടത്?'), ('A', 'A', 'പ്രൊമോട്ടറുടെ വിവരങ്ങളും മാർക്കറ്റ് സാധ്യതയും.'), ('V', 'wide', 'ബാങ്കിന് മുന്നിൽ ബിസിനസ് വ്യക്തമാക്കുന്ന രേഖയാണിത്.')],
 'കൃത്യമായ കണക്കുകൾ\nബാങ്കിൽ നൽകുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Important points to remember when preparing a project report for bank loans. Share this with others.',
 cap_mg='Bank loan-ayi project report തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.')

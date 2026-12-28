# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd266', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് DPR ചോദിച്ചപ്പോൾ\nആശയക്കുഴപ്പത്തിലാണോ?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിനായി പ്രൊജക്ട് റിപ്പോർട്ട് ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹ, ഇതിൽ എന്തൊക്കെ വിവരങ്ങൾ ആണ് ഉൾപ്പെടുത്തേണ്ടത്?'), ('A', 'A', 'ബിസിനസ് പ്ലാൻ, ചെലവുകൾ, വിപണി സാധ്യത എന്നിവ വേണം.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ നൽകിയാൽ ലോൺ നടപടികൾ എളുപ്പമാകും.')],
 'കൃത്യമായ വിവരങ്ങൾ നൽകുക\nബാങ്ക് ലോൺ എളുപ്പമാക്കൂ', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിന് ആവശ്യമായ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുന്നത് എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='Learn how to prepare a detailed project report for bank loans.',
 cap_mg='Bank loaninu ulla project report eppadi thayarakkanam ennariyuka.')

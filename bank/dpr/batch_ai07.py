# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd241', 'term_loan', 'B', 'office', 'ബാങ്ക് ലോണിന് DPR ചോദിച്ചോ?', [('A', 'wide', 'രാഹുലേ, ബാങ്കിൽ ലോണിന് കൊടുത്തപ്പോൾ ഡി.പി.ആർ വേണം എന്ന് പറഞ്ഞു.'), ('V', 'V', 'നേഹ, അതെന്താ സാധനം എന്ന് അറിയാമോ?'), ('A', 'A', 'ബിസിനസ് പ്ലാനും കണക്കുകളും അടങ്ങിയ വിശദമായ പ്രൊജക്ട് റിപ്പോർട്ട് ആണ്.'), ('V', 'wide', 'ബാങ്കിന് മുന്നിൽ ബിസിനസ് അവതരിപ്പിക്കാൻ ഇത് വേണം.')],
 'ഡി.പി.ആർ തയ്യാറാക്കുമ്പോൾ\nകണക്കുകൾ കൃത്യമായിരിക്കണം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിന് പ്രൊജക്ട് റിപ്പോർട്ട് എന്തിനാണ് എന്ന് നോക്കാം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Why banks ask for a Detailed Project Report for loans. Drop your questions below.',
 cap_mg='Bank loaninu project report enthinaannu nokkaam. Ningalude sanchayangal comment cheyyoo.')

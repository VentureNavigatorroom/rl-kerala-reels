# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd301', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് ഡി.പി.ആർ നിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിനായി അപേക്ഷിക്കുമ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'നേഹ, ഇതിൽ എന്തൊക്കെ വിവരങ്ങളാണ് പ്രധാനമായും ഉണ്ടാകേണ്ടത്?'), ('A', 'A', 'പ്രൊമോട്ടറുടെ വിവരങ്ങളും ബിസിനസ് പ്ലാനും ചെലവുകളും ഇതിലുണ്ട്.'), ('V', 'wide', 'ബാങ്കുകൾക്ക് ബോധ്യപ്പെടുന്ന രീതിയിൽ കൃത്യമായ കണക്കുകൾ നൽകണം.')],
 'കൃത്യമായ കണക്കുകൾ\nലോണിന് പ്രധാനം', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. പ്രൊമോട്ടറും ബിസിനസ് പ്ലാനും ഇതിൽ വ്യക്തമാക്കണം. ബിസിനസ് സംബന്ധമായ സംശയങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Learn about preparing a detailed project report for bank loans. Include promoter details and business plans clearly. Comment your questions below.',
 cap_mg='Bank loaninu project report thayarakkunnathu enganeyannekkanam. Business plans clear aayi nalkuka. Samshayangal comment cheyyoo.')

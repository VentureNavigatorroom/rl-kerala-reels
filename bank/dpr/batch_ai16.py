# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd267', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് ഡി.പി.ആർ എന്തുകൊണ്ട്\nനിർബന്ധം?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിനായി പ്രൊജക്ട് റിപ്പോർട്ട് ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹ, ഇതിൽ എന്തൊക്കെ വിവരങ്ങൾ ഉണ്ടാകണം?'), ('A', 'A', 'ബിസിനസ് പ്ലാൻ, ചെലവുകൾ, വിപണി സാധ്യതകൾ എന്നിവ.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ നൽകിയാൽ നടപടികൾ എളുപ്പമാകും.')],
 'കൃത്യമായ കണക്കുകൾ\nബാങ്കിന് പ്രധാനം', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് ഡി.പി.ആർ എങ്ങനെയെന്ന് നോക്കാം. ശരിയായ വിവരങ്ങൾ നൽകുന്നത് പ്രയോജനം ചെയ്യും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Understand why DPR is needed for bank loans. Share this with someone who needs it.',
 cap_mg='Bank loaninu DPR engane ennu nokkam. Share cheyyoo.')

duo('dpd270', 'expansion', 'B', 'metro', 'ബിസിനസ് വിപുലീകരണത്തിന് ഡി.പി.ആർ\nഎന്തിന്?', [('A', 'wide', 'കിരണേ, രണ്ടാമത്തെ ബ്രാഞ്ച് തുടങ്ങാൻ ഫണ്ട് ആവശ്യമുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ബാങ്ക് കൃത്യമായ കണക്കുകൾ ചോദിക്കുന്നു.'), ('A', 'A', 'പുതിയ നിക്ഷേപവും തിരിച്ചടവും അതിൽ കാണിക്കണം.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ സംശയങ്ങൾ ഒഴിവാക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ\nവിശ്വാസ്യത നൽകും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബിസിനസ് വിപുലീകരണത്തിന് പ്രോജക്ട് റിപ്പോർട്ട് എങ്ങനെയെന്ന് അറിയുക. ഈ വീഡിയോ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how DPR helps in business expansion. Send this to a friend who is expanding.',
 cap_mg='Business expansioninu DPR engane sahayamakkum ennu ariyu. Share cheyyoo.')

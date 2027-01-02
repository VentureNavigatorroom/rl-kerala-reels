# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('dpd358', 'pmegp_dpr', 'B', 'library', 'PMEGP അപേക്ഷ ഇപ്പോൾ താൽക്കാലികമായി\nനിർത്തി', [('A', 'wide', 'അനൂപേ, പുതിയ യൂണിറ്റിന് PMEGP സ്കീമിൽ അപേക്ഷിക്കാൻ നോക്കിയപ്പോൾ പോർട്ടൽ കിട്ടുന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് താൽക്കാലികമായി നിർത്തി വെച്ചിരിക്കുകയല്ലേ.'), ('A', 'A', 'എന്നാൽ ബാങ്ക് ലോണിനായി പ്രൊജക്ട് റിപ്പോർട്ടും മുദ്ര ലോണും പ്ലാൻ ചെയ്യാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം')],
 'സ്കീം താൽക്കാലികം ആണ്\nറിപ്പോർട്ട് തയ്യാറാക്കി വെക്കൂ', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='PMEGP സ്കീം മാറ്റങ്ങൾ അറിയുക.',
 cap_en='Know the PMEGP scheme updates.',
 cap_mg='PMEGP scheme maatangal ariyuka.')

duo('dpd362', 'term_loan', 'A', 'metro', 'പ്രൊജക്ട് റിപ്പോർട്ടിലെ വായ്പാ\nതിരിച്ചടവ് ശേഷി', [('A', 'wide', 'കിരണേ, ബാങ്ക് മാനേജർ പ്രൊജക്ട് റിപ്പോർട്ടിലെ DSCR നോക്കി.'), ('V', 'V', 'അഞ്ജലീ, അതെന്താണെന്ന് അറിയാമോ?'), ('A', 'A', 'ബിസിനസ് ലാഭം കിട്ടി ലോൺ തിരിച്ചടക്കാൻ പറ്റുമോ എന്ന് നോക്കുന്ന കണക്കാണിത്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം')],
 'തിരിച്ചടവ് ശേഷി അറിയാൻ\nDSCR കണക്കുകൾ സഹായിക്കും', topics.CTAS['dpr'][1], theme='new',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിലെ DSCR എന്താണെന്ന് അറിയുക.',
 cap_en='Know what DSCR is in a project report.',
 cap_mg='Project reportile DSCR enthanennu ariyuka.')

# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

toon('dpx13', 'pmegp_dpr', 'B', {'A': 'ജോബി', 'B': 'അമ്മൂമ്മ'}, 'DSCR എന്താണ്?\nബാങ്ക് എങ്ങനെ പരിശോധിക്കും?', [('A', 'അമ്മൂമ്മേ, ഈ DSCR എന്ന് വെച്ചാൽ എന്താണ്?'), ('B', 'അനഘേ, ലോൺ തിരിച്ചടയ്ക്കാൻ ബിസിനസിന് കഴിയുമോ എന്ന് നോക്കുന്ന കണക്കാണിത്.'), ('A', 'ഇത് ബാങ്ക് എങ്ങനെയാണ് പരിശോധിക്കുന്നത്?'), ('B', 'ലാഭവും തിരിച്ചടവും തമ്മിലുള്ള അനുപാതമാണിത്.')],
 {'title': 'DSCR പരിശോധന', 'rows': [('ലക്ഷ്യം', 'തിരിച്ചടവ് ശേഷി'), ('പരിശോധന', 'ബാങ്ക് നോക്കുന്നത്'), ('അനുപാതം', 'ലാഭവും തിരിച്ചടവും')], 'total': ('പ്രധാന മാപിനി', 'DSCR കണക്ക്')},
 ['DSCR വഴി തിരിച്ചടവ് ശേഷി പരിശോധിക്കുക.', 'ബാങ്ക് മാനദണ്ഡങ്ങൾ പാലിക്കുക.'],
 'കൃത്യമായ കണക്കുകൾ നൽകുക,\nലോൺ നടപടികൾ എളുപ്പമാക്കുക.', topics.CTAS['dpr'][1], mentor='B', series='ജോബിയുടെ ലോൺ ഫയൽ', ep=13, next='CMA ഡാറ്റയെക്കുറിച്ച് അറിയാം', scene='shop', theme='faq',
 cap_ml='ജോബിയുടെ ലോൺ ഫയൽ, എപ്പിസോഡ് 13: DSCR എന്നാൽ എന്താണെന്നും ബാങ്ക് ഇത് എങ്ങനെ പരിശോധിക്കുന്നുവെന്നും അറിയാം. ലോൺ തിരിച്ചടയ്ക്കാൻ ബിസിനസിന് കഴിയുമോ എന്ന് ബാങ്ക് നോക്കുന്ന പ്രധാന മാപിനിയാണിത്. കൂടുതൽ അറിയാൻ DPR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Jobiyude Loan File, episode 13: Understand DSCR and how banks check your loan repayment capacity. Comment DPR to learn more.',
 cap_mg='Jobiyude Loan File, episode 13: DSCR-um bank-um engane parishodikkunnu ennu ariyan comment cheyyoo DPR.')


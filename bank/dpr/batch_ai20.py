# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd282', 'pmegp_dpr', 'A', 'library', 'PMEGP പുതിയ അപേക്ഷകൾ നിലവിൽ ലഭ്യമല്ല', [('A', 'wide', 'അനൂപേ, പുതിയ അപേക്ഷകൾ തൽക്കാലം നൽകാൻ സാധിക്കില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ ഇതിനായി പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാമല്ലോ.'), ('A', 'A', 'പദ്ധതിയുടെ അടുത്ത ഘട്ടത്തിനായി ഇപ്പോൾ തയ്യാറെടുക്കാം.'), ('V', 'wide', 'ബാങ്കുകളിൽ മുദ്ര ലോണിനെക്കുറിച്ചും അന്വേഷിക്കാവുന്നതാണ്.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nതയ്യാറായിരിക്കുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ലെങ്കിലും പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാം. മുദ്ര ലോണിനെക്കുറിച്ച് ബാങ്കിൽ ചോദിച്ചു നോക്കൂ. ഈ വിവരം ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='PMEGP fresh applications are paused, but you can keep your project report ready. Check with banks about Mudra loans. Send this to a friend.',
 cap_mg='PMEGP puthiya abpekshakal thalkalam labhyamallengilum project report thayaraki vekkam. Mudra loaninekkurichu bankil chodichu nokku. Ee vivaram oru suhruthinu ayachu kodukku.')


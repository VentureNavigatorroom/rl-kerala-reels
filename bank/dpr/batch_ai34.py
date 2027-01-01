# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd337', 'pmegp_dpr', 'A', 'library', 'PMEGP പുതിയ അപേക്ഷകൾ നിലവിൽ\nതടസ്സപ്പെട്ടിരിക്കുന്നു', [('A', 'wide', 'അനൂപേ, പുതിയ അപേക്ഷകൾ ഇപ്പോൾ പോർട്ടലിൽ സ്വീകരിക്കുന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ പദ്ധതി നിർത്തിയിട്ടില്ല, പുതിയ മാർഗ്ഗനിർദ്ദേശം വരും.'), ('A', 'A', 'ഈ സമയംകൊണ്ട് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക.'), ('V', 'wide', 'മറ്റുള്ള ലോൺ സാധ്യതകളെക്കുറിച്ച് ബാങ്കിൽ ചോദിക്കുക.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nവെക്കുക അവസരം വരുമ്പോൾ\nഉപയോഗിക്കാം', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ല. ഈ സമയം പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കാൻ ഉപയോഗിക്കുക.',
 cap_en='PMEGP new applications are paused currently. Use this time to prepare your project report.',
 cap_mg='PMEGP puthiya abpekshakal tharkkalam labhyamalla. Ee samayam project report thayarakkan upayogikkuka.')

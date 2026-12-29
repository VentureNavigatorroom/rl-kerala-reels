# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd273', 'pmegp_dpr', 'B', 'library', 'PMEGP സ്കീമിലെ പുതിയ മാറ്റം', [('A', 'wide', 'അനൂപേ, പുതിയ അപേക്ഷകൾ ഇപ്പോൾ തൽക്കാലം ലഭ്യമല്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാമല്ലോ.'), ('A', 'A', 'ബാങ്കിൽ മുദ്ര ലോണിനെക്കുറിച്ചും അന്വേഷിക്കാവുന്നതാണ്.'), ('V', 'wide', 'പദ്ധതിയുടെ പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ ഉടൻ വരും.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nതയ്യാറായി ഇരിക്കുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP സ്കീമിൽ പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ല. റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='New PMEGP applications are paused for now. Keep your report ready. Send this information to friends.',
 cap_mg='PMEGP scheme-il puthiya application ippo kittilla. Report ready aakki vekkuka. Indha information friendukku send cheyyu.')

duo('dpd274', 'expansion', 'B', 'home', 'ബിസിനസ് വിപുലീകരണത്തിന് ഡി.പി.ആർ\nപ്രധാനം', [('A', 'wide', 'അരുണേ, രണ്ടാമത്തെ ബ്രാഞ്ച് തുടങ്ങുമ്പോൾ പ്ലാൻ വേണം.'), ('V', 'V', 'സ്നേഹേ, ബാങ്കിന് നൽകാൻ പ്രൊജക്ട് റിപ്പോർട്ടും ആവശ്യമാണ്.'), ('A', 'A', 'കണക്കുകൾ കൃത്യമായി നൽകാൻ ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'മൊത്തത്തിലുള്ള ചെലവുകൾ വ്യക്തമാക്കണം.')],
 'വിപുലീകരണത്തിന്\nപദ്ധതി അത്യന്താപേക്ഷിതം', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബിസിനസ് വിപുലീകരണത്തിന് ഡി.പി.ആർ എങ്ങനെ തയ്യാറാക്കണം എന്ന് മനസ്സിലാക്കൂ. കമന്റ് ചെയ്ത് ചോദിക്കൂ.',
 cap_en='Understand how to prepare a DPR for business expansion. Ask by commenting.',
 cap_mg='Business expansion-nu DPR eppadi prepare cheyyanam ennu manassilakkuka. Comment cheythu chodikkuka.')

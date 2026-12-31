# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd329', 'pmegp_dpr', 'A', 'library', 'PMEGP സ്കീമിൽ അപേക്ഷിക്കാൻ\nനോക്കുമ്പോൾ', [('A', 'wide', 'അനൂപേ, PMEGP പുതിയ അപേക്ഷകൾ ഇപ്പോൾ പോർട്ടലിൽ ലഭ്യമല്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്കിൽ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കേണ്ടതില്ലേ?'), ('A', 'A', 'റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുന്നത് പിന്നീട് ഗുണം ചെയ്യും.'), ('V', 'wide', 'മുദ്ര ലോണുകൾക്കോ മറ്റ് സ്കീമുകൾക്കോ ഇത് ഉപയോഗിക്കാം.')],
 'പദ്ധതികൾ തയ്യാറായിരിക്കട്ടെ\nഅവസരം വരുമ്പോൾ ഉപയോഗിക്കാം', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='PMEGP അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ലെങ്കിലും പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുന്നത് എങ്ങനെ സഹായിക്കും? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even though PMEGP applications are paused, how does having a project report ready help? Send this to someone who needs to know.',
 cap_mg='PMEGP applications paused ആണെങ്കിലും project report തയ്യാറാക്കി വെക്കുന്നത് എങ്ങനെ സഹായിക്കും? Send this to a friend.')

duo('dpd333', 'term_loan', 'B', 'metro', 'ബാങ്ക് ലോണിന് ഒരൊറ്റ റിപ്പോർട്ട്\nമതിയോ?', [('A', 'wide', 'കിരണേ, ബാങ്കിനും സ്കീമിനും ഒരേ പ്രൊജക്ട് റിപ്പോർട്ട് നൽകാം.'), ('V', 'V', 'അഞ്ജലീ, എന്നാൽ ഓരോ സ്ഥാപനത്തിന്റെയും ഫോർമാറ്റുകൾ മാറാറുണ്ട്.'), ('A', 'A', 'ബാങ്കിന്റെ ചെക്ക്ലിസ്റ്റ് പരിശോധിച്ച ശേഷം നൽകുക.'), ('V', 'wide', 'എല്ലാ നമ്പറുകളും എല്ലാ രേഖകളിലും ഒരേപോലെ ഇരിക്കണം.')],
 'ചെക്ക്ലിസ്റ്റ് പരിശോധിച്ച്\nചെയ്യുക അനുമതി ലഭിക്കാൻ\nഎളുപ്പമാണ്', topics.CTAS['dpr'][1], theme='new',
 cap_ml='ഒരൊറ്റ പ്രൊജക്ട് റിപ്പോർട്ട് വിവിധ ആവശ്യങ്ങൾക്ക് ഉപയോഗിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?',
 cap_en='What should you keep in mind when using a single project report for multiple purposes?',
 cap_mg='Single project report പല ആവശ്യങ്ങൾക്ക് ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ?')

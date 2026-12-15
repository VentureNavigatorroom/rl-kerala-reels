# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd046', 'client_deal', 'A', 'classroom', 'കരാർ തീർന്നിട്ട്\nമാസങ്ങൾ കഴിഞ്ഞു', [('A', 'wide', 'ആദർശേ, പഴയ കരാർ വെച്ചാണ് ഇപ്പോഴും പണി.'), ('V', 'V', 'നിമ്മീ, അതിൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('A', 'A', 'കാലാവധി കഴിഞ്ഞ കരാറിന് വിലയില്ല.'), ('V', 'wide', 'പുതിയ നിബന്ധനകൾ വെച്ച് പുതുക്കണം.')],
 'പുതിയ കരാർ,\nസുരക്ഷിതമായ തുടക്കം.', topics.CTAS['contract'][0], theme='crm',
 cap_ml='കാലാവധി കഴിഞ്ഞ കരാറുകൾ വീണ്ടും പുതുക്കാതെ മുന്നോട്ട് പോകുന്നത് വലിയ റിസ്കാണ്. ഓരോ വർഷവും പുതിയ വ്യവസ്ഥകൾ വെച്ച് കരാർ പുതുക്കുക. ഈ വിവരം ഒരു ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Continuing work on expired contracts without renewal is a huge risk. Always update agreements timely. Send this to a friend running a venture.',
 cap_mg='Expiry kazhinja contract vechu munnottu pokaruth. Pudhiya agreement vekkuka. Oru business cheyyunna friendinu ithu send cheyyuka.')


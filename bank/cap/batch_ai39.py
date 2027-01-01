# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd297', 'messy_shares', 'B', 'library', 'പുതിയ നിക്ഷേപം വരുമ്പോൾ ഷെയർ കണക്ക്\nതെറ്റുമോ?', [('A', 'wide', 'അനൂപേ, ഓരോ പുതിയ റൗണ്ടിലും പഴയ ആളുകളുടെ ശതമാനം കുറയും.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് എന്ത് ചെയ്യും?'), ('A', 'A', 'ഡൈല്യൂഷൻ കൃത്യമായി കണക്കാക്കി ക്യാപ് ടേബിൾ മാറ്റണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കണക്കുകൾ ആകെ குழപ്പമാകും.')],
 'ഓരോ റൗണ്ടും\nശ്രദ്ധിച്ച് ചെയ്യുക', topics.CTAS['cap'][1], theme='crm',
 cap_ml='പുതിയ നിക്ഷേപങ്ങൾ വരുമ്പോൾ ഡൈല്യൂഷൻ കാരണം പഴയ ഓഹരി ഉടമകളുടെ ശതമാനം കുറയും. അത് ക്യാപ് ടേബിളിൽ വ്യക്തമായി കാണിക്കണം.',
 cap_en='Every new round causes dilution, reducing existing holders percentage in the cap table.',
 cap_mg='Puthiya nakshepam varumbol dilution karanam shares kurayum, ithu cap table il kanikkanam.')

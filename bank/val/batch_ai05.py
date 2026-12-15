# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd036', 'partner_exit', 'A', 'rooftop', 'പാർട്ണർ പോകുമ്പോൾ വാല്യുവേഷൻ മാറ്റണോ?', [('A', 'wide', 'ശ്യാമേ, കമ്പനി വിട്ട് ഒരാൾ പോകുമ്പോൾ തർക്കം വരാം.'), ('V', 'V', 'ആര്യേ, അതിന് എന്ത് ചെയ്യും?'), ('A', 'A', 'കൃത്യമായ വാല്യുവേഷൻ നോക്കണം.'), ('V', 'wide', 'പഴയ കണക്ക് വെച്ച് മുന്നോട്ട് പോകാൻ പറ്റില്ല.')],
 'പാർട്ണർ മാറുമ്പോൾ\nകണക്കുകൾ തീർക്കണം.', topics.CTAS['val'][1], theme='crm',
 cap_ml='ഒരു പാർട്ണർ ബിസിനസ് വിട്ട് പോകുമ്പോൾ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ എങ്ങനെ ഒഴിവാക്കാം? വാല്യുവേഷൻ ഇതിൽ എങ്ങനെ സഹായിക്കുന്നു? കമന്റ് ചെയ്യൂ.',
 cap_en='How to avoid issues when a partner leaves the business? How does valuation help here? Comment below.',
 cap_mg='ഒരു പാർട്ണർ ബിസിനസ് വിട്ട് പോകുമ്പോൾ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ എങ്ങനെ ഒഴിവാക്കാം? വാല്യുവേഷൻ ഇതിൽ എങ്ങനെ സഹായിക്കുന്നു? കമന്റ് ചെയ്യൂ.')

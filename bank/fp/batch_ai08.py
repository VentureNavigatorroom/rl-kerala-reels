# fp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpt048', 'bank_loan', 'A', 'metro', '3 കാര്യം: ബാങ്കിനെ വിശ്വസിക്കാൻ', [('A', 'wide', 'കിരണേ, പ്രോജექ്റ്റ് റിപ്പോർട്ടിൽ 3 വസ്തുക്കൾ കുറച്ചാൽ ഫയൽ തിരസ്ക്കിക്കും.'), ('V', 'V', 'അഞ്ജലീ, ആദ്യ വർഷം മാസം തോറും. മൂന്നാം വർഷം വരെ വർഷം തോറും.'), ('A', 'A', 'വരുമാനം, ചെലവ്, ബ്രേക്ക് ഇവൺ. ഈ മൂന്ന് കോളങ്ങൾ കൃത്യം.'), ('V', 'wide', 'അനുമാനങ്ങൾ എഴുതി വെക്കുമ്പോൾ മാത്രം വിശ്വാസം.')],
 'മാസം തോറും കണക്ക് കാണിക്കൂ.\nഅനുമാനം വെളിപ്പെടുത്തൂ.', topics.CTAS['fp'][0], theme='tip',
 cap_ml='ബാങ്ക് ലോൺ അപേക്ഷകളിൽ ആദ്യ വർഷം മാസം തോറും, തുടർന്ന് വർഷം തോറും കണക്കുകൾ കാണിക്കുക. വരുമാനം, ചെലവ്, ബ്രേക്ക് ഇവൺ എന്നിവ വ്യക്തമായി എഴുതുക. നിങ്ങളുടെ പ്രൊജക്ഷൻ ഫയൽ തയ്യാറാക്കിയിട്ടുണ്ടോ?',
 cap_en='For bank loan applications, show month-by-month for year 1, then annually. Clearly write revenue, costs, and break-even. Is your projection file ready?',
 cap_mg='For bank loans, show month-to-month for year 1, then annually. Clearly write revenue, costs, break-even. Is your projection file ready?')


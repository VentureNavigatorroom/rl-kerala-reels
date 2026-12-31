# dpr: written by a free AI (openrouter / google/gemma-4-26b-a4b-it:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd302', 'term_loan', 'A', 'metro', 'ബാങ്ക് ലോൺ തുക മാത്രം പോരാ!', [('A', 'wide', 'കിരണേ, ബാങ്ക് ലോൺ കിട്ടാൻ തുക മാത്രം പറഞ്ഞാൽ പോരാ.'), ('V', 'V', 'അഞ്ജലീ, എന്താണ് വേണ്ടത്?'), ('A', 'A', 'ബിസിനസ് എങ്ങനെ ലാഭമുണ്ടാക്കും എന്ന് കാണിക്കുന്ന ഡി.പി.ആർ വേണം.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ റിപ്പോർട്ടിൽ വേണം.')],
 'കൃത്യമായ കണക്കുകൾ\nറിപ്പോർട്ടിൽ വേണം', topics.CTAS['dpr'][1], theme='new',
 cap_ml='ലോൺ ആവശ്യപ്പെടുമ്പോൾ ബിസിനസ് പ്ലാനും കണക്കുകളും വ്യക്തമായിരിക്കണം. കണക്കുകൾ തമ്മിൽ യോജിച്ചു പോകണം. DPR എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='When applying for a loan, your business plan and numbers must match. Comment DPR.',
 cap_mg='Loan chodikkumpol business planum calculationsum vyakthamakanam. Comment DPR.')

duo('dpt303', 'expansion', 'A', 'rooftop', '3 കാര്യം: ബിസിനസ് വിപുലീകരിക്കുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് വിപുലീകരിക്കാൻ പുതിയ റിപ്പോർട്ട് വേണോ?'), ('V', 'V', 'ആര്യേ, ആവശ്യമാണ്, പഴയത് പോരാ.'), ('A', 'A', 'വിപുലീകരണത്തിന് വേണ്ട മെഷീനുകളും ചിലവുകളും ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'പുതിയ കണക്കുകൾ കൃത്യമായിരിക്കണം.')],
 'പുതിയ കണക്കുകൾ\nകൃത്യമായിരിക്കണം', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='ബിസിനസ് വലുതാക്കുമ്പോൾ പഴയ റിപ്പോർട്ട് മതിയാകില്ല. പുതിയ ചിലവുകളും പ്ലാനുകളും ഉൾപ്പെടുത്തി പുതിയ ഡി.പി.ആർ തയ്യാറാക്കണം. DPR എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Expanding your business requires a new project report. Include new costs and machinery. Comment DPR.',
 cap_mg='Business valuthakkumpol puthiya report venam. Puthiya chilavukal ulppeduthuka. Comment DPR.')

# fp: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd082', 'bank_loan', 'B', 'rooftop', 'ബാങ്ക് ലോൺ, പ്രൊജക്ഷൻ ഇല്ലാതെ?', [('A', 'wide', 'ശ്യാമേ, ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ഇല്ലാതെ ബാങ്ക് ലോൺ അപേക്ഷിച്ചു.'), ('V', 'V', 'ആര്യേ, അവരുടെ ചോദ്യം എന്തായിരുന്നു?'), ('A', 'A', 'ബാങ്കുകൾ പ്രോജക്റ്റ് റിപ്പോർട്ട്, 3‑വർഷം, മാസ‑മാസം ഡാറ്റ ആവശ്യപ്പെടും.'), ('V', 'wide', 'തയ്യാറാക്കാതെ തള്ളിക്കളയും.')],
 'പ്രൊജക്ഷൻ ഇല്ലാതെ ലോൺ ലഭ്യമല്ല.\nഇപ്പോൾ തന്നെ തയ്യാറാക്കൂ.', topics.CTAS['fp'][0], theme='crm',
 cap_ml='ബാങ്ക് ലോൺ ലഭിക്കാൻ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ നിർബന്ധമാണ്. 3‑വർഷം, ആദ്യ വർഷം മാസംതോറും ഡാറ്റ നൽകുക. നിങ്ങൾക്ക് സഹായം വേണമോ?',
 cap_en='Banks require a financial projection for a loan. Provide three years, month‑by‑month data for year one. Need assistance?',
 cap_mg='Bank loan kku financial projection vendi. 3 years, first year monthwise data provide cheyyuka. Help venamo?')

duo('fpd085', 'pre_revenue', 'B', 'metro', 'പ്രീ‑റെവന്യൂ ബിസിനസ്സിന് പ്രൊജക്ഷൻ?', [('A', 'wide', 'കിരണേ, ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ഇല്ലാതെ പ്രീ‑റെവന്യൂ സ്റ്റാർട്ടപ്പ്.'), ('V', 'V', 'അഞ്ജലീ, ഇത് എന്തുകൊണ്ട് അപകടം?'), ('A', 'A', 'ഇൻവെസ്റ്റർ, ബാങ്ക്, ഗ്രാന്റ് പാനൽ 모두 യാഥാർത്ഥ്യ സംഖ്യകൾ ആവശ്യപ്പെടുന്നു.'), ('V', 'wide', 'വാസ്തവം മാത്രം ആകർഷണം സൃഷ്ടിക്കും.')],
 'വാസ്തവം, നിക്ഷേപം, വളർച്ച.\nഇത് നിങ്ങളുടെ മാർഗം.', topics.CTAS['fp'][0], theme='faq',
 cap_ml='പ്രീ‑റെവന്യൂ സ്റ്റാർട്ടപ്പിന് പ്രൊജക്ഷൻ അനിവാര്യമാണ്. ഇൻവെസ്റ്റർ, ബാങ്ക്, ഗ്രാന്റ് പാനൽ 모두 യാഥാർത്ഥ്യ ഡാറ്റ ആവശ്യപ്പെടുന്നു. സഹായം വേണോ?',
 cap_en='Pre‑revenue startups need a projection. Investors, banks, grant panels all demand real data. Need help?',
 cap_mg='Pre‑revenue startupinu projection vendi. Investors, banks, grant panel ellam realistic data demand cheyyum. Help venamo?')


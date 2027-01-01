# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd090', 'profitable_shop', 'B', 'office', 'ഇൻവെസ്റ്റർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ\nലാഭം എന്നും പോകില്ലേ?', [('A', 'wide', 'രാഹുലേ, വളരുന്ന ബിസിനസിന് ഫണ്ട് വേണം.'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റർക്ക് കൊടുത്താൽ തീരില്ലല്ലോ?'), ('A', 'A', 'പലിശ തീരുന്ന ലോൺ ഇതിലും നല്ലതാണ്.'), ('V', 'wide', 'ലാഭം പങ്കിടേണ്ടി വരില്ല പിന്നീട്.')],
 'കാലം മുഴുവൻ പങ്കിടേണ്ട,\nലോൺ തീരും വേഗത്തിൽ.', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='സ്ഥിരമായി ലാഭം തരുന്ന ബിസിനസിന് ഇൻവെസ്റ്ററിനെക്കാൾ നല്ലത് ലോൺ ആയിരിക്കും. പലിശ കൊടുത്തു തീർക്കാം.',
 cap_en='For a steady profitable business, a loan might be better than giving away a share of profit forever.',
 cap_mg='ലാഭമുള്ള ബിസിനസിന് ഇൻവെസ്റ്ററിനെക്കാൾ നല്ലത് ലോൺ ആണ്.')

duo('ffd091', 'partnership_raise', 'A', 'rooftop', 'പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിൽ\nഇൻവെസ്റ്റർക്ക് എങ്ങനെ ഷെയർ?', [('A', 'wide', 'ശ്യാമേ, ഫണ്ട് തരാൻ ആളുകൾ തയ്യാറാണ്.'), ('V', 'V', 'ആര്യേ, പക്ഷേ ഷെയർ കൊടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'പാർട്ണർഷിപ്പിൽ ഷെയറുകൾ ഇല്ല.'), ('V', 'wide', 'എൽഎൽപി ആക്കിയാൽ നടക്കും.')],
 'നിയമപരമായ മാറ്റങ്ങൾ അറിഞ്ഞ്\nമാത്രമേ ഫണ്ട് വാങ്ങാവൂ.', topics.CTAS['fundfit'][0], theme='new',
 cap_ml='പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിൽ ഷെയറുകൾ ഇല്ല. ഇൻവെസ്റ്റർ വരണമെങ്കിൽ മാറ്റങ്ങൾ ആവശ്യമാണ്.',
 cap_en='A partnership firm has no shares, so an investor must join as a partner or change structure.',
 cap_mg='പാർട്ണർഷിപ്പിൽ ഷെയർ ഇല്ലെന്ന കാര്യം ഓർക്കുക.')

duo('ffd092', 'returnee_expand', 'B', 'home', 'പുതിയ യൂണിറ്റ് തുടങ്ങാൻ\nPMEGP നോക്കുന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, വിദേശത്തുനിന്ന് വന്നവർ ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഇപ്പോൾ പുതിയ അപേക്ഷകൾ പറ്റുമോ?'), ('A', 'A', 'പോർട്ടൽ തൽക്കാലം ലഭ്യമല്ല.'), ('V', 'wide', 'മുദ്ര ലോൺ വഴി നോക്കാം.')],
 'പദ്ധതികൾ താൽക്കാലികമായി\nനിലവിലില്ല, മറ്റു വഴികൾ\nനോക്കൂ.', topics.CTAS['fundfit'][1], theme='faq',
 cap_ml='പുതിയ യൂണിറ്റുകൾക്കായി പിഎംഇജിപി പോർട്ടൽ ഇപ്പോൾ പ്രവർത്തിക്കുന്നില്ല. മറ്റേതൊക്കെ വഴികളുണ്ട്?',
 cap_en='The PMEGP portal is currently paused for fresh applications. Check alternative loan options.',
 cap_mg='പിഎംഇജിപി അപേക്ഷകൾ തൽക്കാലം ലഭ്യമായിട്ടില്ല.')

duo('fft093', 'direct_import', 'B', 'metro', '3 കാര്യം: വിദേശത്തുനിന്ന്\nനേരിട്ട് ഇംപോർട്ട് ചെയ്യുമ്പോൾ', [('A', 'wide', 'കിരണേ, ആദ്യം ഐഇസി കോഡ് വേണം.'), ('V', 'V', 'അഞ്ജലീ, കസ്റ്റംസ് ഡ്യൂട്ടിയും കണക്കാക്കണം.'), ('A', 'A', 'ഉൽപ്പന്നങ്ങളുടെ നിയമങ്ങളും നോക്കണം.'), ('V', 'wide', 'എല്ലാം ശരിയാക്കിയാൽ തടസ്സമില്ല.')],
 'കൃത്യമായ രേഖകളോടെ മാത്രം\nഇറക്കുമതി ചെയ്യുക.', topics.CTAS['fundfit'][1], theme='tip',
 cap_ml='വിദേശത്തുനിന്ന് സാധനങ്ങൾ നേരിട്ട് ഇറക്കുമതി ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Three things to check before importing goods directly from abroad.',
 cap_mg='ഇറക്കുമതി ചെയ്യും മുൻപ് മൂന്ന് കാര്യങ്ങൾ പരിശോധിക്കുക.')

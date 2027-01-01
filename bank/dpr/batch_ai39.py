# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd356', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് DPR വേണോ?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് DPR ചോദിച്ചപ്പോൾ എന്താണെന്ന് ആശയക്കുഴപ്പമാണോ?'), ('V', 'V', 'നേഹ, ഇത് ബിസിനസ് പ്ലാനും കണക്കുകളും അടങ്ങിയ രേഖയാണ്.'), ('A', 'A', 'പ്രൊമോട്ടറും വിപണിയും പദ്ധതി ചെലവും ഇതിൽ വ്യക്തമാക്കണം.'), ('V', 'wide', 'ബാങ്കുകൾക്ക് കൃത്യമായ വിവരങ്ങൾ നൽകാൻ ഇത് സഹായിക്കും.')],
 'കൃത്യമായ കണക്കുകൾ\nലോണിന് സഹായിക്കും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് ഡി.പി.ആർ എന്തുകൊണ്ട് ആവശ്യമാണെന്ന് നോക്കാം. പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുന്നത് എങ്ങനെയെന്ന് അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Understand why a detailed project report is needed for bank loans. Comment below to know more.',
 cap_mg='ബാങ്ക് ലോണിന് DPR എന്തുകൊണ്ട് വേണം എന്ന് നോക്കാം. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.')

desk('dpk013', 'pmegp_dpr', 'A', 'PMEGP ലോണിനായി\nഇപ്പോൾ അപേക്ഷിക്കാൻ പറ്റുമോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ PMEGP അപേക്ഷ നൽകാൻ പറ്റുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഉദയൻ അറിഞ്ഞതുപോലെ പോർട്ടൽ താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുകയാണ്.'), ('W', 'close', 'അപ്പോൾ നിലവിലെ അപേക്ഷകളുടെ അവസ്ഥ എന്താകും?'), ('K', 'panel:notice', 'പഴയ അപേക്ഷകൾ തുടരുന്നുണ്ട്, പുതിയവ പിന്നീട് വരും.'), ('K', 'panel:calendar', 'പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നതുവരെ കാത്തിരിക്കണം.'), ('W', 'think:idea', 'അതുകൊണ്ട് ഇപ്പോൾ എന്ത് ചെയ്യാൻ കഴിയും?'), ('K', 'panel:docs', 'പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക.'), ('K', 'panel:bank', 'ബാങ്കുകളിൽ മുദ്ര ലോണിനെക്കുറിച്ച് അന്വേഷിക്കുക.'), ('W', 'gag:shake', 'ഇത് മുൻകൂട്ടി അറിയാൻ കഴിഞ്ഞത് നന്നായി!'), ('K', 'wide', 'ശരിയായ വിവരങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.')],
 'വിവരങ്ങൾ അറിയുക,\nശരിയായി ചെയ്യുക.', topics.CTAS['dpr'][1], example='ഉദയൻ', theme='faq', opener='phone',
 cap_ml='PMEGP പോർട്ടൽ താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുന്നു. നിലവിലെ അപേക്ഷകൾ തുടരുന്നു.',
 cap_en='PMEGP portal is temporarily paused. Existing applications continue.',
 cap_mg='PMEGP portal paused temporarily. Existing applications active.')


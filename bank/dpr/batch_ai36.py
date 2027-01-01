# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd347', 'term_loan', 'B', 'classroom', 'പ്രൊജക്ട് റിപ്പോർട്ടിലെ പ്രധാന\nഭാഗങ്ങൾ എന്തൊക്കെ?', [('A', 'wide', 'ആദർശേ, പ്രൊജക്ട് റിപ്പോർട്ടിൽ പ്രധാനമായും അഞ്ച് കാര്യങ്ങളുണ്ട്.'), ('V', 'V', 'നിമ്മീ, സംരംഭകന്റെ വിവരങ്ങളും വിപണിയെക്കുറിച്ചുള്ള പഠനവും വേണം.'), ('A', 'A', 'മെഷീൻ ചെലവും സ്വന്തം മുതൽമുടക്കും കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'വരുമാനവും തിരിച്ചടവ് ശേഷിയും ബാങ്ക് പരിശോധിക്കും.')],
 'അഞ്ച് ഭാഗങ്ങൾ ചേർന്നതാണ്\nശരിയായ പ്രൊജക്ട് റിപ്പോർട്ട്', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിലെ പ്രധാന അഞ്ച് ഭാഗങ്ങൾ എന്തൊക്കെയാണ്.',
 cap_en='The five main parts of a standard project report.',
 cap_mg='Project report-ile pradhana anju bhagangal enthokkeyanu.')

desk('dpk012', 'term_loan', 'A', 'ബാങ്ക് ലോണിന് DPR\nഎങ്ങനെ തയ്യാറാക്കണം?', [('W', 'wide', 'ബാങ്ക് ലോണിന് DPR എങ്ങനെ തയ്യാറാക്കണം?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ ഇത് ശ്രദ്ധിക്കണം.'), ('W', 'close', 'റിപ്പോർട്ടിൽ എന്ത് വിവരങ്ങളാണ് വേണ്ടത്?'), ('K', 'panel:docs', 'നേഹ പ്രൊജക്റ്റ് കോസ്റ്റും വിൽപ്പനയും ചേർത്തു.'), ('K', 'panel:bank', 'ബാങ്ക് ചോദിക്കുന്ന കണക്കുകൾ നൽകി.'), ('W', 'think:idea', 'കണക്കുകൾ കൂട്ടിക്കാണിച്ചാൽ കുഴപ്പമുണ്ടോ?'), ('K', 'panel:cross', 'കൂടിയ കണക്കുകൾ നൽകിയാൽ ബാങ്ക് സംശയിക്കും.'), ('K', 'panel:tick', 'യഥാർത്ഥ കണക്കുകൾ മാത്രം റിപ്പോർട്ടിൽ നൽകുക.'), ('W', 'gag:papers', 'കണക്കുകൾ എല്ലാം ശരിയായി നൽകണം!'), ('K', 'react:laugh', 'കൃത്യമായ കണക്കുകൾ ബാങ്കിന് ബോധ്യപ്പെടും.'), ('W', 'close', 'ഇനി കൃത്യമായി തയ്യാറാക്കാം.')],
 'DPR കൃത്യമാക്കൂ\nലോൺ നേടൂ', topics.CTAS['dpr'][1], example='നേഹ', theme='faq', opener='laptop',
 cap_ml='ബാങ്ക് ലോണിനായി ഡിപിആർ എങ്ങനെ തയ്യാറാക്കാം എന്ന് നോക്കാം. യഥാർത്ഥ കണക്കുകൾ മാത്രം നൽകുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='How to prepare a DPR for a bank loan. Keep numbers realistic.',
 cap_mg='ബാങ്ക് ലോണിന് ഡിപിആർ തയ്യാറാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? കമന്റ് ചെയ്യൂ.')

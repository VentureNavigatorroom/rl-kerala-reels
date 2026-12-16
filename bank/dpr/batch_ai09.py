# dpr: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd249', 'term_loan', 'B', 'office', "ബാങ്ക്: 'വിൽപ്പന ഇരട്ടിയാക്കി എഴുതി?'", [('A', 'wide', 'രാഹുലേ, ബാങ്ക് മാനേജർ ചോദിച്ചു: വിൽപ്പന ഇരട്ടിയാക്കി എഴുതിയോ?'), ('V', 'V', 'നേഹ, എന്തുകൊണ്ട്? റിപ്പോർട്ട് നന്നായിരിക്കണം അല്ലേ?'), ('A', 'A', 'സത്യസംഗത വേണം. അസാധുവായ സംഖ്യകൾ ചോദ്യം ഉണ്ടാക്കും.'), ('V', 'wide', 'സത്യസംഗത വേണം, വലിയ സംഖ്യകളല്ല.')],
 'സത്യസംഗത വേണം, വലിയ സംഖ്യകളല്ല', topics.CTAS['dpr'][0], theme='crm',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ടിൽ വിൽപ്പന സംഖ്യകൾ വലുതാക്കി എഴുതരുത്. ബാങ്ക് അത് ചോദ്യം ചെയ്തേക്കാം. സത്യസംഗതയാണ് പ്രധാനം. നിങ്ങളുടെ യഥാർത്ഥ പ്രതീക്ഷ എഴുതുക.',
 cap_en="Don't inflate sales figures in your project report. Banks will question it. Honesty is key. Write your real expectations.",
 cap_mg='Project report il sales figures valthaaki ezhutharu. Bank thazhikka question cheyyum. Honesty key. Real expectations ezhuthu.')

duo('dpt251', 'term_loan', 'B', 'library', '3 കാര്യം: ഡി.പി.ആർ തയ്യാറാക്കുമ്പോൾ', [('A', 'wide', 'അനൂപേ, ഡി.പി.ആർ തയ്യാറാക്കുമ്പോൾ 3 കാര്യം നോക്കുക.'), ('V', 'V', 'ഗ്രീഷ്മേ, 1. സംഖ്യകൾ യഥാർത്ഥമാണോ? 2. മൊത്തം ചെലവ് കണക്കിലെടുത്തോ?'), ('A', 'A', '3. ലോൺ തിരിച്ചടയ്ക്കാൻ കഴിയുമോ എന്ന് നോക്കിയോ?'), ('V', 'wide', 'സത്യസംഗത + കൃത്യമായ കണക്കുകൾ = വിജയം.')],
 'സത്യസംഗത + കൃത്യമായ കണക്കുകൾ', topics.CTAS['dpr'][0], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർമ്മിക്കുക. സംഖ്യകൾ യഥാർത്ഥമാകണം, മൊത്തം ചെലവ് കണക്കിലെടുക്കണം, ലോൺ തിരിച്ചടയ്ക്കാൻ കഴിയുമെന്ന് തെളിയിക്കണം. നിങ്ങളുടെ കണക്കുകൾ ക്ലിയറാണോ?',
 cap_en='Remember these 3 things when preparing a project report. Figures must be real, total cost must be calculated, and loan repayment must be proven. Are your calculations clear?',
 cap_mg='Project report tayyaraakumbol in 3 things ormaalikkuk. Figures real aakanam, total cost calculate cheyyanam, loan repay kanunna ennu prove cheyyanam. Neeyum calculations clear aano?')

desk('dpk008', 'expansion', 'A', 'ഡി.പി.ആർ\nവേണോ?', [('W', 'wide', 'ഡി.പി.ആർ ഇല്ലാതെ ബാങ്ക് ലോൺ കിട്ടുമോ?'), ('K', 'react:mouth', 'ഇല്ല. അനു പുതിയ പ്ലാൻ വെക്കുമ്പോൾ ബാങ്ക് ചോദിക്കും.'), ('W', 'close', 'പഴയ കണക്കുകൾ വെച്ചാൽ പോരേ?'), ('K', 'panel:growth', 'പുതിയ ചെലവും വരുമാനവും അതിൽ വേണം.'), ('K', 'panel:bank', 'ബാങ്ക് തിരിച്ചടവ് ശേഷി പരിശോധിക്കും.'), ('W', 'wide', 'അതൊക്കെ എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('K', 'close', 'പ്രതീക്ഷിക്കുന്ന ലാഭവും തിരിച്ചടവും അതിലുണ്ട്.'), ('K', 'panel:tick', 'നമ്പറുകൾ കൃത്യമായിരിക്കണം.'), ('W', 'gag:papers', 'ഇത്രയും കണക്കുകൾ കൂട്ടിയാൽ തലവേദനയാണ്!'), ('K', 'react:laugh', 'പദ്ധതി വ്യക്തമായാൽ ബാങ്കിന്റെ സംശയങ്ങൾ തീരും.'), ('W', 'close', 'ശരി, ഞാൻ ബാങ്ക് ചോദിക്കുന്നത് പോലെ ചെയ്യാം.')],
 'വ്യക്തമായ കണക്കുകൾ\nകാര്യങ്ങൾ എളുപ്പമാക്കും', topics.CTAS['dpr'][1], example='അനു', theme='new', opener='scale',
 cap_ml='ബിസിനസ് വിപുലീകരണത്തിന് ഡി.പി.ആർ പ്രൊജക്ട് റിപ്പോർട്ട് എങ്ങനെ തയ്യാറാക്കണം? പ്രധാന വിവരങ്ങൾ.',
 cap_en='How to prepare a detailed project report for business expansion. Key points to remember.',
 cap_mg='ബിസിനസ് വളർത്താൻ ഡി.പി.ആർ എങ്ങനെ?')


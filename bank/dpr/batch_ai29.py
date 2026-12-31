# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd324', 'term_loan', 'B', 'office', 'ബാങ്ക് ലോണിന് ഡി.പി.ആറിലെ പ്രധാന\nഭാഗങ്ങൾ', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് കൊടുക്കുന്ന പ്രൊജക്ട് റിപ്പോർട്ടിൽ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നേഹ, ബിസിനസ് പ്ലാനും വിപണിയെക്കുറിച്ചുള്ള വിവരങ്ങളും ഉണ്ടാകില്ലേ?'), ('A', 'A', 'അതുകൂടാതെ മെഷീൻ കോസ്റ്റ്, സ്വന്തം നിക്ഷേപം, ലോൺ തുക എന്നിവ വേണം.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ ബാങ്കിന് കാര്യങ്ങൾ വേഗത്തിൽ മനസ്സിലാകും.')],
 'കൃത്യമായ കണക്കുകൾ\nബാങ്ക് ലോണിന് ആവശ്യം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിന് കൊടുക്കുന്ന പ്രൊജക്ട് റിപ്പോർട്ടിൽ എന്തൊക്കെ വിവരങ്ങളാണ് ഉണ്ടാകേണ്ടത് എന്ന് നോക്കാം. സ്വന്തം നിക്ഷേപവും ലോൺ തുകയും ഇതിൽ വ്യക്തമാക്കണം. ഈ വിവരങ്ങൾ നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ വ്യക്തമാക്കാൻ സഹായിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en="Let's check the key parts of a project report required for a bank loan. Mention your own contribution and loan amount clearly. What doubts do you have regarding this?",
 cap_mg='Bank loaninu kodukkunna project reportil enthokke vivarangalandennu nokkam. What doubts do you have regarding this?')

desk('dpk011', 'working_capital', 'A', 'വർക്കിംഗ് ക്യാപിറ്റൽ\nലോണിന് സിഎംഎ വേണോ?', [('W', 'wide', 'വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന് സിഎംഎ ഡാറ്റ വേണോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. വലിയ ലോണുകൾക്ക് സിഎംഎ ഡാറ്റ നിർബന്ധമാണ്.'), ('W', 'close', 'എന്താണ് ഈ സിഎംഎ ഡാറ്റ?'), ('K', 'panel:docs', 'ബാങ്ക് ആവശ്യപ്പെടുന്ന സാമ്പത്തിക പ്രസ്താവനകളുടെ കണക്കാണിത്.'), ('K', 'panel:office', 'ഇർഫാൻ തന്റെ ബിസിനസിനായി സിഎംഎ ഡാറ്റ തയ്യാറാക്കി നൽകി.'), ('W', 'think:scale', 'ഇത് ആർക്കെങ്കിലും തയ്യാറാക്കാൻ പറ്റുമോ?'), ('K', 'panel:certificate', 'ഇത് സാധാരണയായി സിഎ തയ്യാറാക്കുകയോ സാക്ഷ്യപ്പെടുത്തുകയോ വേണം.'), ('K', 'panel:tick', 'കണക്കുകൾ റിയലിസ്റ്റിക് ആയിരിക്കണം.'), ('W', 'gag:shake', 'ഇതൊക്കെ വലിയ പണിയാണല്ലോ!'), ('K', 'react:laugh', 'ശരിയായ രേഖകൾ ഉണ്ടെങ്കിൽ ബാങ്ക് നടപടികൾ വേഗത്തിലാകും.'), ('W', 'close', 'ഇനി ഇത് ശ്രദ്ധിക്കാം.')],
 'സിഎംഎ ഡാറ്റ ശരിയായി\nകണക്കുകൾ നൽകുക', topics.CTAS['dpr'][1], example='ഇർഫാൻ', theme='faq', opener='notice',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് എന്തുകൊണ്ട് സിഎംഎ ഡാറ്റ ആവശ്യമാണ്? വിശദമായി അറിയാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Why CMA data is important for working capital loans. Comment your questions below.',
 cap_mg='സിഎംഎ ഡാറ്റ ബാങ്ക് ലോണിന് എങ്ങനെയുപയോഗപ്രദമാകുന്നു?')


# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpt069', 'investor_pitch', 'B', 'home', '3 കാര്യം: പ്രൊജക്ഷനിൽ വേണ്ടത്', [('A', 'wide', 'അരുണേ, മൂന്ന് വർഷത്തെ മാസം തോറുമുള്ള കണക്കുകൾ വേണം'), ('V', 'V', 'സ്നേഹേ, വരുമാന ഡ്രൈവേഴ്സും ചെലവുകളും വ്യക്തമാക്കുക'), ('A', 'A', 'എഴുതി തയ്യാറാക്കിയ അനുമാനങ്ങൾ ഉൾപ്പെടുത്തുക'), ('V', 'wide', 'ബാങ്കും ഇൻവെസ്റ്റർമാരും ഇത് നോക്കും')],
 'കൃത്യമായ പ്രൊജക്ഷൻ\nവളർച്ചയ്ക്ക് വഴി', topics.CTAS['fp'][0], theme='tip',
 cap_ml='ഒരു നല്ല ഫിനാൻഷ്യൽ പ്രൊജക്ഷനിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം എന്ന് അറിയാമോ? ഈ മൂന്ന് കാര്യങ്ങൾ നിങ്ങളുടെ ബിസിനസ് പ്ലാനിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കുക.',
 cap_en='Do you know what to include in a good financial projection? Make sure these three things are in your business plan.',
 cap_mg='Oru nalla financial projection-il entokke include cheyyanam ennu ariyo? Indha three things ningalude business plan-il undennu urappaakku.')

desk('fpk003', 'bank_loan', 'A', 'ബാങ്ക് ലോണിന് വെച്ച പ്രൊജക്ഷൻ\nകണ്ട് അവർ അത് തള്ളിക്കളയുമോ?', [('W', 'wide', 'സത്യം പറ, ബാങ്ക് ലോണിന് വെച്ച പ്രൊജക്ഷൻ കണ്ടിട്ട് അവർ അത് തള്ളിക്കളയുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഫിദ ചെയ്തതുപോലെ പ്രൊജക്റ്റ് റിപ്പോർട്ട് കൊടുക്കേണ്ടി വരും.'), ('W', 'close', 'ബാങ്കുകാർക്ക് പ്രൊജക്ഷനിൽ എന്തൊക്കെയാണ് പ്രധാനമായി വേണ്ടത്?'), ('K', 'panel:calendar', 'അവൾ മൂന്ന് വർഷത്തെ കണക്കുകളാണ് ബാങ്കിൽ സമർപ്പിച്ചത്.'), ('K', 'panel:search', 'ആദ്യ വർഷം ഓരോ മാസത്തെയും വരവും ചെലവും വ്യക്തമാക്കിയിരുന്നു.'), ('W', 'think:phone', 'ഞാൻ തോന്നിയപോലെ കുറച്ച് കണക്കുകൾ അങ്ങോട്ട് എഴുതിയാൽ പോരെ?'), ('K', 'panel:cross', 'തോന്നിയപോലെ എഴുതിയാൽ ലോൺ ഫയൽ അവിടെത്തന്നെ മടങ്ങിപ്പോകും.'), ('K', 'panel:growth', 'ചെലവുകളും റവന്യൂ ഡ്രൈവേഴ്സും എല്ലാം കൃത്യമായി എഴുതിവെക്കണം.'), ('W', 'gag:papers', 'എന്റെ കണക്കുകൾ കണ്ട് പേപ്പർ പറന്നുപോകുന്ന അവസ്ഥയായി!'), ('K', 'wide', 'സാരമില്ല, കണക്കുകൾ യാഥാർത്ഥ്യവുമായി ചെയ്താൽ ലോൺ കിട്ടും.'), ('W', 'close', 'ശരി, ബാങ്കിന് വേണ്ട വിവരങ്ങൾ ഞാൻ ശരിയാക്കി എടുക്കാം.')],
 'ബാങ്ക് ലോൺ കിട്ടാൻ\nപ്രൊജക്ഷൻ വേണം', topics.CTAS['fp'][1], example='ഫിദ', theme='new', opener='bank',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും ഗ്രാന്റുകൾക്കും ഫിനാൻഷ്യൽ പ്രൊജക്ഷനും പ്രൊജക്റ്റ് റിപ്പോർട്ടും അത്യാവശ്യമാണ്. മൂന്ന് വർഷത്തെ കണക്കുകൾ തയ്യാറാക്കുക.',
 cap_en='Financial projections and project reports are essential for bank loans and grants. Prepare 3-year figures carefully.',
 cap_mg='ബാങ്ക് ലോണിന് പ്രൊജക്ഷൻ എങ്ങനെയുണ്ടാക്കണം?')


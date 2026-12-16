# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd095', 'pre_revenue', 'A', 'classroom', 'കണക്കുകളിൽ ലാഭം കാണിക്കുന്നുണ്ട്.', [('A', 'wide', 'ആദർശേ, പ്രൊജക്ഷനിൽ ലാഭം കാണിച്ചിട്ടുണ്ട്.'), ('V', 'V', 'നിമ്മീ, എന്നാൽ കയ്യിൽ പണമില്ലെന്ന് തോന്നുന്നു.'), ('A', 'A', 'ലാഭവും ക്യാഷ് ഫ്ലോയും തമ്മിൽ വ്യത്യാസമുണ്ട്.'), ('V', 'wide', 'പണത്തിന്റെ വരവുംപോക്കും കൃത്യമായി നോക്കണം.')],
 'ക്യാഷ് ഫ്ലോ നോക്കുക,\nപ്രതിസന്ധി ഒഴിവാക്കുക.', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ബിസിനസ് കണക്കുകളിൽ ലാഭം കാണുമ്പോഴും പണമില്ലാതെ വരുന്നതെന്തുകൊണ്ട്? ക്യാഷ് ഫ്ലോ മാനേജ്മെന്റിന്റെ പ്രാധാന്യമെന്താണ്?',
 cap_en='Why does a business face cash shortages even when showing profit in accounts? What is the importance of cash flow management?',
 cap_mg='Business kanakkalil labham kanumbolum panamillathe varunnathenthekkondu? Cash flow managementinte pradhanyamenthanu?')

desk('fpk004', 'investor_pitch', 'A', 'ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ\nനമ്പറുകൾ തെറ്റിയാൽ പണം കിട്ടുമോ?', [('W', 'wide', 'ഫിനാൻഷ്യൽ പ്രൊജക്ഷനിൽ ട്രാക്ഷനുമായി ബന്ധമില്ലാത്ത വലിയ നമ്പറുകൾ കൊടുത്താൽ ഇൻവെസ്റ്റർമാർ വിശ്വസിക്കുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ റോയ് ചെയ്തപോലെ നമ്പറുകൾ യാഥാർത്ഥ്യബോധമുള്ളതായിരിക്കണം.'), ('W', 'close', 'അവർ അത് എങ്ങനെയാണ് പരിശോധിക്കുന്നത്?'), ('K', 'panel:docs', 'മൂന്ന് വർഷത്തെ കണക്കുകളാണ് ഇൻവെസ്റ്റർമാർ ചോദിക്കുന്നത്.'), ('K', 'panel:calendar', 'ആദ്യ വർഷം മാസം തോറുമുള്ള കണക്കുകൾ കൃത്യമായി നൽകണം.'), ('W', 'think:phone', 'അപ്പോൾ വരുമാന വളർച്ചയും ചെലവുകളും വെറുതെ ഊഹിച്ചു എഴുതാമോ?'), ('K', 'panel:growth', 'വരുമാന ഡ്രൈവറുകളും ചെലവുകളും വ്യക്തമായ എഴുതിയ അസംപ്ഷനുകളുടെ അടിസ്ഥാനത്തിലാകണം.'), ('K', 'panel:tick', 'അമിതമായി പെരുപ്പിച്ച കണക്കുകൾ പെട്ടെന്ന് തന്നെ വിശ്വാസ്യത തകർക്കും.'), ('W', 'gag:papers', 'അയ്യോ, എന്റെ കണക്കുകൾ എല്ലാം ഒന്നു കൂടി നോക്കേണ്ടി വരുമല്ലോ!'), ('K', 'react:laugh', 'റിയലിസ്റ്റിക് ആയ പ്രൊജക്ഷൻ ഉണ്ടാക്കിയാൽ ഇൻവെസ്റ്റർമാരുടെ വിശ്വാസം നേടാം.')],
 'യഥാർത്ഥ കണക്കുകൾ\nവിശ്വാസം നൽകും', topics.CTAS['fp'][0], example='റോയ്', theme='faq', opener='laptop',
 cap_ml='ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? മൂന്ന് വർഷത്തെ കണക്കുകളും ആദ്യ വർഷത്തെ മാസിക കണക്കുകളും നൽകണം. അമിതമായി പെരുപ്പിച്ച നമ്പറുകൾ ഒഴിവാക്കുക.',
 cap_en='What to keep in mind while preparing financial projections? Include 3 years of data and month-by-month for year 1. Avoid inflated numbers.',
 cap_mg='ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?')


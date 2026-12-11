# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('est143', 'key_hire', 'B', 'metro', '3 കാര്യം: ESOP എഴുതി വാങ്ങണം.', [('A', 'wide', 'കിരണേ, വാക്കാലുള്ള വാഗ്ദാനം ഒരിക്കലും പോരാ.'), ('V', 'V', 'അഞ്ജലീ, പദ്ധതിയും ഗ്രാൻ്റും എഴുതി തയ്യാറാക്കണം.'), ('A', 'A', 'വ്യക്തമായ നിയമങ്ങൾ ഉണ്ടെന്ന് ഉറപ്പാക്കൂ.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ കൈവശം വെക്കുക.')],
 'കൂടെ ജോലി ചെയ്യുന്ന\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['esop'][1], theme='tip',
 cap_ml='സ്റ്റാർട്ടപ്പിൽ ജോലി ചെയ്യുന്ന അല്ലെങ്കിൽ തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to your friend who is working in or starting a startup.',
 cap_mg='Startupil joli cheyyunna allengil thudangunna ningalude suhruthinu ithu ayachu kodukku.')

desk('esk007', 'key_hire', 'A', 'പ്രധാന ജോലിക്കാരന് ESOP.\nപക്ഷേ 10% കവിഞ്ഞാലോ?', [('W', 'wide', 'സത്യം പറ, പ്രധാന ജോലിക്കാരന് 10% ഓഹരിയുണ്ട്. ഇയാൾക്ക് ESOP കിട്ടുമോ?'), ('K', 'react:shock', 'സാധാരണ പാടില്ല. പക്ഷേ നീ DPIIT സ്റ്റാർട്ടപ്പാണെങ്കിൽ 10 വർഷം വരെ നൽകാം.'), ('W', 'close', 'ഞാൻ DPIIT സ്റ്റാർട്ടപ്പാണ്. നീതുവിന് 12% ഉണ്ടെങ്കിലും കുഴപ്പമില്ലേ?'), ('K', 'panel:calendar', 'ഇല്ല. DPIIT ഉള്ളതിനാൽ അവൾക്ക് 10 വർഷം തികയും വരെ ESOP നൽകാം.'), ('W', 'think:split', 'പൂൾ ഉണ്ടാക്കുമ്പോൾ എന്റെ ഉടമസ്ഥാവകാശം കുറയുമോ?'), ('K', 'panel:scale', 'അതെ, കാപ്പ് ടേബിളിൽ നിക്ഷേപകർ ഇത് ശ്രദ്ധിക്കും. ഡിലൂഷൻ ഉണ്ടാകും.'), ('K', 'panel:docs', 'ഗ്രാന്റ് ചെയ്ത് ഒരു വർഷം കഴിഞ്ഞേ വെസ്റ്റിംഗ് പാടുള്ളൂ. അതാണ് നിയമം.'), ('W', 'gag:papers', 'ഇത്രയും നൂലാമാലകളോ? നിയമം കൃത്യമായി പാലിക്കണ്ടേ?'), ('K', 'react:laugh', 'തീർച്ചയായും. സ്പെഷ്യൽ റെസല്യൂഷൻ പാസാക്കി വേണം സ്കീം തുടങ്ങാൻ.'), ('W', 'close', 'ശരിയാണ്. എങ്കിൽ നിയമം നോക്കി വേഗം തുടങ്ങാം.')],
 '10 വർഷം വരെ ESOP\nപ്രൊമോട്ടർമാർക്കും നൽകാം', topics.CTAS['esop'][0], example='നീതു', theme='new', opener='warning',
 cap_ml='DPIIT-ററോഗ്നൈസ്ഡ് സ്റ്റാർട്ടപ്പുകൾക്ക് പ്രൊമോട്ടർമാർക്കും (10%+ ഓഹരി) ESOP അനുവദിക്കാം. സംഘടനയുടെ 10 വർഷം വരെയാണ് ഈ കാലാവധി. നിക്ഷേപകർ കാപ്പ് ടേബിൾ പരിശോധിക്കും. സ്കീം തുടങ്ങിയോ?',
 cap_en='DPIIT-recognised startups can grant ESOPs to promoters holding over 10% equity. This is valid up to 10 years from incorporation. Investors will check the cap table. Have you started your scheme?',
 cap_mg='DPIIT-ററോഗ്നൈസ്ഡ് സ്റ്റാർട്ടപ്പുകൾക്ക് പ്രൊമോട്ടർമാർക്കും ESOP അനുവദിക്കാം. സംഘടനയുടെ 10 വർഷം വരെയാണ് ഇത്. കാപ്പ് ടേബിൾ ശ്രദ്ധിക്കണം. നിങ്ങളുടെ സ്കീം തുടങ്ങിയോ?')

desk('esk008', 'esop_employee', 'A', 'സത്യം പറ, ESOP ഓപ്ഷൻ\nവാങ്ങുമ്പോൾ നികുതി അടക്കണോ?', [('W', 'wide', 'സത്യം പറ, ESOP ഓപ്ഷൻ\nവാങ്ങുമ്പോൾ നികുതി അടക്കണോ?'), ('K', 'react:mouth', 'അതെ. ഫെയർ വാല്യൂവും വിലയും തമ്മിലുള്ള വ്യത്യാസം സാലറി ടാക്സ് ആണ്.'), ('W', 'close', 'അത് വളരെ ബുദ്ധിമുട്ടല്ലേ? ഉടൻ തന്നെ അടക്കണോ?'), ('K', 'panel:docs', 'സുഹറ എക്സർസൈസ് ചെയ്തപ്പോൾ സാലറി ആയി ടാക്സ് അടച്ചു.'), ('K', 'panel:calendar', 'പിന്നീട് ഷെയർ വിൽക്കുമ്പോൾ ക്യാപ്പിറ്റൽ ഗെയിൻസ് ടാക്സ് വരും.'), ('W', 'think:shield', 'സ്റ്റാർട്ടപ്പ് ആണെങ്കിൽ നികുതി അടക്കുന്നത് വൈകിക്കാൻ ഒക്കുമോ?'), ('K', 'panel:certificate', 'IMB സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ സെക്ഷൻ 140 പ്രകാരം വൈകാം.'), ('K', 'panel:warning', 'എന്നാൽ DPIIT റെക്കോഗ്നീഷൻ മാത്രം ഇതിന് പോരാ.'), ('W', 'gag:shake', 'അയ്യോ! ഇത് അറിഞ്ഞില്ലല്ലോ, ഉടൻ നികുതി അടക്കേണ്ടി വരുമോ?'), ('K', 'react:laugh', 'IMB സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ നികുതി അടയ്ക്കുന്നത് നീട്ടാം.'), ('W', 'close', 'ശരി, ഞാൻ IMB സർട്ടിഫിക്കറ്റ് നോക്കാം.')],
 'എക്സർസൈസ്: സാലറി ടാക്സ്\nവിൽപന: ക്യാപ്പിറ്റൽ ഗെയിൻസ്', topics.CTAS['esop'][1], example='സുഹറ', theme='faq', opener='bank',
 cap_ml='ESOP എക്സർസൈസ് ചെയ്യുമ്പോൾ ഫെയർ വാല്യൂവും വിലയും തമ്മിലുള്ള വ്യത്യാസം സാലറി ടാക്സ് ആണ്. ഷെയർ വിൽക്കുമ്പോൾ ക്യാപ്പിറ്റൽ ഗെയിൻസ് ടാക്സ് ബാധകം. IMB സർട്ടിഫിക്കറ്റ് ഉള്ളവർക്ക് നികുതി വൈകാൻ സാധിക്കും.',
 cap_en='Tax at exercise: difference taxed as salary. Tax at sale: capital gains. Employees with IMB certificate can defer tax. DPIIT recognition alone is not enough.',
 cap_mg='ESOP എക്സർസൈസിൽ സാലറി ടാക്സ്. വിൽക്കുമ്പോൾ ക്യാപ്പിറ്റൽ ഗെയിൻസ്. IMB സർട്ടിഫിക്കറ്റ് ഉള്ളവർക്ക് നികുതി വൈകാം.')


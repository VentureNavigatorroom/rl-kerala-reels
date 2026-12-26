# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd149', 'mudra_repeat', 'A', 'hospital', 'മുദ്ര ലോൺ പൂർത്തിയാക്കിയോ?', [('A', 'wide', 'ജോസഫേ, ചെറിയ മുദ്ര ലോൺ പൂർണ്ണമായി അടച്ചു തീർത്തു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇനി വലിയ തുകയ്ക്ക് അപേക്ഷിക്കാൻ സാധിക്കുമോ?'), ('A', 'A', 'മുൻപ് എടുത്ത ലോൺ കൃത്യമായി അടച്ചു തീർത്തിരിക്കണം.'), ('V', 'wide', 'അതിന് ശേഷം അടുത്ത ഘട്ട ലോണിന് ശ്രമിക്കാം.')],
 'പഴയ കടങ്ങൾ തീർക്കുക\nപുതിയതായി തുടങ്ങുക', topics.CTAS['nri'][1], theme='faq',
 cap_ml='മുദ്ര ലോൺ തിരിച്ചടച്ച ശേഷം അടുത്ത ലോണിന് ശ്രമിക്കുന്നതെങ്ങനെ? നോർക്ക എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How to apply for next loan after repaying Mudra. Comment NORKA.',
 cap_mg='Mudra loan thirichadacha sesham adutha loaninu sramikkunnathengane? NORKA ennu comment cheyyoo.')

duo('pvd150', 'nri_investing', 'B', 'metro', 'ഗൾഫിലുള്ള സുഹൃത്തിന് ഈ വിവരം അയക്കൂ', [('A', 'wide', 'കിരണേ, നാട്ടിൽ ഒരു ബിസിനസ് തുടങ്ങാൻ ആലോചിക്കുന്ന കൂട്ടുകാരനുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, അവന് ഈ കാര്യം ഇതുവരെ അറിയാമോ എന്ന് നോക്കൂ.'), ('A', 'A', 'വിദേശത്ത് നിന്ന് നാട്ടിലേക്ക് പണം അയക്കുമ്പോൾ ഇത് വേണം.'), ('V', 'wide', 'ഇത് അയച്ചു കൊടുക്കൂ, അവന് ഏറെ ഉപകാരപ്പെടും.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['nri'][1], theme='crm',
 cap_ml='നാട്ടിൽ സംരംഭം തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ പ്രവാസി സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your expat friend planning to start a venture back home.',
 cap_mg='Nattil sanrambham thudangan agrahikkunna ningalude pravasi suhruthinu ee reel ayachu kodukkoo.')

desk('pvk001', 'gulf_returnee', 'A', 'ഗൾഫ് നിർത്തി പോന്നവർക്ക് NORKA\nവായ്പയും സബ്സിഡിയും', [('W', 'wide', 'സത്യം പറ, ഗൾഫ് നിർത്തി പോന്ന എനിക്ക് NORKA വായ്പ കിട്ടില്ലേ?'), ('K', 'react:shock', 'കിട്ടും. പക്ഷേ രണ്ട് വർഷമെങ്കിലും വിദേശത്ത് ജോലി ചെയ്തവർക്കാ അർഹത.'), ('W', 'close', 'ഇത്രയും കാലം പ്രവാസിയായിരുന്ന എനിക്ക് ഇത് കിട്ടുമോ?'), ('K', 'panel:office', 'ജോൺസൺ രണ്ട് വർഷം കഴിഞ്ഞ് നാട്ടിൽ തിരിച്ചെത്തിയപ്പോൾ അപേക്ഷിച്ചു.'), ('K', 'panel:bank', 'ബാങ്കുകൾ വഴി മുപ്പത് ലക്ഷം വരെയാണ് ഈ വായ്പ ലഭിക്കുന്നത്.'), ('W', 'think:docs', 'സബ്സിഡി തുക നേരത്തെ വാങ്ങി വെക്കാം അല്ലേ?'), ('K', 'panel:approved', 'പരമാവധി മൂന്ന് ലക്ഷം വരെ പതിനഞ്ച് ശതമാനം ക്യാപിറ്റൽ സബ്സിഡി കിട്ടും.'), ('K', 'panel:calendar', 'കൃത്യമായി തിരിച്ചടയ്ക്കുന്നവർക്ക് നാല് വർഷം പലിശ സബ്സിഡിയും ഉണ്ട്.'), ('W', 'gag:papers', 'ഇത് അറിയാതെ ബാങ്കിലേക്ക് ഓടാൻ നിൽക്കുകയായിരുന്നു ഞാൻ!'), ('K', 'react:laugh', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, ഞങ്ങൾ മറുപടി നൽകാം.')],
 'NORKA വായ്പയ്ക്ക് നിബന്ധനകൾ\nമനസ്സിലാക്കി അപേക്ഷിക്കൂ.', topics.CTAS['nri'][1], example='ജോൺസൺ', theme='new', opener='gulf',
 cap_ml='പ്രവാസം അവസാനിപ്പിച്ച് നാട്ടിൽ തിരിച്ചെത്തി ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് NORKA NDPREM പദ്ധതി വഴി ബാങ്കുകൾ മുഖേന വായ്പ ലഭിക്കും. കുറഞ്ഞത് 2 വർഷമെങ്കിലും വിദേശത്ത് ജോലി ചെയ്തവർക്കാണ് അർഹത. വായ്പ കൃത്യമായി തിരിച്ചടയ്ക്കുന്നവർക്ക് പലിശ സബ്സിഡിയും ലഭിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Keralites returning after at least 2 years abroad can apply for NORKA NDPREM business loans through partner banks. Capital subsidy up to 3 lakh and interest subsidy for prompt repayment are available. What doubts do you have about this scheme?',
 cap_mg='Galphil ninnu thirike ethia pravasikalppu NORKA NDPREM vazhi business loan labhikkumo? Eligibility rules ennivaye patti ningalkku enthanu samshayam? Comment cheyyu.')


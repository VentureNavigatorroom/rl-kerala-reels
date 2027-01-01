# dpr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd338', 'pmegp_dpr', 'B', 'home', 'PMEGP അപേക്ഷ\nഇപ്പോൾ സമർപ്പിക്കാൻ\nപറ്റുമോ?', [('A', 'wide', 'അരുണേ, PMEGP വഴി ലോൺ എടുക്കാൻ പോർട്ടലിൽ നോക്കിയിട്ട് കിട്ടുന്നില്ലല്ലോ.'), ('V', 'V', 'സ്നേഹേ, പുതിയ ഗൈഡ്\u200cലൈൻസ് വരുന്നത് വരെ അപേക്ഷകൾ താൽക്കാലികമായി നിർത്തിയിരിക്കുകയാണ്.'), ('A', 'A', 'അതുവരെ വെറുതെ ഇരിക്കണോ അതോ മറ്റ് വഴികൾ ഉണ്ടോ?'), ('V', 'wide', 'റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കൂ, മുദ്ര അല്ലെങ്കിൽ CGTMSE ലോണുകൾ നോക്കാം.')],
 'തയ്യാറെടുപ്പുകൾ തുടരട്ടെ\nഅവസരങ്ങൾ വരും', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP അപേക്ഷകൾ പുതിയ നിയമങ്ങൾ വരുന്നത് വരെ താൽക്കാലികമായി നിർത്തിയിരിക്കുകയാണ്. ഈ സമയത്ത് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി ബാങ്കുമായി മുദ്ര ലോണുകളെ കുറിച്ച് സംസാരിക്കാവുന്നതാണ്. ഇതിനെ കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='PMEGP applications are temporarily paused until new guidelines are out. Use this time to prepare your project report and discuss Mudra loans with your bank. Want to know more?',
 cap_mg='PMEGP apekshakal puthiya niyamangal varunnathu vare thalkalamayi nirthiyirikkayanu. Ee samayathu project report thayyarakki bankumayi Mudra loanukale kurichu samsarikkaavunnathaanu. Ithine kurichu kooduthal ariyano?')

duo('dpd339', 'working_capital', 'B', 'library', 'ബാങ്ക് ചോദിക്കുന്ന\nസിഎംഎ ഡാറ്റ\nഎന്തിനാണ്?', [('A', 'wide', 'അനൂപേ, വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന് ബാങ്ക് സിഎംഎ ഡാറ്റ ചോദിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, നിങ്ങളുടെ കഴിഞ്ഞ വർഷത്തെയും വരാനിരിക്കുന്ന വർഷത്തെയും കണക്കുകൾ ആണോ?'), ('A', 'A', 'അതെ, സ്റ്റോക്കിനും ശമ്പളത്തിനും ഉള്ള പണം തിരിച്ചടക്കാൻ പറ്റുമോ എന്ന് നോക്കാനാണ്.'), ('V', 'wide', 'സാധാരണയായി ഇത് ഒരു CA ആണ് തയ്യാറാക്കി സാക്ഷ്യപ്പെടുത്തുന്നത്.')],
 'കൃത്യമായ കണക്കുകൾ\nലോൺ എളുപ്പമാക്കും', topics.CTAS['dpr'][0], theme='crm',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് ബാങ്കുകൾ സിഎംഎ ഡാറ്റ ആവശ്യപ്പെടാറുണ്ട്. ഇത് ബിസിനസിന്റെ സാമ്പത്തിക ആരോഗ്യം അളക്കാൻ ബാങ്കിനെ സഹായിക്കുന്നു. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Banks ask for CMA data for working capital loans to assess the financial health of the business. What doubts do you have about this? Comment below, we will make reels for good questions.',
 cap_mg='Working capital loanukalkku bankukal CMA data aavashyappedaarundu. Ith businessinte saambathika aarogyam alakkan bankine sahayikkunnu. Ningalkku ithil enthu samshayamannu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum')

duo('dpd342', 'term_loan', 'B', 'classroom', 'റിപ്പോർട്ടിലെ DSCR\nഎന്നാൽ എന്താണ്?', [('A', 'wide', 'ആദർശേ, ബാങ്ക് മാനേജർ ഡി.പി.ആറിലെ DSCR കുറവാണെന്ന് പറയുന്നു.'), ('V', 'V', 'നിമ്മീ, ലോൺ തിരിച്ചടയ്ക്കാൻ ബിസിനസിന് ശേഷിയുണ്ടോ എന്ന് നോക്കുന്ന കണക്കാണോ അത്?'), ('A', 'A', 'അതെ, ലാഭത്തിൽ നിന്ന് ലോൺ തിരിച്ചടയ്ക്കാൻ എത്രത്തോളം സാധിക്കും എന്നാണ് നോക്കുന്നത്.'), ('V', 'wide', 'ഈ അനുപാതം കൃത്യമാണെങ്കിൽ ബാങ്കിന് ലോൺ നൽകാൻ ധൈര്യം കൂടും.')],
 'തിരിച്ചടവ് ശേഷി\nബാങ്കിന് പ്രധാനം', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിലെ പ്രധാനപ്പെട്ട ഒരു ഘടകമാണ് DSCR. ബിസിനസിൽ നിന്നുള്ള ലാഭം കൊണ്ട് ലോൺ തിരിച്ചടയ്ക്കാൻ സാധിക്കുമോ എന്ന് ബാങ്ക് ഇതിലൂടെ മനസ്സിലാക്കുന്നു. ഇതിനെ കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='DSCR is a key factor in a project report. It helps the bank understand if the business profit can cover the loan repayment. Want to know more?',
 cap_mg='Project reportile pradhanappetta oru ghatakamanu DSCR. Businessil ninnulla labham kondu loan thirichadaykkan sadhikkumo ennu bank ithiloode manassilakkunnu. Ithine kurichu kooduthal ariyano?')


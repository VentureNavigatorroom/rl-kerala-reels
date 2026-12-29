# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd276', 'pmegp_dpr', 'B', 'library', 'PMEGP സ്കീമിൽ പുതിയ അപേക്ഷ ഇപ്പോൾ\nകിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് എന്തുകൊണ്ടാണ്?'), ('A', 'A', 'മാർഗ്ഗനിർദ്ദേശങ്ങൾ മാറുന്നതുവരെ പോർട്ടൽ താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുന്നു.'), ('V', 'wide', 'ഈ സമയത്ത് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nവെക്കുക, അടുത്ത ഘട്ടത്തിന്\nസഹായിക്കും.', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP സ്കീമിലെ പുതിയ അപേക്ഷകളെക്കുറിച്ചുള്ള പ്രധാന വിവരങ്ങൾ അറിയൂ. ഈ ഇടവേളയിൽ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Important updates on PMEGP applications and what to do right now. What are your doubts about this?',
 cap_mg='PMEGP schemeile puthiya abekshakalukkurichulla vivarangal ariyu. Ee idavelayil project report thayaarakki vekkuka.')

duo('dpt278', 'expansion', 'B', 'home', '3 കാര്യം: ബിസിനസ് വിപുലീകരണത്തിന്\nഡി.പി.ആർ', [('A', 'wide', 'അരുണേ, രണ്ടാമത്തെ ബ്രാഞ്ച് തുടങ്ങാൻ ലോൺ ചോദിക്കുമ്പോൾ.'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെയാണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'മുൻകാല ലാഭവും പുതിയ ചെലവുകളും കൃത്യമായി കാണിക്കണം.'), ('V', 'wide', 'കണക്കുകൾ തമ്മിൽ പൊരുത്തക്കേട് ഉണ്ടാകരുത്.')],
 'വിപുലീകരണത്തിന് വ്യക്തമായ\nകണക്ക് വേണം, അന്വേഷണങ്ങൾ\nഒഴിവാക്കാം.', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='ബിസിനസ് വിപുലീകരണത്തിന് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. ഈ പോസ്റ്റ് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to keep in mind when preparing a project report for business expansion. Send this to a friend.',
 cap_mg='Business vipulikaranathinu project report thayaarakkuvtol sradhikkenda moonnu karyangal. Ee post koottukarkku ayachu kodukku.')

duo('dpd279', 'working_capital', 'B', 'metro', 'സിസി ലോണിന് എന്തിനാണ് സി.എം.എ ഡാറ്റ?', [('A', 'wide', 'കിരണേ, വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന് അപേക്ഷിക്കുമ്പോൾ സി.എം.എ ഡാറ്റ ചോദിക്കും.'), ('V', 'V', 'അഞ്ജലീ, അത് എന്താണ്?'), ('A', 'A', 'കമ്പനിയുടെ ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റും പ്രൊജക്ഷനും ആണ്.'), ('V', 'wide', 'ബാങ്കുകൾ ഇത് വഴി തിരിച്ചടവ് ശേഷി പരിശോധിക്കുന്നു.')],
 'കണക്കുകൾ പരിശോധിക്കാൻ സി.എം.എ\nവേണം, ബാങ്ക് അനുമതി\nവേഗത്തിലാകും.', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് സി.എം.എ ഡാറ്റ എന്തിനാണ് ചോദിക്കുന്നത് എന്ന് അറിയാമോ? ബാങ്ക് പരിശോധനയെക്കുറിച്ചുള്ള സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Why banks ask for CMA data for working capital loans. Drop your questions in comments below.',
 cap_mg='Working capital loanukalkku CMA data enthinan chodikkunnathu enn ariyaamo? Bank parisodhanayile samshayangal comment cheyyoo.')

duo('dpd281', 'expansion', 'B', 'gym', 'പുതിയ ബിസിനസും വിപുലീകരണവും\nതമ്മിലുള്ള വ്യത്യാസം', [('A', 'wide', 'ജസ്റ്റിനേ, പുതിയ സംരംഭവും നിലവിലുള്ള ബിസിനസ് വളർച്ചയും.'), ('V', 'V', 'റിയാ, ഇവ രണ്ടിനും പ്രൊജക്ട് റിപ്പോർട്ട് ആവശ്യമുണ്ടോ?'), ('A', 'A', 'രണ്ടിനും ലക്ഷ്യങ്ങളും കണക്കുകളും വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'അതനുസരിച്ചാണ് ബാങ്ക് രേഖകൾ പരിശോധിക്കുന്നത്.')],
 'വ്യത്യസ്ത ആവശ്യങ്ങൾക്ക് തനിയെ\nപ്ലാൻ വേണം, ബാങ്ക് നടപടികൾ\nമാറും.', topics.CTAS['dpr'][1], theme='new',
 cap_ml='പുതിയ ബിസിനസും വിപുലീകരണവും തമ്മിലുള്ള പ്രൊജക്ട് റിപ്പോർട്ട് വ്യത്യാസങ്ങൾ അറിയൂ. ഈ പോസ്റ്റ് നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand the difference between project reports for new businesses versus expansion. Send this to your entrepreneur friend.',
 cap_mg='Puthiya businessum vipulikaranavum thammilulla project report vyathyasangal ariyu. Ee post business koottukarkku ayachu kodukku.')


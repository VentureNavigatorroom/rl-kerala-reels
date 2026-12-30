# dpr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd297', 'pmegp_dpr', 'B', 'home', 'PMEGP അപേക്ഷ\nഇപ്പോൾ നൽകാൻ\nകഴിയുമോ?', [('A', 'wide', 'അരുണേ, PMEGP വഴി ലോണിന് അപേക്ഷിക്കാൻ പോർട്ടലിൽ സാധിക്കുന്നില്ലല്ലോ.'), ('V', 'V', 'സ്നേഹേ, പുതിയ ഗൈഡ്\u200cലൈൻ വരുന്നത് വരെ അപേക്ഷകൾ തൽക്കാലം നിർത്തി വെച്ചിരിക്കുകയാണ്.'), ('A', 'A', 'അതുവരെ വെറുതെ ഇരിക്കണോ? അതോ വേറെ എന്തെങ്കിലും വഴി ഉണ്ടോ?'), ('V', 'wide', 'DPR തയ്യാറാക്കി വെക്കാം. ബാങ്കിൽ മുദ്ര ലോണിനെ കുറിച്ച് ചോദിക്കാവുന്നതാണ്.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nബാങ്കിനെ സമീപിക്കൂ', topics.CTAS['dpr'][0], theme='new',
 cap_ml='PMEGP 2.0 പോർട്ടലിൽ പുതിയ അപേക്ഷകൾ തൽക്കാലം സ്വീകരിക്കുന്നില്ല. പദ്ധതിയുടെ പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ കാത്തിരിക്കണം. അതുവരെ സമയം കളയാതെ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാവുന്നതാണ്.',
 cap_en='Fresh applications on the PMEGP 2.0 portal are currently paused pending new guidelines. Use this time to prepare your project report and explore Mudra loans. Have you faced this issue while applying?',
 cap_mg='PMEGP 2.0 portalil puthiya apekshakal thalkalam sweekarikunnilla. Padhathiyude puthiya marganirdeshangal varunnathu vare kathirikkanam. Athuvare samayam kalayathe project report thayyaraki vekkavunnathannu.')

duo('dpd298', 'working_capital', 'B', 'library', 'എന്താണ് ഈ\nCMA ഡാറ്റ?', [('A', 'wide', 'അനൂപേ, ബാങ്കിൽ നിന്ന് സിസി ലോൺ ചോദിച്ചപ്പോൾ CMA ഡാറ്റ വേണമെന്ന് പറഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് വെറും റിപ്പോർട്ട് അല്ലേ? എന്തിനാണ് ഇത്ര നിർബന്ധം പിടിക്കുന്നത്?'), ('A', 'A', 'വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് ബാങ്ക് ചോദിക്കുന്ന സാമ്പത്തിക കണക്കുകളാണിവ.'), ('V', 'wide', 'കഴിഞ്ഞ വർഷത്തെ കണക്കും വരും വർഷത്തെ പ്രതീക്ഷകളും ഇതിൽ വേണം.')],
 'കണക്കുകൾ കൃത്യമെങ്കിൽ\nലോൺ നടപടി വേഗത്തിലാകും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്കും വലിയ തുകയുടെ ലോണുകൾക്കും ബാങ്കുകൾ സാധാരണയായി CMA ഡാറ്റ ആവശ്യപ്പെടാറുണ്ട്. ഇത് സാധാരണയായി ഒരു CA ആണ് തയ്യാറാക്കി നൽകുന്നത്. നിങ്ങളുടെ ബാങ്ക് ഇത് ചോദിച്ചിട്ടുണ്ടോ?',
 cap_en='Banks usually request CMA data for working capital and larger loans. This standard set of financial projections is typically prepared by a CA. Has your bank requested this document?',
 cap_mg='Working capital loonukalkkum valiya thukayude loonukalkkum bankukal sadharanayayi CMA data aavashyapedarundu. Ithu sadharanayayi oru CA aanu thayyaraki nalkunnathu. Ningalude bank ithu chodichittundo?')

duo('dpd299', 'expansion', 'A', 'rooftop', 'ബിസിനസ് വളർത്താൻ\nപഴയ റിപ്പോർട്ട്\nമതിയോ?', [('A', 'wide', 'ശ്യാമേ, രണ്ടാമത്തെ യൂണിറ്റ് തുടങ്ങാൻ ലോൺ വേണം. പഴയ DPR കൊടുത്താൽ പോരേ?'), ('V', 'V', 'ആര്യേ, പോര. പുതിയ യൂണിറ്റിന്റെ മെഷീനുകളും ചിലവുകളും ലാഭവും കാണിക്കണം.'), ('A', 'A', 'പഴയ ബിസിനസ് നന്നായി പോകുന്നുണ്ടെന്ന് ബാങ്കിന് എങ്ങനെ മനസ്സിലാകും?'), ('V', 'wide', 'നിലവിലെ ലാഭവും പുതിയ സാധ്യതകളും ചേർത്ത് റിപ്പോർട്ട് പുതുക്കി നൽകണം.')],
 'ഈ വീഡിയോ\nനിങ്ങളുടെ ബിസിനസ് സുഹൃത്തിന്', topics.CTAS['dpr'][0], theme='crm',
 cap_ml='ബിസിനസ് വിപുലീകരിക്കുമ്പോൾ പുതിയ കണക്കുകൾ ഉൾപ്പെടുത്തിയ പ്രൊജക്ട് റിപ്പോർട്ട് ആവശ്യമാണ്. പഴയ കണക്കുകൾ മാത്രം വെച്ച് പുതിയ ലോൺ ലഭിക്കില്ല. ബിസിനസ് വളർത്താൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="When expanding your business, you need an updated project report reflecting new costs and projections. Your old report won't suffice for a new loan. Send this to a friend who is planning to expand their business.",
 cap_mg='Business vipuleekarikumbol puthiya kanakkukal ulppeduthiya project report aavashyamanu. Pazhaya kanakkukal mathram vechu puthiya loon labhikkilla. Business valarthan aagrahikkunna suhruthinu ithu ayachu kodukkoo.')

duo('dpd300', 'term_loan', 'B', 'metro', 'DSCR കുറവാണെന്ന്\nബാങ്ക് പറഞ്ഞു', [('A', 'wide', 'കിരണേ, പ്രൊജക്ട് റിപ്പോർട്ട് കൊടുത്തു. പക്ഷേ DSCR കുറവാണെന്ന് ബാങ്ക് പറയുന്നു.'), ('V', 'V', 'അഞ്ജലീ, എന്താണ് ഈ സംഭവം? ബിസിനസ് ലാഭത്തിലാണെന്ന് എഴുതിയിട്ടുണ്ടല്ലോ.'), ('A', 'A', 'ലോൺ തിരിച്ചടയ്ക്കാൻ ബിസിനസിൽ നിന്ന് മതിയായ ലാഭം ഉണ്ടോ എന്നാണ് ഇതിലൂടെ നോക്കുന്നത്.'), ('V', 'wide', 'ചിലവുകൾ കുറച്ചും ലാഭം കൃത്യമാക്കിയും റിപ്പോർട്ട് വീണ്ടും പരിശോധിക്കണം.')],
 'തിരിച്ചടവ് ശേഷി\nബാങ്കിന് പ്രധാനം', topics.CTAS['dpr'][1], theme='new',
 cap_ml='ലോൺ തിരിച്ചടയ്ക്കാനുള്ള നിങ്ങളുടെ ബിസിനസിന്റെ ശേഷിയാണ് DSCR സൂചിപ്പിക്കുന്നത്. പ്രൊജക്ട് റിപ്പോർട്ടിൽ ഈ കണക്ക് കൃത്യമല്ലെങ്കിൽ ലോൺ ലഭിക്കാൻ പ്രയാസമായിരിക്കും. നിങ്ങളുടെ റിപ്പോർട്ടിൽ ഇത് എത്രയാണെന്ന് നോക്കിയിട്ടുണ്ടോ?',
 cap_en="DSCR indicates your business's ability to repay a loan. If this ratio is not satisfactory in your project report, getting a loan approved will be difficult. Have you checked this in your report?",
 cap_mg='Loon thirichadaykkannulla ningalude businessinte sheshiyannu DSCR suchippikkunnathu. Project reportil ee kanakku krithyamallengil loon labhikkan prayasamayirikkum. Ningalude reportil ithu ethrayannu nokkiyittundo?')

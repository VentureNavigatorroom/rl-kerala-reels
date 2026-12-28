# dpr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd262', 'pmegp_dpr', 'A', 'home', 'PMEGP വഴി ഇപ്പോൾ\nലോൺ എടുക്കാൻ\nപറ്റുമോ?', [('A', 'wide', 'അരുണേ, പുതിയ ബിസിനസ് തുടങ്ങാൻ PMEGP വഴി അപേക്ഷിക്കാൻ നോക്കുകയാണ്.'), ('V', 'V', 'സ്നേഹേ, ആ പോർട്ടലിൽ ഇപ്പോൾ പുതിയ അപേക്ഷകൾ എടുക്കുന്നില്ലല്ലോ?'), ('A', 'A', 'അതെ, പുതിയ നിയമങ്ങൾ വരുന്നത് വരെ അത് താൽക്കാലികമായി നിർത്തിയിരിക്കുകയാണ്.'), ('V', 'wide', 'അതുവരെ മുദ്ര ലോണുകളെക്കുറിച്ച് ബാങ്കിനോട് ചോദിക്കാവുന്നതാണ്.')],
 'പുതിയ മാറ്റങ്ങൾ\nഅറിഞ്ഞു നീങ്ങുക', topics.CTAS['dpr'][0], theme='new',
 cap_ml='PMEGP വഴി പുതിയ അപേക്ഷകൾ നൽകുന്നത് ഇപ്പോൾ താൽക്കാലികമായി നിർത്തിയിരിക്കുകയാണ്. പുതിയ മാർഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ കാത്തിരിക്കണം. അതുവരെ മുദ്ര ലോണുകളെക്കുറിച്ച് ബാങ്കിനോട് ചോദിക്കാവുന്നതാണ്.',
 cap_en='New applications for PMEGP are currently paused. You must wait for the revised guidelines. Meanwhile, you can enquire with your bank about Mudra loans.',
 cap_mg='PMEGP vazhi puthiya apekshakal nalkunnath ippol thalkkalikamayi nirthiyirikkukayanu. Puthiya marganirdeshangal varunnathu vare kathirickanam. Athuvare Mudra loanukale kurichu bankinodu chodikkyavunnathannu.')

duo('dpd263', 'expansion', 'B', 'beach', 'രണ്ടാമത്തെ യൂണിറ്റ്\nതുടങ്ങാൻ ലോൺ\nകിട്ടാൻ എളുപ്പമാണോ?', [('A', 'wide', 'നിഖിലേ, ബിസിനസ് വിപുലീകരിക്കാൻ ലോൺ വേണം, പഴയ റിപ്പോർട്ട് മതിയോ?'), ('V', 'V', 'ദിവ്യേ, പോര, പുതിയ മെഷീനുകളും വിപണിയും ചേർത്ത റിപ്പോർട്ട് വേണം.'), ('A', 'A', 'പഴയ ബിസിനസിന്റെ പ്രകടനം കൂടി ബാങ്ക് പരിശോധിക്കുമല്ലോ?'), ('V', 'wide', 'അതെ, കഴിഞ്ഞ വർഷത്തെ ലാഭവും പുതിയ സാധ്യതയും നോക്കിയേ ലോൺ തരൂ.')],
 'വിപുലീകരണത്തിന്\nപുതിയ റിപ്പോർട്ട്', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബിസിനസ് വിപുലീകരിക്കുമ്പോൾ പഴയ പ്രൊജക്ട് റിപ്പോർട്ട് മാത്രം പോരാ. പുതിയ ആവശ്യങ്ങളും പഴയ പ്രകടനവും വ്യക്തമാക്കുന്ന റിപ്പോർട്ട് തയ്യാറാക്കണം. ഈ വീഡിയോ ഉപകാരപ്പെടുന്ന ആൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='An old project report is not enough when expanding your business. You need a new report highlighting new requirements and past performance. Send this to someone who needs it.',
 cap_mg='Business vipulikarikkumbol pazhaya project report mathram pora. Puthiya avashyangalum pazhaya prakadanavum vyakthamakkunna report thayyarakkanam. Ee video upakarappedunna aalkku ayachu kodukkoo.')

duo('dpd264', 'working_capital', 'A', 'library', 'CMA ഡാറ്റ എന്നാൽ\nഎന്താണെന്ന്\nഅറിയാമോ?', [('A', 'wide', 'അനൂപേ, വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന് ബാങ്ക് CMA ഡാറ്റ ചോദിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതെന്താണ്? സാധാരണ പ്രൊജക്ട് റിപ്പോർട്ട് പോരേ?'), ('A', 'A', 'ഇത് ബിസിനസിന്റെ സാമ്പത്തിക സ്ഥിതി കാണിക്കുന്ന സ്റ്റേറ്റ്\u200cമെന്റാണ്.'), ('V', 'wide', 'സാധാരണയായി ഒരു CA ആണ് ഈ കണക്കുകൾ തയ്യാറാക്കി നൽകുന്നത്.')],
 'ബാങ്ക് ചോദിക്കുന്ന\nകൃത്യമായ കണക്കുകൾ', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്കുകൾ വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്കായി CMA ഡാറ്റ ആവശ്യപ്പെടാറുണ്ട്. ഇത് ബിസിനസിന്റെ സാമ്പത്തിക ആരോഗ്യം വിലയിരുത്താനാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Banks often ask for CMA data for working capital loans to assess the financial health of the business. Do you have any doubts about this? Comment below.',
 cap_mg='Bankukal working capital loanukalkkayi CMA data avashyappedarundu. Ith businessinte sambathika arogyam vilayiruthananu. Ningalkku ithil enthu samshayam aanu? Comment cheyyu.')

duo('dpd265', 'term_loan', 'B', 'rooftop', 'റിപ്പോർട്ടിലെ\nനമ്പറുകൾ തെറ്റിയാൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'ശ്യാമേ, റിപ്പോർട്ടിൽ വിൽപ്പനയുടെ കണക്ക് കുറച്ച് കൂട്ടി കാണിച്ചാലോ?'), ('V', 'V', 'ആര്യേ, അത് വലിയ വിനയാകും, ബാങ്ക് ചോദിക്കുന്ന ചോദ്യങ്ങൾക്ക് മറുപടി നൽകണം.'), ('A', 'A', 'കണക്കുകൾ തമ്മിൽ ചേരുന്നില്ലെങ്കിൽ ലോൺ അപേക്ഷ തള്ളിയേക്കാം.'), ('V', 'wide', 'യാഥാർത്ഥ്യമായ കണക്കുകൾ മാത്രം റിപ്പോർട്ടിൽ ഉൾപ്പെടുത്തുക.')],
 'യഥാർത്ഥ കണക്കുകൾ\nവിശ്വാസ്യത നൽകുന്നു', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിലെ കണക്കുകൾ എപ്പോഴും യാഥാർത്ഥ്യവുമായി പൊരുത്തപ്പെടണം. പെരുപ്പിച്ചു കാണിക്കുന്ന കണക്കുകൾ ലോൺ തള്ളാൻ കാരണമാകും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Numbers in a project report must always be realistic. Inflated projections can lead to loan rejection. What doubts do you have? Comment below.',
 cap_mg='Project reportile kanakkukal eppozhum yadharthyavumayi poruthappedanam. Peruphippu kanikkunna kanakkukal loan thallan karanamakum. Ningalkku ithil enthu samshayam aanu? Comment cheyyu.')

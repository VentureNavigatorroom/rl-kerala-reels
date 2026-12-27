# deck: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dkd173', 'first_raise_deck', 'B', 'office', 'ഇൻവെസ്റ്റർ ഡെക്കിൽ\nതെറ്റായ കണക്കുകൾ\nനൽകിയാൽ?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ ഡെക്കിൽ ട്രാക്ഷൻ കാണിക്കുമ്പോൾ കൃത്യമായ കണക്ക് വേണം.'), ('V', 'V', 'നേഹ, പ്രൊജക്ഷനുമായി കണക്ക് മാറിയാൽ ഇൻവെസ്റ്റർക്ക് വിശ്വാസം പോകുമോ?'), ('A', 'A', 'കണക്കുകൾ ഡാറ്റാ റൂമുമായി പൂർണ്ണമായി ഒത്തുപോകണം.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ നൽകുന്നത് വിശ്വാസം കൂട്ടും.')],
 'തെറ്റായ കണക്ക്\nവിശ്വാസം കളയും', topics.CTAS['deck'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർ ഡെക്കിൽ നൽകുന്ന കണക്കുകൾ പ്രൊജക്ഷനുമായും ഡാറ്റാ റൂമുമായും ഒത്തുപോകണം. തെറ്റായ വിവരങ്ങൾ നൽകുന്നത് വിശ്വാസ്യത നഷ്ടപ്പെടുത്തും. നിങ്ങളുടെ ഡെക്ക് തയാറാക്കുന്നതിൽ എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Numbers in your pitch deck must match your financial projections and data room. Discrepancies reduce trust with investors. Do you have any doubts about preparing your deck?',
 cap_mg='Investor deck-il nalkunna kanakukal projections-umayi othupokanam. Cheyyunnathil enthenkilum samshayam undo?')

duo('dkd174', 'grant_deck', 'A', 'library', 'ഗ്രാന്റ് ഡെക്കിൽ\nഎന്തൊക്കെ\nവേണം?', [('A', 'wide', 'അനൂപേ, കെഎസ്യുഎം ഗ്രാന്റ് ഡെക്കിൽ പണം എന്തിന് വേണം എന്ന് വ്യക്തമാക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഐഡിയ മാത്രം പോരേ ഗ്രാന്റ് കിട്ടാൻ?'), ('A', 'A', 'ഐഡിയയും ബിസിനസ് സ്റ്റേജും ടീമും പണത്തിന്റെ ഉപയോഗവും കാണിക്കണം.'), ('V', 'wide', 'ഗ്രാന്റ് ഡെക്കിൽ പണത്തിന്റെ ഉപയോഗം കൃത്യമായി പറയുക.')],
 'കൃത്യമായ പ്ലാൻ\nഗ്രാന്റിന് വേണം', topics.CTAS['deck'][0], theme='new',
 cap_ml='കെഎസ്യുഎം പോലെയുള്ള ഗ്രാന്റുകൾക്ക് അപേക്ഷിക്കുമ്പോൾ നിങ്ങളുടെ ഐഡിയയും ടീമും പണം എങ്ങനെ ഉപയോഗിക്കുമെന്നും വ്യക്തമാക്കണം. ശരിയായ വിവരങ്ങൾ ഉൾപ്പെടുത്തിയ ഡെക്ക് തയാറാക്കുക. ഗ്രാന്റ് അപേക്ഷകളെക്കുറിച്ച് കൂടുതൽ അറിയണമെന്നുണ്ടോ?',
 cap_en='When applying for KSUM grants, your deck must detail the idea, team, stage, and use of funds. Prepare your slides clearly. Want to know more about grant applications?',
 cap_mg='KSUM grant application deck-il idea, team, use of funds nannayi kanikkanam. Grant details koobuthal ariyanamo?')

duo('dkd175', 'bank_deck', 'A', 'home', 'ബാങ്ക് ഡെക്കിൽ\nഎന്താണ് കാണിക്കേണ്ടത്?', [('A', 'wide', 'അരുണേ, ബാങ്ക് ലോണിനുള്ള ഡെക്കിൽ തിരിച്ചടവ് ശേഷിയാണ് കാണിക്കേണ്ടത്.'), ('V', 'V', 'സ്നേഹേ, ഇൻവെസ്റ്റർ ഡെക്ക് കൊടുത്താൽ ബാങ്ക് ലോൺ തരില്ലേ?'), ('A', 'A', 'ക്യാഷ് ഫ്ലോയും തിരിച്ചടവ് ശേഷിയും സെക്യൂരിറ്റിയുമാണ് ബാങ്ക് നോക്കുന്നത്.'), ('V', 'wide', 'ബാങ്കിന് വേണ്ടത് ക്യാഷ് ഫ്ലോ വ്യക്തമാക്കുന്ന വിവരങ്ങളാണ്.')],
 'ബാങ്കിന് വേണം\nതിരിച്ചടവ് ശേഷി', topics.CTAS['deck'][1], theme='crm',
 cap_ml='ബാങ്കുകൾക്ക് നൽകുന്ന ഡെക്കിൽ ബിസിനസിന്റെ ക്യാഷ് ഫ്ലോയും വായ്പ തിരിച്ചടയ്ക്കാനുള്ള ശേഷിയുമാണ് പ്രധാനം. ഇൻവെസ്റ്റർ ഡെക്കിൽ നിന്ന് വ്യത്യസ്തമാണ് ബാങ്ക് ഡെക്ക്. ബാങ്ക് ഡെക്കിനെക്കുറിച്ച് സംശയങ്ങളുണ്ടോ?',
 cap_en='Bank decks differ from investor decks as lenders focus on cash flow, repayment capacity, and security. Ensure your presentation highlights financial stability. Got questions on bank decks?',
 cap_mg='Bank loan deck-il cash flow-um repayment capacity-yum aanu pradhani. Bank presentation-il samshayam undo?')

duo('dkt176', 'first_raise_deck', 'B', 'rooftop', '3 കാര്യം:\nഇൻവെസ്റ്റർ ഡെക്ക്\nതയാറാക്കുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ ഡെക്ക് തയാറാക്കുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക.'), ('V', 'V', 'ആര്യേ, ഒരു സ്ലൈഡിൽ ഒരു ഐഡിയ മാത്രം കൊടുക്കുന്നതാണോ നല്ലത്?'), ('A', 'A', 'പ്രശ്നവും പരിഹാരവും ടീമും സാമ്പത്തിക വശവും വ്യക്തമായി എഴുതുക.'), ('V', 'wide', 'വ്യക്തവും ലളിതവുമായ സ്ലൈഡുകളാണ് ഇൻവെസ്റ്റർക്ക് ആവശ്യം.')],
 'വ്യക്തമായ ഡെക്ക്\nശരിയായ സന്ദേശം', topics.CTAS['deck'][0], theme='tip',
 cap_ml='ഇൻവെസ്റ്റർ ഡെക്ക് തയാറാക്കുമ്പോൾ ലളിതമായ ഡിസൈനും വ്യക്തമായ ആശയങ്ങളും ഉപയോഗിക്കുക. ഒരു സ്ലൈഡിൽ ഒരു കാര്യം മാത്രം വ്യക്തമാക്കുക. നിങ്ങളുടെ ഡെക്കിന്റെ ഘടന മാറ്റേണ്ടതുണ്ടോ?',
 cap_en='Keep investor pitch decks simple and focused. Address the problem, solution, market, and team clearly with one idea per slide. Need assistance with structuring your pitch deck?',
 cap_mg='Investor deck tayarakkumbol simple design-um clear points-um use cheyyuk. Presentation tayarakkan samshayam undo?')

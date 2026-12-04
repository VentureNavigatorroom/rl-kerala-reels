# deck: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('dkd126', 'sales_deck', 'A', 'office', 'ക്ലയന്റിന് അയച്ചത്\nഇൻവെസ്റ്റർ ഡെക്ക്', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റിനെ കാണാൻ പോയപ്പോൾ ബിസിനസ് മോഡലും ഫണ്ടും കാണിച്ചു.'), ('V', 'V', 'നേഹ, അവർക്ക് ഇൻവെസ്റ്റർ ഡെക്ക് അല്ല ആവശ്യമായിരുന്നത്.'), ('A', 'A', 'ക്ലയന്റ് ഡെക്കിൽ അവരുടെ പ്രശ്നവും നമ്മളുടെ പരിഹാരവും വ്യക്തമാക്കണം.'), ('V', 'wide', 'കസ്റ്റമർ ഡെക്ക് ഉപഭോക്താവിന്റെ ആവശ്യത്തിന് അനുസരിച്ചായിരിക്കണം.')],
 'ക്ലയന്റിന് വേണ്ടത്\nഅവരുടെ പരിഹാരം', topics.CTAS['deck'][1], theme='crm',
 cap_ml='ക്ലയന്റുകൾക്ക് നൽകേണ്ട ഡെക്കിൽ അവരുടെ പ്രശ്നവും അതിനുള്ള പരിഹാരവുമാണ് വ്യക്തമാക്കേണ്ടത്. പ്രോസസും തെളിവുകളും അതിൽ ഉൾപ്പെടുത്താം. നിങ്ങളുടെ ബിസിനസ് ഡെക്ക് തയ്യാറാണോ?',
 cap_en='A sales deck for clients should focus on their problem and your solution. Include proof and your process clearly. Is your sales deck ready?',
 cap_mg='Client-nu nalkenda deck-il avarude prashnavum athinulla pariharavum aanu vyakthamakkendath. Process-um thelivukalum athil ulppetuthham. Ningalude business deck ready aano?')

duo('dkd127', 'bank_deck', 'B', 'home', 'ബാങ്ക് ലോണിന്\nഇൻവെസ്റ്റർ ഡെക്ക് പോരാ', [('A', 'wide', 'അരുണേ, ബാങ്കിൽ കാണിക്കാൻ ഇൻവെസ്റ്റർ സ്ലൈഡുകൾ മാത്രം പോരാ.'), ('V', 'V', 'സ്നേഹേ, ബാങ്ക് പ്രധാനമായി നോക്കുന്നത് എന്തിനാണ്?'), ('A', 'A', 'പണം തിരിച്ചടക്കാനുള്ള ശേഷിയും തിരിച്ചടവ് രീതിയും സുരക്ഷയുമാണ്.'), ('V', 'wide', 'ബാങ്ക് ഡെക്കിൽ കൃത്യമായ തിരിച്ചടവ് ശേഷി വ്യക്തമാക്കുക.')],
 'ബാങ്ക് നോക്കുന്നത്\nതിരിച്ചടവ് ശേഷി', topics.CTAS['deck'][0], theme='faq',
 cap_ml='ബാങ്ക് അല്ലെങ്കിൽ വായ്പാ സ്ഥാപനങ്ങൾക്ക് നൽകുന്ന ഡെക്കിൽ തിരിച്ചടവ് ശേഷിയും സുരക്ഷയുമാണ് പ്രധാനം. ഇൻവെസ്റ്റർ ഡെക്കിൽ നിന്ന് ഇത് വ്യത്യസ്തമാണ്. നിങ്ങളുടെ ബാങ്ക് ഡെക്ക് തയ്യാറാണോ?',
 cap_en='Lenders and banks look for repayment ability, cash flows, and security. This is different from an investor pitch deck. Have you prepared a lender deck?',
 cap_mg='Bank allenkil loan tharunna sthapanangalkk nalkunna deck-il thirichadavu sheshiyum surakshayum aanu pradhanam. Investor deck-il ninn ith vyathyasthamanu. Ningalude bank deck ready aano?')

duo('dkd129', 'first_raise_deck', 'A', 'rooftop', 'ഡെക്കിലെ നമ്പറുകൾ\nതെറ്റാൻ പാടില്ല', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ ഡെക്കിലെ നമ്പറുകൾ മാറ്റാൻ കഴിയുമോ?'), ('V', 'V', 'ആര്യേ, സാമ്പത്തിക വിവരങ്ങളുമായി വ്യത്യാസം വന്നാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ഡെക്കിലെ നമ്പറുകൾ പ്രൊജക്ഷനുമായും ഡാറ്റ റൂമായും ഒത്തുപോകണം.'), ('V', 'wide', 'തെറ്റായ കണക്കുകൾ വിശ്വസ്തത നഷ്ടപ്പെടുത്തും.')],
 'കണക്കുകളിൽ\nകൃത്യത വേണം', topics.CTAS['deck'][0], theme='faq',
 cap_ml='പിച്ച് ഡെക്കിലെ നമ്പറുകൾ നിങ്ങളുടെ ഫിനാൻഷ്യൽ പ്രൊജക്ഷനുകളുമായും വിവരങ്ങളുമായും കൃത്യമായി ഒത്തുപോകണം. വ്യത്യാസങ്ങൾ ഉണ്ടായാൽ വിശ്വസ്തത നഷ്ടപ്പെടും. നിങ്ങളുടെ ഡെക്കിലെ വിവരങ്ങൾ കൃത്യമാണോ?',
 cap_en='Numbers in your pitch deck must match your financial projections and data room. Discrepancies cause loss of trust. Are your deck numbers verified?',
 cap_mg='Pitch deck-ile number-ukal ningalude financial projection-ukalumaayi krithyamaayi othupokanam. Vyathyasangal undayaal vishwasthatha nashtappadum. Ningalude deck-ile vivarangal krithyamaano?')

duo('dkd130', 'demo_day', 'A', 'classroom', 'ഡെമോ ഡേ ഡെക്കിൽ\nഒരുപാട് സ്ലൈഡ് വേണ്ട', [('A', 'wide', 'ആദർശേ, പിച്ച് ഇവന്റിൽ ഇരുപത് സ്ലൈഡ് കാണിക്കാൻ കഴിഞ്ഞില്ല.'), ('V', 'V', 'നിമ്മീ, സമയം കുറവുള്ളപ്പോൾ എത്ര സ്ലൈഡ് വേണം?'), ('A', 'A', 'കുറഞ്ഞ സമയം കൊണ്ട് അവതരിപ്പിക്കാൻ ചുരുക്കം സ്ലൈഡുകൾ മതി.'), ('V', 'wide', 'സമയബന്ധിതമായ പിച്ചിന് കുറഞ്ഞ സ്ലൈഡുകൾ ഉപയോഗിക്കുക.')],
 'സമയത്തിന് അനുയോജ്യമായ\nസ്ലൈഡുകൾ ഉപയോഗിക്കൂ', topics.CTAS['deck'][1], theme='crm',
 cap_ml='ഡെമോ ഡേ അല്ലെങ്കിൽ പിച്ച് ഇവന്റുകളിൽ കുറഞ്ഞ സമയം മാത്രമാണ് ലഭിക്കുക. അതിനാൽ ചുരുക്കം സ്ലൈഡുകൾ മാത്രം ഉപയോഗിച്ച് കൃത്യമായി അവതരിപ്പിക്കുക. നിങ്ങൾ ഡെമോ ഡേയ്ക്ക് തയ്യാറാണോ?',
 cap_en='Demo days and pitch events have strict time limits. Use a short deck with concise slides to make your pitch effective. Ready for demo day?',
 cap_mg='Demo day allenkil pitch event-ukalil kuranja samayam mathramanu labhikkuka. Athinaal churukkam slide-ukal mathram upayogich krithyamaayi avatharippikkuka. Ningal demo day-kk ready aano?')

duo('dkd131', 'first_raise_deck', 'A', 'metro', 'മീറ്റിംഗിന് മുമ്പ്\nഡെക്ക് അയക്കണോ?', [('A', 'wide', 'കിരണേ, ഇൻവെസ്റ്ററെ നേരിൽ കാണുന്നതിന് മുമ്പ് എന്താണ് അയക്കേണ്ടത്?'), ('V', 'V', 'അഞ്ജലീ, മുഴുവൻ വലിയ ഡെക്ക് അയക്കണോ?'), ('A', 'A', 'മീറ്റിംഗിന് മുമ്പ് ഒറ്റ പേജ് ചുരുക്കം അയക്കുന്നതാണ് നല്ലത്.'), ('V', 'wide', 'വ്യക്തമായ കഥ ചുരുക്കം സ്ലൈഡിൽ നൽകുക.')],
 'കുറഞ്ഞ വരികളിൽ\nവ്യക്തത നൽകൂ', topics.CTAS['deck'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർമാർ കാണുന്നതിന് മുമ്പ് ബിസിനസിന്റെ പ്രധാന വിവരങ്ങൾ അടങ്ങിയ ഒറ്റ പേജ് ചുരുക്കം അയക്കുന്നത് സഹായകമാണ്. പ്രധാന വിവരങ്ങൾ എളുപ്പത്തിൽ മനസ്സിലാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ വിവരങ്ങൾ ചുരുക്കി തയ്യാറാക്കിയോ?',
 cap_en='Investors often review a concise summary or a short deck before agreeing to a meeting. Make sure your core business story is clear. Is your pitch clear?',
 cap_mg='Investor-maar kaanunnathinu mumbu business-inte pradhana vivarangal adangiya otta page churukkam ayakunnath sahayakamatsu. Pradhana vivarangal eluppathil manassilaakkan ith sahayikkum. Ningalude vivarangal churukki thayyaraakkyo?')

duo('dkt132', 'first_raise_deck', 'A', 'beach', '3 കാര്യം:\nഇൻവെസ്റ്റർ ഡെക്കിൽ വേണം', [('A', 'wide', 'നിഖിലേ, ഇൻവെസ്റ്റർ ഡെക്കിൽ എന്തൊക്കെ ഘടകങ്ങളാണ് പ്രധാനമായും വേണ്ടത്?'), ('V', 'V', 'ദിവ്യേ, ഏതൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'പ്രശ്നം, പരിഹാരം, മാർക്കറ്റ്, ടീം എന്നിവ വ്യക്തമായിരിക്കണം.'), ('V', 'wide', 'കൃത്യമായ പ്രസന്റേഷൻ കാര്യങ്ങൾ എളുപ്പമാക്കും.')],
 'വ്യക്തമായ ഡെക്ക്\nശരിയായ വിവരങ്ങൾ', topics.CTAS['deck'][1], theme='tip',
 cap_ml='ഒരു ഇൻവെസ്റ്റർ ഡെക്കിൽ പ്രശ്നം, പരിഹാരം, മാർക്കറ്റ്, ടീം, ബിസിനസ് മോഡൽ എന്നിവ വ്യക്തമായി അവതരിപ്പിക്കണം. ബിസിനസ് കഥ ലളിതമായി പറയുക. നിങ്ങളുടെ ഡെക്ക് തയ്യാറാണോ?',
 cap_en='A complete investor deck covers problem, solution, market size, traction, business model, team, and your ask. Keep it simple and clear. Is your investor deck ready?',
 cap_mg='Oru investor deck-il prashnam, pariharam, market, team, business model enniva vyakthamaayi avatharippikkanam. Business kadha lalithamaayi parayuka. Ningalude deck ready aano?')


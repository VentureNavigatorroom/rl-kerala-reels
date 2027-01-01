# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld143', 'dev_contract', 'A', 'office', 'വെബ്സൈറ്റ് ഉണ്ടാക്കാൻ കൊടുത്തു.\nഡെഡ്\u200cലൈൻ ഇല്ല!', [('A', 'wide', 'രാഹുലേ, ഡെഡ്\u200cലൈൻ ഇല്ലെങ്കിൽ പണം എപ്പോൾ കിട്ടും?'), ('V', 'V', 'നേഹ, അത് വലിയ കുഴപ്പമല്ലേ?'), ('A', 'A', 'കൃത്യമായ സ്വീകാര്യത മാനദണ്ഡങ്ങൾ എഴുതണം.'), ('V', 'wide', 'ഡെഡ്\u200cലൈൻ ഇല്ലാത്ത കരാർ ഒഴിവാക്കുക.')],
 'കൃത്യമായ തീയതികൾ\nകരാറിൽ വേണം', topics.CTAS['clause'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മാണ കരാറിൽ ഡെഡ്\u200cലൈൻ ഇല്ലെങ്കിൽ പണം വൈകാം. കൃത്യമായ സ്വീകാര്യത മാനദണ്ഡങ്ങൾ വെക്കുക. ഈ വിഷയം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='No deadline in your development contract? Add clear acceptance criteria and dates. Send this to a friend who needs it.',
 cap_mg='ഡെഡ്\u200cലൈൻ ഇല്ലാത്ത കരാർ വലിയ കുഴപ്പമാണ്. ഈ റീൽ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('cld145', 'about_to_sign', 'B', 'rooftop', 'കരാറിൽ ഒപ്പിടും മുൻപ്\nഈ ഒരു വരി നോക്കൂ.', [('A', 'wide', 'ശ്യാമേ, ആദ്യമായി ഒപ്പിടുന്ന കരാറാണോ?'), ('V', 'V', 'ആര്യേ, എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'ബാധ്യതയ്ക്ക് ഒരു പരിധി വെക്കണം.'), ('V', 'wide', 'ഇൻഡയറക്ട് നഷ്ടങ്ങൾ ഒഴിവാക്കുക.')],
 'ബാധ്യതയ്ക്ക് പരിധി\nനിർബന്ധമായും വേണം', topics.CTAS['clause'][1], theme='new',
 cap_ml='കരാർ ഒപ്പിടും മുൻപ് ബാധ്യതയുടെ പരിധിയും ഇൻഡയറക്ട് നഷ്ടങ്ങളും പരിശോധിക്കുക. സുപ്രധാന വിവരങ്ങൾ അറിയാൻ ഈ പോസ്റ്റ് കാണുക.',
 cap_en='Check liability caps and indirect losses before signing any agreement. Read the details carefully.',
 cap_mg='കരാർ ഒപ്പിടും മുൻപ് ബാധ്യതയ്ക്ക് പരിധി വെക്കാൻ മറക്കരുത്. റെഡ് ഫ്ലാഗ് കണ്ടെത്തൂ.')

duo('clt146', 'dev_contract', 'A', 'hospital', '3 കാര്യം:\nസോഴ്സ് കോഡ് ആരുടെ?', [('A', 'wide', 'ജോസഫേ, മുഴുവൻ തുകയും നൽകി.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നിട്ടും കോഡ് കിട്ടിയില്ലേ?'), ('A', 'A', 'പൂർണ്ണമായ തുക നൽകുമ്പോൾ കോഡ് കൈമാറണം.'), ('V', 'wide', 'കരാറിൽ ഇത് വ്യക്തമായി എഴുതണം.')],
 'സോഴ്സ് കോഡ്\nകമ്പനിക്ക് സ്വന്തം', topics.CTAS['clause'][0], theme='tip',
 cap_ml='സോഴ്സ് കോഡ് ആരുടെ കൈവശമാണ് എന്നതിൽ വ്യക്തത വേണം. പണം നൽകിയാൽ കോഡ് കമ്പനിക്ക് കൈമാറണം.',
 cap_en='Always ensure source code ownership transfers to your company upon full payment.',
 cap_mg='സോഴ്സ് കോഡ് ആരുടെ കയ്യിലാണ്? കരാറിൽ എഴുതേണ്ട പ്രധാന കാര്യങ്ങൾ.')

duo('cld148', 'lease_franchise', 'B', 'classroom', 'കട ഒഴിഞ്ഞു.\nപക്ഷേ വാടക തുടരുന്നു!', [('A', 'wide', 'ആദർശേ, ലോക്ക്-ഇൻ കാലയളവ് അറിയാമോ?'), ('V', 'V', 'നിമ്മീ, ഇടയ്ക്ക് ഒഴിഞ്ഞാൽ കുഴപ്പമുണ്ടോ?'), ('A', 'A', 'ബാക്കി മാസത്തെ വാടക നൽകേണ്ടി വരും.'), ('V', 'wide', 'കരാർ മുൻകൂട്ടി വായിക്കുക.')],
 'ലോക്ക്-ഇൻ നിയമങ്ങൾ\nശ്രദ്ധയോടെ നോക്കൂ', topics.CTAS['clause'][0], theme='faq',
 cap_ml='കട ഒഴിഞ്ഞാലും ലോക്ക്-ഇൻ കാലയളവുള്ള കരാറുകളിൽ വാടക നൽകേണ്ടി വരാം. ഈ വിഷയത്തിൽ നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Leaving early during a lock-in period can mean paying rent for the rest of the term. Comment your doubts.',
 cap_mg='ലോക്ക്-ഇൻ കാലയളവ് കഴിഞ്ഞിറങ്ങിയില്ലെങ്കിൽ വാടക നൽകേണ്ടി വരും.')

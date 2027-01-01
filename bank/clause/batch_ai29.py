# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld157', 'about_to_sign', 'A', 'office', 'ജോലി ചെയ്യാൻ തുടങ്ങി,\nപക്ഷേ സ്കോപ്പ്\nവ്യക്തമല്ലേ?', [('A', 'wide', 'രാഹുലേ, വെബ്സൈറ്റ് ഉണ്ടാക്കാം എന്നൊരു ഒറ്റ വാചകം കരാറിലുണ്ട്.'), ('V', 'V', 'നേഹ, അത് പോരേ, എന്താണ് കുഴപ്പം?'), ('A', 'A', 'എത്ര പേജ് വേണം, മാറ്റങ്ങൾ എങ്ങനെ എന്നൊന്നും അതിൽ പറഞ്ഞിട്ടില്ല.'), ('V', 'wide', 'കൃത്യമായ ഡെലിവറബിളുകൾ ഇല്ലാതെ കരാറിൽ ഒപ്പിടരുത്.')],
 'വ്യക്തമായ സ്കോപ്പ്,\nകരാർ സുരക്ഷിതം', topics.CTAS['clause'][0], theme='faq',
 cap_ml='കരാറിൽ കൃത്യമായ സ്കോപ്പ് ഇല്ലെങ്കിൽ ഭാവിയിൽ വലിയ തർക്കങ്ങൾക്ക് കാരണമാകും. ഓരോ ഘട്ടവും വ്യക്തമായി എഴുതുക.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='A vague scope in your contract can lead to major disputes later. Always define deliverables clearly.\nWhat is your doubt on this? Comment below and we will make a reel for good questions.',
 cap_mg='Contract-il scope clear alla enkil tharkam varam. Deliverables eppozhum clear aayi ezhuthuka.\nNingalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('cld158', 'late_payment', 'A', 'library', '4 മാസമായി പണം തന്നില്ല,\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'അനൂപേ, ബില്ല് കൊടുത്തിട്ട് മാസങ്ങളായി, പണം അക്കൗണ്ടിൽ എത്തിയിട്ടില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ പണം തരുന്ന തീയതി എഴുതിയിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ല, എപ്പോഴെങ്കിലും തരാം എന്നാണ് പറഞ്ഞത്.'), ('V', 'wide', 'രജിസ്റ്റേർഡ് സ്ഥാപനങ്ങൾക്ക് പണം നൽകാൻ നിയമപരമായ സമയപരിധിയുണ്ട്.')],
 'കൃത്യമായ തീയതി,\nപണത്തിന് ഉറപ്പ്', topics.CTAS['clause'][0], theme='crm',
 cap_ml='ചെറുകിട സ്ഥാപനങ്ങൾക്ക് പണം നൽകേണ്ട സമയം നിയമപ്രകാരം നിശ്ചയിച്ചിട്ടുണ്ട്. കരാറിൽ ഇത് വ്യക്തമായി ചേർക്കുക.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='There are legal time limits for payments to registered small suppliers. Always mention dates in your agreement.\nWhat is your doubt on this? Comment below and we will make a reel for good questions.',
 cap_mg='Small suppliers-nu panam kodukkan time limit undu. Agreement-il ithu eppozhum ezhuthuka.\nNingalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('cld159', 'dev_contract', 'B', 'rooftop', 'ആപ്പ് ഉണ്ടാക്കിക്കൊടുത്തു,\nസോഴ്സ് കോഡ് ആരുടെ?', [('A', 'wide', 'ശ്യാമേ, മുഴുവൻ തുകയും നൽകിയാണ് ആപ്പ് നിർമ്മിച്ചു വാങ്ങിയത്.'), ('V', 'V', 'ആര്യേ, എന്നിട്ടും സോഴ്സ് കോഡ് തരാൻ അവർ തയ്യാറാകുന്നില്ല.'), ('A', 'A', 'പണം മുഴുവൻ നൽകിയാൽ കോഡ് കമ്പനിക്ക് കൈമാറണം.'), ('V', 'wide', 'കരാറിൽ ഇത് പ്രത്യേകം എഴുതി ചേർത്തിരിക്കണം.')],
 'പണം നൽകിയാൽ,\nകോഡ് സ്വന്തം', topics.CTAS['clause'][0], theme='new',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ അല്ലെങ്കിൽ ആപ്പ് നിർമ്മിച്ചു നൽകുമ്പോൾ സോഴ്സ് കോഡ് കമ്പനിക്ക് കൈമാറുന്ന കാര്യം കരാറിൽ ഉറപ്പാക്കുക.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Make sure the agreement states that source code belongs to your company once full payment is made.\nWhat is your doubt on this? Comment below and we will make a reel for good questions.',
 cap_mg='Full payment koduthal source code companykku kittendathaanu. Ithu agreement-il ezhuthuka.\nNingalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('cld160', 'term_sheet', 'A', 'hospital', 'ബാധ്യതയ്ക്ക് പരിധി\nഇല്ലെങ്കിൽ അപകടം!', [('A', 'wide', 'ജോസഫേ, കരാറിൽ നഷ്ടപരിഹാര തുകയ്ക്ക് യാതൊരു പരിധിയും വെച്ചിട്ടില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, അത് വലിയൊരു പ്രശ്നമായി മാറുമോ?'), ('A', 'A', 'വലിയ നഷ്ടങ്ങൾ ഉണ്ടായാൽ കമ്പനി മുഴുവൻ നൽകേണ്ടി വരും.'), ('V', 'wide', 'ബാധ്യതയ്ക്ക് എപ്പോഴും ഒരു പരിധി നിശ്ചയിക്കുക.')],
 'ബാധ്യതയ്ക്ക് പരിധി,\nബിസിനസ് ഭദ്രം', topics.CTAS['clause'][0], theme='faq',
 cap_ml='ബിസിനസ് കരാറുകളിൽ ബാധ്യതകൾക്ക് കൃത്യമായ പരിധി വെക്കുന്നത് ഭാവിയിലെ വലിയ ബാധ്യതകളിൽ നിന്ന് രക്ഷിക്കും.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Always cap your liability in business contracts to avoid unexpected financial risks.\nWhat is your doubt on this? Comment below and we will make a reel for good questions.',
 cap_mg='Business contract-il liability-kku cap vekkunnathu romba nallathaanu.\nNingalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('cld162', 'about_to_sign', 'A', 'classroom', 'കരാർ താനേ പുതുകും,\nശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി!', [('A', 'wide', 'ആദർശേ, ഒരു വർഷം കഴിഞ്ഞിട്ടും കരാർ തനിയെ പുതുക്കപ്പെട്ടു.'), ('V', 'V', 'നിമ്മീ, അത് വലിയൊരു ബാധ്യതയായി മാറിയാലോ?'), ('A', 'A', 'മുൻകൂട്ടി അറിയിക്കാനുള്ള സമയം കരാറിൽ ഉണ്ടോ?'), ('V', 'wide', 'കാലാവധി കഴിയുന്നതിന് മുൻപ് തീരുമാനം അറിയിക്കണം.')],
 'ഓട്ടോ റിന്യൂവൽ,\nകണ്ണുതുറന്ന് കാണുക', topics.CTAS['clause'][0], theme='faq',
 cap_ml='ഓട്ടോ റിന്യൂവൽ വ്യവസ്ഥകളുള്ള കരാറുകൾ ഒപ്പിടുമ്പോൾ വളരെ ശ്രദ്ധിക്കുക. മുൻകൂട്ടി അറിയിക്കാനുള്ള സമയം നോക്കുക.\nസുഹൃത്ത് പുതിയ ബിസിനസ് തുടങ്ങുന്നുണ്ടെങ്കിൽ ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Be careful with auto-renewal clauses in contracts and check the notice period.\nSend this video to a friend who is starting a new business.',
 cap_mg='Auto-renewal clause ulla contract-il ottum sradhikkuka. Notice period check cheyyuka.\nPuthiya business thudangunna koottukaranu ee video ayachukodukku.')

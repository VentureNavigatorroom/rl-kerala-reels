# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd092', 'client_deal', 'B', 'office', 'വാട്സാപ്പിൽ ഡീൽ ഉറപ്പിച്ചു\nഎങ്കിലും കരാർ വേണം', [('A', 'wide', 'രാഹുലേ, ഫോൺ ചാറ്റിൽ മാത്രം ഓർഡർ ഉറപ്പിക്കാറുണ്ട്.'), ('V', 'V', 'നേഹ, ചാറ്റിലെ സമ്മതം കരാറായി മാറുമോ?'), ('A', 'A', 'എഴുതി ഒപ്പിട്ട കരാർ ആണ് തെളിവിന് ഏറ്റവും നല്ലത്.'), ('V', 'wide', 'വാക്ക് മാറിയാൽ ചാറ്റ് തെളിവാകാൻ പാടില്ല.')],
 'എഴുതി ഒപ്പിടൂ\nകാര്യങ്ങൾ സുരക്ഷിതമാക്കൂ', topics.CTAS['contract'][0], theme='crm',
 cap_ml='വാട്സാപ്പിൽ മാത്രം ഡീൽ ഉറപ്പിക്കുന്നത് അപകടമാണ്. ഒപ്പിട്ട കരാർ ഉണ്ടെങ്കിൽ മാത്രമേ നിയമപരമായ ഉറപ്പ് ലഭിക്കൂ. ഇത്തരം കാര്യങ്ങൾ സുഹൃത്തുക്കളിലേക്ക് അയക്കൂ.',
 cap_en='Confirming deals only on WhatsApp is risky. A signed contract gives legal protection. Send this to friends who need to know.',
 cap_mg='WhatsApp mathram deal urappikkunnathu apadamanu. Oppitta karar undengile niyama parirakshanam kittu. Ithu snehitharkku send cheyyoo.')

duo('kcd093', 'vendor_deal', 'A', 'home', 'സപ്ലയർ സാധനം വൈകിപ്പിച്ചു\nനഷ്ടം ആര് നൽകും?', [('A', 'wide', 'അരുണേ, സമയത്ത് സാധനം വന്നില്ലെങ്കിൽ ബിസിനസ് മുടങ്ങും.'), ('V', 'V', 'സ്നേഹേ, കരാറിൽ തീയതി വെച്ചിട്ടില്ലെങ്കിൽ പ്രശ്നമാണ്.'), ('A', 'A', 'ഡെലിവറി തീയതിയും പിഴയും കരാറിൽ വ്യക്തമാക്കണം.'), ('V', 'wide', 'കൃത്യമായ വ്യവസ്ഥകൾ നഷ്ടം ഒഴിവാക്കും.')],
 'വ്യക്തമായ കരാർ\nവ്യാപാരിക്ക് ആവശ്യം', topics.CTAS['contract'][1], theme='faq',
 cap_ml='സപ്ലയർ സാധനം വൈകിപ്പിച്ചാൽ നഷ്ടം ഒഴിവാക്കാൻ കരാറിൽ കൃത്യമായ തീയതി വേണം. സപ്ലയർമാരുമായി ഡീൽ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയക്കൂ.',
 cap_en='If suppliers delay goods, clear dates in the contract prevent losses. Send this to friends who deal with suppliers.',
 cap_mg='Supplier sadhanam vaikichal nashtam ozhivakkan kararil theeyathi venam. Supplier marayi deal cheyyunna snehitharkku ithu send cheyyoo.')

duo('kcd094', 'freelance_service', 'A', 'library', 'സ്കോപ്പ് വ്യക്തമല്ലെങ്കിൽ\nഎക്സ്ട്രാ വർക്ക് ഫ്രീയോ?', [('A', 'wide', 'അനൂപേ, ക്ലയന്റ് വീണ്ടും വീണ്ടും മാറ്റങ്ങൾ ആവശ്യപ്പെടുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യ കരാറിൽ ഇതിനെക്കുറിച്ച് പറഞ്ഞിട്ടില്ല.'), ('A', 'A', 'അധിക ജോലികൾക്ക് എന്ത് പ്രതിഫലം എന്ന് എഴുതണം.'), ('V', 'wide', 'സ്കോപ്പ് കൃത്യമായാൽ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'സ്കോപ്പ് എഴുതൂ\nതർക്കങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['contract'][0], theme='new',
 cap_ml='ഫ്രീലാൻസ് ജോലികളിൽ ക്ലയന്റ് കൂടുതൽ വർക്ക് ചോദിച്ചാൽ എന്ത് ചെയ്യും? സ്കോപ്പ് കരാറിൽ കൃത്യമായി എഴുതുക. ഫ്രീലാൻസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയക്കൂ.',
 cap_en='What if clients ask for extra work in freelance projects? Write the scope clearly in the contract. Send this to freelance friends.',
 cap_mg='Freelance jolikalil client kooduthal work chodichal enthu cheyyum? Scope kararil kuthithu ezhuthuka. Freelance cheyyunna snehitharkku ithu send cheyyoo.')

duo('kcd095', 'unpaid_dues', 'A', 'rooftop', 'പണി തീർത്തു പണം തന്നില്ല\nകരാർ ഇല്ലാത്ത അവസ്ഥ', [('A', 'wide', 'ശ്യാമേ, ജോലി ചെയ്തുകഴിഞ്ഞു പണം ചോദിക്കുമ്പോൾ തടസ്സങ്ങൾ.'), ('V', 'V', 'ആര്യേ, എഴുതി തയ്യാറാക്കിയ കരാർ കൈയ്യിൽ ഇല്ല.'), ('A', 'A', 'പണമടയ്ക്കുന്നതിനുള്ള തീയതിയും നിബന്ധനകളും വേണം.'), ('V', 'wide', 'ഉറപ്പില്ലാത്ത ഡീലുകൾ പണം നഷ്ടപ്പെടുത്തും.')],
 'പണം കിട്ടാൻ\nകരാർ വേണം', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ജോലി ചെയ്ത ശേഷം പണം കിട്ടാതെ ബുദ്ധിമുട്ടാറുണ്ടോ? കൃത്യമായ പെയ്മെന്റ് ടേംസ് കരാറിൽ ഉണ്ടാകണം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് അയക്കൂ.',
 cap_en='Do you struggle to get paid after finishing work? Clear payment terms must be in the contract. Send this to someone who needs it.',
 cap_mg='Joli cheyyunnavarkku panam kittathe budhimuttundoo? Theernna jolikku panam kittan karar avashyamanu. Ithu snehitharkku send cheyyoo.')

duo('kct097', 'client_deal', 'B', 'home', '3 കാര്യം: ബിസിനസ് കരാറിൽ\nശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ടവ', [('A', 'wide', 'അരുണേ, കക്ഷികളുടെ വിവരങ്ങളും ജോലിയുടെ വ്യാപ്തിയും വ്യക്തമാക്കുക.'), ('V', 'V', 'സ്നേഹേ, പണം നൽകുന്നതിനുള്ള സമയക്രമം കൃത്യമായി എഴുതുക.'), ('A', 'A', 'തർക്കങ്ങൾ ഉണ്ടായാൽ എങ്ങനെ പരിഹരിക്കണം എന്ന് പറയുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കരാറിൽ നിർബന്ധമാണ്.')],
 'ശരിയായ കരാർ\nബിസിനസിന് അടിത്തറ', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ഏതൊരു ബിസിനസ് കരാറിലും ഈ മൂന്ന് കാര്യങ്ങൾ നിർബന്ധമായും ഉണ്ടാകണം. ബിസിനസ് ആരംഭിക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയക്കൂ.',
 cap_en='Every business contract must include these three things. Send this reel to your friends starting a business.',
 cap_mg='Ethoru business kararilum ee moonu karyangal undayirikkanam. Business arambikkunna snehitharkku ee reel send cheyyoo.')

duo('kcd098', 'vendor_deal', 'A', 'office', 'വെള്ളക്കടലാസിൽ എഴുതിയ കരാർ\nകോടതിയിൽ സ്വീകാര്യമാണോ?', [('A', 'wide', 'രാഹുലേ, ചില കരാറുകൾ സാധാരണ പേപ്പറിലാണ് എഴുതുന്നത്.'), ('V', 'V', 'നേഹ, നിയമപ്രകാരം സ്റ്റാമ്പ് ഡ്യൂട്ടി അടയ്ക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'സ്റ്റാമ്പ് ഇല്ലാത്ത രേഖകൾ കോടതിയിൽ തടസ്സപ്പെടാം.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള സ്റ്റാമ്പിംഗ് നിർബന്ധമാണ്.')],
 'സ്റ്റാമ്പ് ഇല്ലാതെ\nകരാർ ഒപ്പിടരുത്', topics.CTAS['contract'][1], theme='new',
 cap_ml='സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാതെ എഴുതുന്ന കരാറുകൾ കോടതിയിൽ പ്രശ്നമായേക്കാം. സ്റ്റാമ്പ് ഡ്യൂട്ടി നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. ഇത് കൂട്ടുകാർക്ക് അയക്കൂ.',
 cap_en='Contracts written without proper stamp paper can face issues in court. Know the rules. Send this to your friends.',
 cap_mg='Stamp paper illathe ezhuthunna kararangal kodayil prashnamayekkam. Stamp duty niyamangal arinjirikkuka. Ithu kootukarkku send cheyyoo.')


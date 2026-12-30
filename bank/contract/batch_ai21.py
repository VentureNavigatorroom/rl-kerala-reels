# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd131', 'client_deal', 'A', 'office', 'ക്ലയന്റ് വർക്ക് ചെയ്തു വാട്സാപ്പിൽ\nപറഞ്ഞു', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റ് വർക്ക് ചെയ്തു വാട്സാപ്പിൽ പറഞ്ഞു.'), ('V', 'V', 'നേഹ, ചാറ്റിൽ ഡീൽ ഉറപ്പിച്ചത് പോരെ?'), ('A', 'A', 'മെസ്സേജുകൾ തെളിവാണ്, എങ്കിലും ഒപ്പിട്ട കരാറാണ് പ്രധാനം.'), ('V', 'wide', 'രേഖാമൂലമുള്ള കരാർ എപ്പോഴും സുരക്ഷിതമാണ്.')],
 'കരാർ എഴുതുക\nതർക്കങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['contract'][0], theme='crm',
 cap_ml='വാട്സാപ്പ് ചാറ്റുകൾ ഡീൽ തെളിയിക്കാൻ സഹായിക്കും, എങ്കിലും ഒരു ഒപ്പിട്ട രേഖാമൂലമുള്ള കരാർ ആണ് കൂടുതൽ ശക്തം. ബിസിനസ്സിൽ സുരക്ഷിതത്വം ഉറപ്പാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇതുപോലെ എന്തെങ്കിലും അനുഭവം ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='WhatsApp chats help prove a deal, but a signed written contract is far stronger for your business. Always get things in writing to avoid future confusions. Have you faced similar situations in your business?',
 cap_mg='WhatsApp chats deal prove cheyyan sahajikkum, enkilum signed written contract aanu kooduthal bhadratha nalkunnathu. Ningalude businessil ithupole enthenkilum anubhavam undaayitundo?')

duo('kcd133', 'freelance_service', 'A', 'rooftop', 'കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം', [('A', 'wide', 'ശ്യാമേ, കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം കരാറുകൾക്ക് നിയമസാധുതയുണ്ട്.'), ('V', 'V', 'ആര്യേ, മുദ്രപത്രം ഇല്ലാത്ത കരാർ കോടതിയിൽ സ്വീകരിക്കുമോ?'), ('A', 'A', 'കുറവ് സ്റ്റാമ്പ് ഡ്യൂട്ടിയും പിഴയും ഒടുക്കേണ്ടി വരും.'), ('V', 'wide', 'ഇ-സ്റ്റാമ്പിംഗ് സംവിധാനം ഉപയോഗിച്ച് ഇത് എളുപ്പമാക്കാം.')],
 'ശരിയായ സ്റ്റാമ്പ്\nനിയമഭദ്രത ഉറപ്പ്', topics.CTAS['contract'][0], theme='new',
 cap_ml='കേരള സ്റ്റാമ്പ് ആക്ട് 1959 പ്രകാരം ശരിയായി സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ കോടതിയിൽ തെളിവായി സ്വീകരിക്കാൻ തടസ്സമുണ്ടായേക്കാം. ഇ-സ്റ്റാമ്പിംഗ് വഴി ഇത്തരം കാര്യങ്ങൾ കൃത്യമായി ചെയ്യാൻ സാധിക്കും. ഈ നിയമത്തെക്കുറിച്ച് നിങ്ങൾക്ക് അറിയാമോ?',
 cap_en='Under the Kerala Stamp Act 1959, an unstamped agreement can be refused as evidence until deficit duty and penalties are paid. E-stamping is readily available for this purpose. Did you know about this requirement?',
 cap_mg='Kerala Stamp Act 1959 prakaram shariyayi stamp cheyyatha agreements koduthiyil thelivayi sweekarikkan thadasam undakavunnatheyanu. E-stamping vazhi ithu cheyyam. Ithinekkurichu ariyamo?')

duo('kcd134', 'unpaid_dues', 'B', 'home', 'ജോലി തീർത്തു പണം കിട്ടിയില്ലേ', [('A', 'wide', 'അരുണേ, ജോലി പൂർത്തിയാക്കിയിട്ടും പണം തരാതെ ക്ലയന്റ് മുങ്ങിയോ?'), ('V', 'V', 'സ്നേഹേ, കരാറിൽ പേയ്\u200cമെന്റ് തീയതികൾ വ്യക്തമായി പറഞ്ഞിരുന്നോ?'), ('A', 'A', 'ലിമിറ്റുകളും ടേംസും ആദ്യമേ എഴുതി വെക്കുന്നത് പ്രധാനമാണ്.'), ('V', 'wide', 'വ്യക്തമായ കരാർ പണം വൈകുന്നത് തടയാൻ സഹായിക്കും.')],
 'കൃത്യമായ കരാർ\nതർക്കങ്ങൾ കുറയും', topics.CTAS['contract'][0], theme='crm',
 cap_ml='പണം നൽകുന്നതിൽ വീഴ്ച വരുമ്പോൾ കരാറിലെ വ്യവസ്ഥകളാണ് സഹായത്തിന് എത്തുന്നത്. സ്കോപ്പും പേയ്\u200cമെന്റ് ടേംസും കരാറിൽ കൃത്യമായി ഉൾപ്പെടുത്തുക. ഇതുപോലുള്ള തർക്കങ്ങൾ ഒഴിവാക്കാൻ നിങ്ങൾ എന്താണ് ചെയ്യാറുള്ളത്?',
 cap_en='When payments are delayed, the clauses in your agreement protect your interests. Clear payment terms and scope definitions prevent misunderstandings. How do you handle payment delays?',
 cap_mg='Panam nalkunnathil veezhcha varumbol agreementile vyavasthakalanu sahayathinu ethunnathu. Scope um payment terms um agreementil kootiyozhikkuka. Ithupole tharkakangal ozhivakkan enthu cheyyanam?')

duo('kcd137', 'vendor_deal', 'B', 'classroom', 'കരാറുകളിലെ പ്രധാന തെറ്റുകൾ', [('A', 'wide', 'ആദർശേ, കരാറുകളിൽ പലരും വരുത്തുന്ന ചില പ്രധാന തെറ്റുകൾ.'), ('V', 'V', 'നിമ്മീ, കാലഹരണപ്പെട്ട കരാറുകൾ പ്രകാരം വീണ്ടും പ്രവർത്തിക്കുന്നത്.'), ('A', 'A', 'പരസ്പര സമ്മതത്തോടെയുള്ള മാറ്റങ്ങൾ എഴുതി വെക്കാതിരിക്കുക.'), ('V', 'wide', 'എല്ലാ മാറ്റങ്ങളും പുതിയ കരാറിലോ അനുബന്ധമായോ ചേർക്കണം.')],
 'തെറ്റുകൾ ഒഴിവാക്കൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['contract'][1], theme='new',
 cap_ml='കാലഹരണപ്പെട്ട കരാറുകൾ അതേപടി തുടരുന്നതും, ഫോണിലൂടെ മാത്രം മാറ്റങ്ങൾ വരുത്തുന്നതും വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകാം. കരാറിലെ വ്യവസ്ഥകളിൽ മാറ്റം വരുമ്പോൾ അത് എഴുതി തയ്യാറാക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Continuing an expired contract or agreeing to changes only over a call can create serious issues. Always document amendments in writing. Send this reel to a friend who needs to see this.',
 cap_mg='Expired aaya contract thudarunnathu allengil phone vazhi matrangal varuthunnathu prashnangal undakkum. Amendments ezhuthi thayarakkuka. Ithu mattullavarkku send cheyoo.')

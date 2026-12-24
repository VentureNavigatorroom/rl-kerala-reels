# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd043', 'first_b2b_client', 'A', 'office', 'വാട്ട്\u200cസ്ആപ്പിൽ ഓർഡർ തന്നു\nപക്ഷേ പണം തന്നില്ല!', [('A', 'wide', 'രാഹുലേ, വാട്ട്\u200cസ്ആപ്പിൽ ചാറ്റ് ചെയ്ത് സപ്ലൈ ചെയ്തു.'), ('V', 'V', 'നേഹ, കരാർ ഒന്നും എഴുതിയില്ലേ സുഹൃത്തേ?'), ('A', 'A', 'ഇല്ല, വാട്ട്\u200cസ്ആപ്പ് ചാറ്റ് മാത്രം മതി എന്നാ കരുതിയത്.'), ('V', 'wide', 'തർക്കം വന്നാൽ അത് കോടതിയിൽ നിൽക്കില്ല!')],
 'കരാർ ഇല്ലാതെ\nവലിയ ഡീൽ വേണ്ട', topics.CTAS['b2b'][0], theme='faq',
 cap_ml='വാട്ട്\u200cസ്ആപ്പിലെ സംസാരം മാത്രം വെച്ച് വലിയ ബിസിനസ് ഡീലുകൾ ഉറപ്പിക്കരുത്. സുരക്ഷിതമായി മുന്നോട്ട് പോകാൻ കൃത്യമായ കരാർ ഉണ്ടാക്കുക.',
 cap_en='Never rely solely on WhatsApp chats for major business deals. Always have a proper written agreement.',
 cap_mg='WhatsApp chat mathram vachu deal urappikkaruth. Krithyamaaya kararu undakkuka.')

duo('bzd046', 'distributor_deal', 'B', 'metro', 'കേരളം മുഴുവൻ വേണം\nഡിസ്ട്രിബ്യൂഷൻ റൈറ്റ്സ്!', [('A', 'wide', 'കിരണേ, എന്റെ പ്രോഡക്റ്റ് കേരളം മുഴുവൻ വിൽക്കണം.'), ('V', 'V', 'അഞ്ജലീ, എക്സ്ക്ലൂസീവ് കൊടുക്കും മുൻപ് സമയം നോക്കിയോ?'), ('A', 'A', 'അതൊക്കെ ഡെഡ്\u200cലൈൻ വെക്കാതെയാണ് കൊടുത്തത്.'), ('V', 'wide', 'സമയം വെക്കാത്ത എക്സ്ക്ലൂസീവ് വലിയ കുഴപ്പമാകും.')],
 'എക്സ്ക്ലൂസീവ് കരാറിന്\nകാലപരിധി വേണം', topics.CTAS['b2b'][1], theme='new',
 cap_ml='ഡിസ്ട്രിബ്യൂഷൻ നൽകുമ്പോൾ എക്സ്ക്ലൂസീവ് അവകാശത്തിന് കൃത്യമായ സമയപരിധി നിശ്ചയിക്കുക.',
 cap_en='Set strict time limits for exclusive distribution rights to protect your business interests.',
 cap_mg='Distribution kodukkumbol time limit vekkuka.')

duo('bzd048', 'collab_deal', 'A', 'gym', 'എംഒയു മാത്രം കയ്യിലുണ്ടോ\nഡീൽ ഉറപ്പായെന്ന് കരുതേണ്ട!', [('A', 'wide', 'ജസ്റ്റിനേ, ഞങ്ങൾ തമ്മിൽ ഒരു എംഒയു ഒപ്പിട്ടിട്ടുണ്ട്.'), ('V', 'V', 'റിയാ, അത് ഫൈനൽ കരാർ ആണെന്ന് കരുതുന്നുണ്ടോ?'), ('A', 'A', 'അതെ, ഞങ്ങൾ എല്ലാ കാര്യങ്ങളും അതിൽ എഴുതി.'), ('V', 'wide', 'അതൊരു ധാരണാപത്രം മാത്രമാണ്, നിയമപരമായി പൂർണ്ണമാകണമെന്നില്ല.')],
 'എംഒയു മാത്രം പോരാ\nവ്യക്തമായ കരാർ വേണം', topics.CTAS['b2b'][1], theme='faq',
 cap_ml='എംഒയു അഥവാ ധാരണാപത്രം മാത്രം വെച്ച് വലിയ ജോലികൾ ആരംഭിക്കരുത്. പൂർണ്ണമായ നിയമപരമായ കരാർ ഒപ്പിടുക.',
 cap_en='Do not start full-scale work based solely on an MoU. Always execute a binding contract.',
 cap_mg='MoU mathram vachu full work thudangiyekkarsu.')

duo('bzd049', 'first_b2b_client', 'B', 'home', 'ഈ ബിസിനസ് സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ!', [('A', 'wide', 'അരുണേ, പുതിയ കമ്പനി തുടങ്ങുന്ന സുഹൃത്ത് ഇതറിയണം.'), ('V', 'V', 'സ്നേഹേ, എന്ത് കാര്യമാണ് അവൻ അറിയേണ്ടത്?'), ('A', 'A', 'കരാറില്ലാതെ ആർക്കും സാധനങ്ങൾ നൽകരുത്.'), ('V', 'wide', 'ഇത് എന്റെ കൂട്ടുകാരന് ഉടൻ അയച്ചു കൊടുക്കൂ.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കുക', topics.CTAS['b2b'][0], theme='new',
 cap_ml='പുതിയതായി ബിസിനസ് രംഗത്തേക്ക് വരുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en='Share this important business tip with your friends who are starting a new venture.',
 cap_mg='Business thudangunna kootukaarkku ithu share cheyyu.')

toon('bzx13', 'supplier_deal', 'B', {'A': 'ഹരി', 'B': 'അപ്പൂപ്പൻ'}, 'സാമ്പിൾ ഓക്കെയാണ്.\nപക്ഷേ ബൾക്ക്\nഓർഡർ വന്നപ്പോൾ?', [('A', 'അപ്പൂപ്പൻ, പുതിയ സപ്ലയർ അയച്ച സാമ്പിൾ മികച്ചതായിരുന്നു. ഞാൻ വലിയ ഓർഡർ കൊടുത്തു, പക്ഷേ വന്ന സാധനങ്ങൾ മോശമാണ്!'), ('B', 'ഹരി, ബൾക്ക് ഓർഡർ നൽകുന്നതിന് മുമ്പ് അംഗീകരിച്ച സാമ്പിളിനെക്കുറിച്ച് കരാറിൽ എഴുതണം.'), ('A', 'അതുകൊണ്ട് എന്ത് ഗുണമുണ്ടാകും?'), ('B', 'അംഗീകരിച്ച സാമ്പിളിന് തുല്യമായ ഗുണമേന്മ വേണമെന്ന് കരാറിൽ ഉണ്ടെങ്കിൽ മാത്രമേ നമുക്ക് പരാതിപ്പെടാൻ കഴിയൂ.')],
 {'title': 'സാമ്പിൾ അംഗീകാരം', 'rows': [('ആദ്യ ഘട്ടം', 'സാമ്പിൾ പരിശോധന'), ('രണ്ടാം ഘട്ടം', 'സാമ്പിൾ അംഗീകരിക്കുക'), ('മൂന്നാം ഘട്ടം', 'ഗുണമേന്മ കരാറിൽ രേഖപ്പെടുത്തുക')], 'total': ('ഗുണമേന്മ', 'ഉറപ്പാക്കാം')},
 ['ബൾക്ക് ഓർഡറിന് മുമ്പ് അംഗീകരിച്ച സാമ്പിൾ (approved sample) നിർബന്ധമാണ്.', 'സാമ്പിളിന് തുല്യമായ ഗുണമേന്മ വേണമെന്ന് കരാറിൽ വ്യക്തമാക്കണം.'],
 'സാമ്പിൾ കണ്ടു വിശ്വസിക്കരുത്\nകരാറിൽ എഴുതി ഉറപ്പിക്കുക.', topics.CTAS['b2b'][1], mentor='B', series='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ', ep=13, next='കരാറിലും ഇൻവോയ്സിലും ഉദ്യം നമ്പർ വേണോ?', scene='office', theme='faq',
 cap_ml='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ, എപ്പിസോഡ് 13: സാമ്പിൾ നല്ലതാണെന്ന് കരുതി കണ്ണടച്ച് ബൾക്ക് ഓർഡർ നൽകരുത്. അംഗീകരിച്ച സാമ്പിളിന് തുല്യമായ ക്വാളിറ്റി വേണമെന്ന് കരാറിൽ രേഖപ്പെടുത്തുക. നിങ്ങൾ ഇത് ചെയ്യാറുണ്ടോ? കൂടുതൽ അറിയാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Hari's First Company Deal, episode 13: Don't place bulk orders based only on a good sample. Ensure the contract specifies that the bulk quality must match the approved sample. Do you follow this step? Follow us for more tips.",
 cap_mg="Hari's First Company Deal, episode 13: Sample nallathanennu karuthi kannadachu bulk order nalkaruthu. Angikaricha sample-inu thulyamaya quality venamenn contract-il rekhapeduthuka. Ningal ithu cheyyarundo? Kooduthal ariyan follow cheyyoo.")

desk('bzk001', 'collab_deal', 'A', 'കൊളാബറേഷൻ ലാഭം വീതിക്കാൻ\nഎഴുത്ത് കരാർ വേണോ?', [('W', 'wide', 'ബിസിനസ് കൊളാബറേഷൻ ചെയ്യുമ്പോൾ ലാഭം പകുതിയായി വീതിക്കാമെന്ന് പറഞ്ഞാൽ പോരെ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ആര് ഇൻവെസ്റ്റ് ചെയ്യും എന്ന് കരാറിൽ എഴുതണം.'), ('W', 'close', 'പരസ്പര വിശ്വാസമല്ലേ വലുത്, പിന്നെ എന്തിനാണ് നിയമങ്ങൾ?'), ('K', 'panel:docs', 'നിമ്മി തന്റെ കൊളാബ് ഡീലിൽ ആര് എന്ത് ചെയ്യും എന്ന് എഴുതി.'), ('K', 'panel:split', 'ആര് ഇൻവോയ്സ് ചെയ്യും, എങ്ങനെ ലാഭം വീതിക്കും എന്നും ഉണ്ടായിരുന്നു.'), ('W', 'think:phone', 'സംസാരിച്ചതുകൊണ്ട് മാത്രം പ്രശ്നം വരില്ലെന്ന് ഞാൻ കരുതി.'), ('K', 'panel:warning', 'ആരെങ്കിലും പിന്മാറിയാൽ ചെയ്യേണ്ടതും കരാറിൽ പറയണം.'), ('K', 'panel:tick', 'തുകയും ടാക്സ് ബാധ്യതയും മുൻകൂട്ടി തീരുമാനിക്കുന്നത് പ്രധാനമാണ്.'), ('W', 'gag:shake', 'ഇതൊക്കെ നേരത്തെ ആലോചിക്കേണ്ടതായിരുന്നു.'), ('K', 'react:laugh', 'തുടക്കത്തിൽ തന്നെ ധാരണ ഉണ്ടായാൽ തർക്കങ്ങൾ ഒഴിവാക്കാം.'), ('W', 'close', 'ശരി, കൊളാബിന് മുൻപ് എല്ലാം എഴുതി വെക്കാം.')],
 'കൊളാബ് കരാർ വേണം\nതുടക്കത്തിൽ തന്നെ', topics.CTAS['b2b'][1], example='നിമ്മി', theme='new', opener='split',
 cap_ml='ബിസിനസ് കൊളാബറേഷൻ ചെയ്യുമ്പോൾ ലാഭം, ചെലവ്, ഉത്തരവാദിത്തങ്ങൾ എന്നിവ വ്യക്തമാക്കുന്ന കരാർ ഉണ്ടായിരിക്കണം. ആരെങ്കിലും പിന്മാറിയാൽ ചെയ്യേണ്ടതും മുൻകൂട്ടി കാണുക.',
 cap_en='When doing business collaborations, have a clear written agreement covering profit split, responsibilities, and exit terms.',
 cap_mg='കൊളാബറേഷൻ ഡീൽ ഒപ്പിടുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?')


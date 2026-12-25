# inc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ibd046', 'incubator_offer', 'B', 'office', 'ഇൻകുബേറ്ററിൽ ഫ്രീയായി \nപണം കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ഇൻകുബേറ്ററിൽ കയറിയാൽ ഉടനെ പണം കിട്ടുമെന്നാണോ വിചാരിക്കുന്നത്?'), ('V', 'V', 'നേഹ, അല്ലേ? അവിടുന്ന് ഫണ്ട് തരുമെന്ന് കേട്ടിട്ടുണ്ടല്ലോ.'), ('A', 'A', 'പല ഇൻകുബേറ്ററുകളും പണമല്ല, പകരം ലാബ് സൗകര്യവും മെന്റർഷിപ്പും ആണ് തരുന്നത്.'), ('V', 'wide', 'പണത്തേക്കാൾ ഉപകാരം ഇത്തരം സൗകര്യങ്ങളാണ്.')],
 'സൗകര്യങ്ങൾ നോക്കി \nതിരഞ്ഞെടുക്കൂ', topics.CTAS['inc'][0], theme='faq',
 cap_ml='ഇൻകുബേറ്റർ എന്നാൽ പണം തരുന്ന ഇടം മാത്രമല്ല. അവിടെ ലഭിക്കുന്ന ലാബ് സൗകര്യങ്ങളും ഇൻവെസ്റ്റർ കണക്ഷനുകളും ബിസിനസ് വളർത്താൻ സഹായിക്കും. നിങ്ങളുടെ ആവശ്യത്തിന് അനുയോജ്യമായ ഇൻകുബേറ്റർ തിരഞ്ഞെടുക്കുക.',
 cap_en="Incubation is more than just funding. Access to labs, mentors, and investor networks can be more valuable than cash. Choose an incubator based on your startup's specific needs.",
 cap_mg='Incubator ennal panam tharunna idam mathramalla. Ivide lab facilityum investor connects-um labhikkum. Ningalude business-inu cherunnath thiranjedukkuka.')

duo('ibd048', 'grant_hunt', 'B', 'rooftop', 'ഗ്രാന്റ് പണം \nതിരികെ ചോദിക്കുമോ?', [('A', 'wide', 'ശ്യാമേ, ഗ്രാന്റ് കിട്ടിയ പണം മുഴുവൻ ചെലവാക്കിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആര്യേ, പണി തീർന്നില്ലെങ്കിൽ അത് തിരിച്ചുകൊടുക്കേണ്ടി വരും.'), ('A', 'A', 'യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് കൊടുക്കുമ്പോൾ ബാക്കി പണം തിരികെ നൽകണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാനിംഗ് ഉണ്ടെങ്കിൽ ഇത് ഒഴിവാക്കാം.')],
 'പണം കൃത്യമായി \nവിനിയോഗിക്കൂ', topics.CTAS['inc'][1], theme='crm',
 cap_ml='ഗ്രാന്റ് പണം കൃത്യമായ ലക്ഷ്യങ്ങൾക്കായി മാത്രം ഉപയോഗിക്കുക. ഉപയോഗിക്കാത്ത തുക സർക്കാരിലേക്ക് തിരികെ നൽകേണ്ടി വരും. എല്ലാ ചെലവുകൾക്കും കൃത്യമായ ബില്ലുകൾ സൂക്ഷിക്കുക.',
 cap_en='Unused grant money must be returned to the government. You need to submit a utilization certificate showing how the funds were spent. Always keep proper bills and plan your expenses.',
 cap_mg='Grant panam upayogikkathirunnal thirike nalkendi varum. Utilization certificate nalkumpol ellam krithyamayi kanikkanam. Bills ellam shariyakki veykku.')

duo('ibd049', 'incubator_offer', 'A', 'beach', 'ഇൻകുബേറ്റർ കരാറിൽ \nഇക്വിറ്റി ഉണ്ടോ?', [('A', 'wide', 'നിഖിലേ, ഇൻകുബേറ്ററിൽ കയറാൻ എഗ്രിമെന്റ് ഒപ്പിടുകയാണ്, ഇത് ശ്രദ്ധിക്കണോ?'), ('V', 'V', 'ദിവ്യേ, അതിലെ ഇക്വിറ്റി എത്ര ശതമാനമാണെന്ന് നോക്കിയോ?'), ('A', 'A', 'ചില ഇൻകുബേറ്ററുകൾ അവരുടെ സേവനത്തിന് പകരം കമ്പനിയുടെ ഓഹരി ചോദിക്കും.'), ('V', 'wide', 'വ്യവസ്ഥകൾ വായിച്ച ശേഷം മാത്രം ഒപ്പിടുക.')],
 'എഗ്രിമെന്റ് \nശ്രദ്ധിക്കൂ', topics.CTAS['inc'][0], theme='new',
 cap_ml='ഇൻകുബേറ്റർ കരാറുകളിൽ ഒപ്പിടും മുൻപ് ഇക്വിറ്റി വ്യവസ്ഥകൾ ശ്രദ്ധിക്കുക. ചിലർ സേവനങ്ങൾക്ക് പകരമായി ഓഹരികൾ ചോദിക്കാറുണ്ട്. ഇത് ഭാവിയിൽ നിങ്ങളുടെ ഉടമസ്ഥാവകാശത്തെ ബാധിക്കും.',
 cap_en='Check the equity clause in your incubation agreement before signing. Some incubators take a percentage of shares in exchange for their services. This can affect your ownership in the long run.',
 cap_mg='Incubation agreement-il equity clause undo ennu nokkanam. Chila incubator-ukal share chodikkarundu. Ith bhayankaramayi sradhikkanam.')

toon('ibx10', 'grant_received', 'B', {'A': 'ആതിര', 'B': 'അപ്പൂപ്പൻ', 'C': 'അമൽ'}, 'ഗ്രാന്റ് കിട്ടി! ഇനി റിപ്പോർട്ട്\nഎങ്ങനെ?', [('A', 'ഗ്രാന്റ് കിട്ടി കഴിഞ്ഞാൽ പിന്നെ എന്തൊക്കെ ചെയ്യണം അപ്പൂപ്പേ?'), ('B', 'മൈൽസ്റ്റോണുകൾ തീർക്കണം. യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് നൽകണം.'), ('A', 'യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് എന്നാൽ പണം എവിടെ ചെലവാക്കി എന്ന രേഖയല്ലേ?'), ('B', 'അതെ ആതിരേ, ബാക്കി പണം ഉണ്ടെങ്കിൽ തിരിച്ചു നൽകാനും മറക്കരുത്.')],
 {'title': 'ഗ്രാന്റിനു ശേഷം', 'rows': [('മൈൽസ്റ്റോൺ', 'പൂർത്തിയാക്കണം'), ('സർട്ടിഫിക്കറ്റ്', 'യൂട്ടിലൈസേഷൻ'), ('തുക', 'ബാക്കി തിരിച്ചു നൽകുക')], 'total': ('റിപ്പോർട്ട്', 'കൃത്യമായി നൽകുക')},
 ['മൈൽസ്റ്റോണുകൾ പൂർത്തിയാക്കുക.', 'യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് നൽകുക.'],
 'ഗ്രാന്റ് കിട്ടിയാൽ മാത്രം\nപോരാ, റിപ്പോർട്ടുകൾ കൃത്യമായി\nനൽകണം.', topics.CTAS['inc'][1], mentor='B', series='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര', ep=10, next='അടുത്ത എപ്പിസോഡ്', scene='office', theme='faq',
 cap_ml='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര, എപ്പിസോഡ് 10: ഗ്രാന്റ് കിട്ടിയ ശേഷം ചെയ്യേണ്ട കാര്യങ്ങൾ. മൈൽസ്റ്റോണുകളും റിപ്പോർട്ടുകളും എങ്ങനെ കൈകാര്യം ചെയ്യാം എന്ന് നോക്കാം. SCHEME എന്ന് കമന്റ് ചെയ്യൂ!',
 cap_en="Athira's incubation journey, episode 10: What to do after receiving a grant. Learn about milestones and reports. Comment SCHEME!",
 cap_mg='Athirayude incubation yatra, episode 10: Grant kittiya sesham cheyyenda karyangal. Comment SCHEME!')

desk('ibk001', 'incubator_offer', 'A', 'ഇൻകുബേറ്ററിൽ സീറ്റ് കിട്ടി.\nഇക്വിറ്റി കൊടുക്കണോ?', [('W', 'wide', 'ഇൻകുബേറ്റർ ഷെയർ ചോദിക്കുന്നു. ഞാൻ ഇത് ഒപ്പിടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ കരാറിലെ നിബന്ധനകൾ നീ തന്നെ വായിക്കണം.'), ('W', 'close', 'അവർ പണമൊന്നും തരുന്നില്ലല്ലോ, പിന്നെന്തിനാ ഷെയർ?'), ('K', 'panel:office', 'ഷബ്നയ്ക്ക് ലാബ് സൗകര്യങ്ങളും മെന്റർഷിപ്പും അവിടെ ലഭിക്കുന്നുണ്ട്.'), ('K', 'panel:handshake', 'സേവനങ്ങൾക്കായി ചിലർ ചെറിയൊരു ശതമാനം ഇക്വിറ്റി എടുക്കാറുണ്ട്.'), ('W', 'think:docs', 'അപ്പോൾ എന്റെ ഐഡിയയുടെ ഉടമസ്ഥാവകാശം അവർക്ക് പോകുമോ?'), ('K', 'panel:shield', 'ഇല്ല. IP അഥവാ ഐഡിയയുടെ അധികാരം നിനക്ക് തന്നെയായിരിക്കണം.'), ('K', 'panel:search', 'ലോക്ക്-ഇൻ കാലാവധിയും അടുത്ത റൗണ്ട് അവകാശങ്ങളും നോക്കണം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ പേപ്പറിൽ ഉണ്ടോ? ഞാൻ പേടിച്ചു പോയി!'), ('K', 'wide', 'അഗ്രിമെന്റ് വായിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.'), ('W', 'close', 'ശരി, ഞാൻ ഇത് നന്നായി പരിശോധിക്കാം.')],
 'ഇൻകുബേറ്റർ കരാറിലെ ഇക്വിറ്റി\nശ്രദ്ധിച്ച് മാത്രം ഒപ്പിടുക', topics.CTAS['inc'][1], example='ഷബ്ന', theme='new', opener='office',
 cap_ml='ഇൻകുബേറ്ററുകൾ സേവനങ്ങൾക്ക് ഇക്വിറ്റി ചോദിക്കാറുണ്ട്. കരാർ ഒപ്പിടും മുൻപ് IP ഉടമസ്ഥാവകാശം പരിശോധിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Incubators may take equity for services. Always check IP ownership and exit terms before signing. Comment your questions below.',
 cap_mg='Incubation agreement-ൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. Equity, IP ownership എന്നിവ മനസ്സിലാക്കൂ. INCUBATION എന്ന് കമന്റ് ചെയ്യൂ.')


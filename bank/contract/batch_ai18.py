# contract: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd113', 'client_deal', 'A', 'office', 'വാട്സാപ്പ് മെസ്സേജ്\nകരാറായി കോടതിയിൽ\nഉപയോഗിക്കാമോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ഡീൽ വാട്സാപ്പിൽ ഉറപ്പിച്ചു, ഇതിന് നിയമപരമായി വാല്യൂ ഉണ്ടോ?'), ('V', 'V', 'നേഹ, ഉണ്ട്, ചാറ്റുകളും ഇമെയിലുകളും കോടതിയിൽ തെളിവായി നൽകാൻ സാധിക്കും.'), ('A', 'A', 'പക്ഷേ ഒപ്പിട്ട ഒരു കരാർ ഉണ്ടെങ്കിൽ കാര്യങ്ങൾ കുറച്ചുകൂടി എളുപ്പമാകില്ലേ?'), ('V', 'wide', 'അതെ, തർക്കങ്ങൾ വന്നാൽ കൃത്യമായി എഴുതി ഒപ്പിട്ട കരാറാണ് ഏറ്റവും നല്ലത്.')],
 'ചാറ്റുകൾ നല്ലതാണ്\nകരാറുകൾ അതിലും നല്ലത്', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ബിസിനസ് കാര്യങ്ങൾ വാട്സാപ്പിൽ സംസാരിക്കുമ്പോൾ ശ്രദ്ധിക്കുക. ചാറ്റുകൾ തെളിവായി ഉപയോഗിക്കാം എങ്കിലും ഒരു ഒപ്പിട്ട കരാർ ഉണ്ടാക്കുന്നതാണ് എപ്പോഴും സുരക്ഷിതം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Can WhatsApp chats be used as evidence for business deals? While they are valid, a signed written contract is much stronger in case of disputes. Do you have written agreements with your clients?',
 cap_mg='Business deal WhatsAppil urappichal athinu value undo? Chats evidence ayi upayogikkam ennalum oru signed contract undakkunnathanu eppozhum nallath. Ningalkku ithil enthu samshayam aanu ullath?')

duo('kcd114', 'unpaid_dues', 'B', 'metro', 'ജോലി കഴിഞ്ഞിട്ടും\nക്ലയന്റ് പണം തരാതെ\nമുങ്ങുന്നുണ്ടോ?', [('A', 'wide', 'കിരണേ, സർവീസ് കരാറിൽ പണം നൽകേണ്ട തീയതിയും രീതിയും കൃത്യമായി എഴുതാറുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, പണി കഴിഞ്ഞാൽ തരാം എന്ന് അവർ വാക്കാൽ പറഞ്ഞിട്ടുണ്ട്.'), ('A', 'A', 'അത് പോരാ, എത്ര ദിവസത്തിനുള്ളിൽ പണം തരണമെന്ന് കരാറിൽ വേണം.'), ('V', 'wide', 'പേയ്മെന്റ് ടേംസ് കരാറിൽ ഉണ്ടെങ്കിൽ പണം ചോദിക്കാൻ ഒരു ധൈര്യമാണ്.')],
 'പേയ്മെന്റ് രീതികൾ\nകരാറിൽ എഴുതുക', topics.CTAS['contract'][0], theme='crm',
 cap_ml='സർവീസ് ബിസിനസിൽ പണം കൃത്യമായി കിട്ടാൻ കരാറിൽ പേയ്മെന്റ് ടേംസ് ഉൾപ്പെടുത്തണം. തീയതിയും ലേറ്റ് ഫീസും നേരത്തെ തീരുമാനിച്ചാൽ തർക്കങ്ങൾ ഒഴിവാക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Is your client delaying payments? Ensure your service agreement clearly states the payment terms and deadlines. What is your biggest challenge with client payments?',
 cap_mg='Service businessil panam kittaivaikunnundo? Payment terms karayril krithyamayi ezhuthanam. Ningalkku ithil enthu samshayam aanu ullath? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum')

duo('kcd115', 'staff_contract', 'B', 'library', 'സ്റ്റാമ്പ് പേപ്പറിൽ\nഅല്ലാത്ത കരാർ\nകോടതി തള്ളിക്കളയുമോ?', [('A', 'wide', 'അനൂപേ, ജീവനക്കാരുടെ കരാർ വെറും വെള്ളക്കടലാസിൽ ഒപ്പിട്ടാൽ മതിയോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം കരാറുകൾക്ക് സ്റ്റാമ്പ് ഡ്യൂട്ടി അടയ്ക്കണം.'), ('A', 'A', 'സ്റ്റാമ്പ് ഡ്യൂട്ടി അടയ്ക്കാത്ത കരാറുകൾ കോടതിയിൽ തെളിവായി എടുക്കില്ലേ?'), ('V', 'wide', 'പിഴയും ബാക്കി തുകയും അടയ്ക്കുന്നത് വരെ കോടതി അത് സ്വീകരിക്കില്ല.')],
 'സ്റ്റാമ്പ് ഡ്യൂട്ടി\nകൃത്യമായി അടയ്ക്കുക', topics.CTAS['contract'][0], theme='new',
 cap_ml='കേരളത്തിൽ ബിസിനസ് കരാറുകൾ ചെയ്യുമ്പോൾ സ്റ്റാമ്പ് ഡ്യൂട്ടി കാര്യത്തിൽ ശ്രദ്ധ വേണം. സ്റ്റാമ്പ് പേപ്പറിൽ അല്ലാത്ത കരാറുകൾ തെളിവായി ഹാജരാക്കുമ്പോൾ നിയമപരമായ തടസ്സങ്ങൾ ഉണ്ടാകാം. ഇ-സ്റ്റാമ്പിംഗ് സൗകര്യം ഇപ്പോൾ ലഭ്യമാണ്.',
 cap_en='Agreements in Kerala are governed by the Kerala Stamp Act 1959. An unstamped agreement may not be accepted as evidence until the penalty is paid. Have you used e-stamping for your contracts?',
 cap_mg='Kerala Stamp Act prakaram karayrukal stamp paperil aayirikkanam. Stamp duty adykkatha karayrukal courtil prashnamayekkum. Ningal e-stamping upayogikkarundo?')

duo('kct116', 'vendor_deal', 'A', 'rooftop', '3 കാര്യം:\nസപ്ലയർ കരാറിൽ\nനിങ്ങൾ നോക്കേണ്ടത്', [('A', 'wide', 'ശ്യാമേ, സപ്ലയറുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെയാണ് പ്രധാനമായും നോക്കേണ്ടത്?'), ('V', 'V', 'ആര്യേ, സാധനത്തിന്റെ ക്വാളിറ്റി, ഡെലിവറി സമയം, കേടുപാടുകൾ വന്നാൽ ആര് ഉത്തരവാദി.'), ('A', 'A', 'ഇതൊക്കെ വെറും വാക്കിൽ പറഞ്ഞാൽ പോരേ, എന്തിനാണ് കരാർ?'), ('V', 'wide', 'സാധനം വൈകിയാലോ കേടുവന്നാലോ നഷ്ടം വരാതിരിക്കാൻ കരാർ വേണം.')],
 'സപ്ലയർ കരാർ\nബിസിനസിന് സുരക്ഷ', topics.CTAS['contract'][1], theme='tip',
 cap_ml='സപ്ലയർമാരുമായി കരാറിൽ ഏർപ്പെടുമ്പോൾ ഗുണനിലവാരവും ഡെലിവറി സമയവും കൃത്യമായി രേഖപ്പെടുത്തണം. ഇത് ബിസിനസിലെ അപ്രതീക്ഷിത നഷ്ടങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ സപ്ലയറുമായി കരാർ ഉണ്ടോ?',
 cap_en='When dealing with vendors, always define quality specs, delivery timelines, and liability for defects in writing. A solid vendor agreement protects your business from delays. Do you have a written deal with your suppliers?',
 cap_mg='Supplierumayi kararu undakkumpol quality, delivery time enniva krithyamayi ezhuthanam. Ithu nalla oru business reethiyanu. Ningalude supplierumayi written contract undo?')

duo('kcd117', 'freelance_service', 'B', 'home', 'നിങ്ങൾ ചെയ്ത വർക്ക്\nക്ലയന്റിന് സ്വന്തമാകുന്നത്\nഎപ്പോൾ?', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസ് വർക്ക് ചെയ്തു കൊടുത്തു, അതിന്റെ ഐപി ആർക്കായിരിക്കും?'), ('V', 'V', 'സ്നേഹേ, കരാറിൽ പ്രത്യേകം പറഞ്ഞിട്ടില്ലെങ്കിൽ അത് ചെയ്ത ആൾക്ക് തന്നെയാകാം.'), ('A', 'A', 'അപ്പോൾ ക്ലയന്റിന് അത് സ്വന്തമാകാൻ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'കരാറിൽ ഐപി ആർക്ക് എന്ന് വ്യക്തമായി എഴുതിയിരിക്കണം.')],
 'ഐപി ആർക്ക്?\nകരാറിൽ പറയണം', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ബിസിനസിൽ ഐപി അഥവാ ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി ആർക്ക് സ്വന്തം എന്നത് തർക്കങ്ങൾക്ക് കാരണമാകാറുണ്ട്. സർവീസ് കരാറുകളിൽ ഇത് വ്യക്തമായി എഴുതേണ്ടത് അത്യാവശ്യമാണ്. നിങ്ങളുടെ വർക്കുകളുടെ ഐപി സുരക്ഷിതമാണോ?',
 cap_en='Who owns the work created by a consultant or freelancer? Unless specified in the contract, IP ownership can become a dispute. Ensure your agreements cover IP and confidentiality. Are your creative assets protected?',
 cap_mg='Freelance workinte IP arkku swantham? Karayril krithyamayi paranjillengil athu prashnamayekkum. Ningalude agreementsil IP clause undo?')

duo('kcd118', 'client_deal', 'B', 'beach', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ\nനിങ്ങളുടെ പഴയ കരാറുകൾ\nപരിശോധിക്കുമോ?', [('A', 'wide', 'നിഖിലേ, ബിസിനസ്സിൽ ഫണ്ട് വരാൻ കരാറുകൾക്ക് എന്ത് പങ്കാണുള്ളത്?'), ('V', 'V', 'ദിവ്യേ, ഇൻവെസ്റ്റർമാർ ഡ്യൂ ഡിലിജൻസ് സമയത്ത് നിങ്ങളുടെ പ്രധാന കരാറുകൾ പരിശോധിക്കും.'), ('A', 'A', 'എല്ലാ ക്ലയന്റ് കരാറുകളും അവർ നോക്കുമോ?'), ('V', 'wide', 'അതെ, വരുമാനവും നിയമപരമായ സുരക്ഷയും ഉറപ്പാക്കാൻ അവർ കരാറുകൾ നോക്കും.')],
 'കരാറുകൾ ശരിയാക്കൂ\nഫണ്ട് ഉറപ്പാക്കൂ', topics.CTAS['contract'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർമാർ ഒരു ബിസിനസ്സിൽ പണം മുടക്കുന്നതിന് മുൻപ് ആ ബിസിനസ്സിന്റെ എല്ലാ പ്രധാന കരാറുകളും പരിശോധിക്കും. കൃത്യമായ കരാറുകൾ ഉണ്ടാവുന്നത് ബിസിനസ്സിന്റെ വിശ്വാസ്യത വർദ്ധിപ്പിക്കും. നിങ്ങളുടെ കരാറുകൾ റെഡിയാണോ?',
 cap_en='Investors check key customer and vendor contracts during due diligence to ensure business stability. Having well-drafted contracts makes your startup investment-ready. Have you organized your business contracts?',
 cap_mg='Investor varumpol ningalude contracts check cheyyum. Businessinte legal safety nokkan ithu mukhyaamanu. Ningalude contracts ellaam registeril suksichittundo?')

duo('kcd119', 'client_deal', 'A', 'classroom', 'വാക്കാൽ പറഞ്ഞ ഡീൽ\nബിസിനസിൽ പാരയാകുമോ?', [('A', 'wide', 'ആദർശേ, എന്റെ സുഹൃത്തല്ലേ, എന്തിനാണ് ഒരു കരാർ എന്ന് അവൻ ചോദിക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, സൗഹൃദം വേറെ ബിസിനസ് വേറെ, തർക്കം വന്നാൽ കരാറാണ് വലുത്.'), ('A', 'A', 'കരാറിൽ എന്തൊക്കെയാണ് പ്രധാനമായും ഉണ്ടാവേണ്ടത്?'), ('V', 'wide', 'ആരൊക്കെയാണ് പാർട്ടി, എന്ത് ജോലി, എത്ര പണം, തർക്കം വന്നാൽ എന്ത്.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ബിസിനസിൽ സൗഹൃദത്തേക്കാൾ വലിയത് വ്യക്തമായ കരാറുകളാണ്. തർക്കങ്ങൾ ഒഴിവാക്കാൻ എല്ലാം എഴുതി ഒപ്പിടുന്നത് ശീലമാക്കുക. പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Never mix friendship with business deals. A written contract covering parties, scope, and payment terms is essential to avoid future conflicts. Send this to a friend starting a shop.',
 cap_mg='Businessil clear aya kararu venam. Souhrudam kaaranam contract illathirikkiruthu. Puthiya business thudangunna ninte aa koottukaranu ithu ayachu kodukkoo.')


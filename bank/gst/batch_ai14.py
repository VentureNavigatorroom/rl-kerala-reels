# gst: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd168', 'online_seller', 'B', 'home', 'ഓൺലൈൻ കച്ചവടം തുടങ്ങാൻ\nGST വേണോ?\nപുതിയ നിയമം', [('A', 'wide', 'അരുണേ, മീഷോയിൽ കുർത്ത വിൽക്കാൻ പേപ്പറുകൾ റെഡിയാക്കണം.'), ('V', 'V', 'സ്നേഹേ, അതിന് ആദ്യം GST എടുക്കേണ്ടി വരും.'), ('A', 'A', 'കേരളത്തിന് പുറത്ത് വിൽക്കുന്നില്ലെങ്കിൽ പാൻ കാർഡ് മതി.'), ('V', 'wide', 'പാൻ വെച്ച് എൻറോൾമെന്റ് നമ്പർ എടുത്താൽ മതിയാകും.')],
 'കേരളത്തിനകത്താണോ കച്ചവടം?\nപാൻ മതി', topics.CTAS['gst'][1], theme='new',
 cap_ml='ഓൺലൈനിൽ സാധനങ്ങൾ വിൽക്കാൻ എല്ലാർക്കും GST വേണ്ട. കേരളത്തിന് പുറത്ത് വിൽക്കുന്നില്ലെങ്കിൽ പാൻ കാർഡ് ഉപയോഗിച്ച് എൻറോൾമെന്റ് നമ്പർ എടുത്താൽ മതി. ഇത് ആമസോൺ അല്ലെങ്കിൽ മീഷോ പോലുള്ള സൈറ്റുകൾ അനുവദിക്കുന്നുണ്ടോ എന്ന് നോക്കണം. നിങ്ങൾക്ക് ഇത് ഉപകാരപ്പെടുമോ?',
 cap_en="You don't always need GST to sell online. If you sell only within Kerala, a PAN-based enrolment number is enough as per recent notifications. Check if your marketplace supports this. Does this simplify your plan?",
 cap_mg='Onlineil sadhanangal vilkkan ellarkkum GST venda. Kerala thinakathu mathramanu vilppana enkil PAN card upayogichu enrolment number eduthaal mathi. Marketplace ithu allow cheyyunnundo ennu nokkanam. Ningalkku ithu upakarappadumo?')

duo('gd169', 'trader', 'A', 'office', 'വാടകക്കരാർ ഉണ്ടെങ്കിൽ\nഓണറുടെ NOC വേണോ?\nപുതിയ മാറ്റം', [('A', 'wide', 'രാഹുലേ, കടയുടെ GST എടുക്കാൻ ഓണർ സമ്മതിക്കുന്നില്ല.'), ('V', 'V', 'നേഹ, രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ കയ്യിലുണ്ടോ?'), ('A', 'A', 'അതുണ്ട് പക്ഷെ ഓഫീസർ NOC ചോദിക്കില്ലേ?'), ('V', 'wide', 'ഇല്ല രജിസ്റ്റർ ചെയ്ത കരാറുണ്ടെങ്കിൽ NOC വേണ്ട.')],
 'രജിസ്റ്റർ ചെയ്ത കരാർ മാത്രം\nമതിയാകും', topics.CTAS['gst'][0], theme='faq',
 cap_ml='GST രജിസ്ട്രേഷന് വാടകക്കരാർ രജിസ്റ്റർ ചെയ്തതാണെങ്കിൽ ഉടമയുടെ സമ്മതപത്രം അഥവാ NOC ആവശ്യമില്ല. 2026 ഒക്ടോബറിലെ സർക്കുലർ പ്രകാരം ഉദ്യോഗസ്ഥർ അധിക രേഖകൾ ചോദിക്കാൻ പാടില്ല. നിങ്ങളുടെ കയ്യിൽ രജിസ്റ്റർ ചെയ്ത എഗ്രിമെന്റ് ഉണ്ടോ?',
 cap_en="A registered rent agreement is enough for GST registration. Officers cannot demand an owner's NOC or extra documents as per the latest CBIC circular. Do you have a registered agreement ready?",
 cap_mg='GST registrationu vadakakkaraar register cheythathaanenkil ownerude NOC avashyamilla. 2026 Octoberile circular prakaram officers adhikam rekhakal chodhikkan paadilla. Ningalude kayyil registered agreement undo?')

duo('gd170', 'service_pro', 'B', 'beach', 'മറ്റ് സംസ്ഥാനങ്ങളിൽ\nസർവീസ് നൽകാൻ\nGST വേണോ?', [('A', 'wide', 'നിഖിലേ, ബെംഗളൂരുവിലെ കമ്പനിക്ക് വേണ്ടി വെബ്സൈറ്റ് ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, അതിന് GST ഉണ്ടോ അതോ 20 ലക്ഷം കഴിയണോ?'), ('A', 'A', 'സർവീസിന് 20 ലക്ഷം വരെ GST എടുക്കേണ്ടതില്ല.'), ('V', 'wide', 'അതുകൊണ്ട് ഉടനെ രജിസ്ട്രേഷൻ നിർബന്ധമില്ല.')],
 'സർവീസിന് 20 ലക്ഷം\nവരെ ഇളവുണ്ട്', topics.CTAS['gst'][1], theme='crm',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സർവീസ് നൽകുന്നവർക്ക് 20 ലക്ഷം രൂപ വരെ GST രജിസ്ട്രേഷൻ നിർബന്ധമില്ല. സാധനങ്ങൾ വിൽക്കുന്നവർക്കുള്ള നിയമമല്ല സർവീസ് നൽകുന്നവർക്ക്. നിങ്ങളുടെ ബിസിനസ് സർവീസ് ആണോ?',
 cap_en='Inter-state service providers are exempt from GST registration up to a turnover of 20 lakh. This is different from the rules for selling goods. Is your business service-based?',
 cap_mg='Matu samsthanangalilekku service nalkunnavarkku 20 lakh vare GST registration nirbandhamilla. Sadhanangal vilkkunnavarkkulla niyamamalla service nalkunnavarkku. Ningalude business service aano?')

duo('gd171', 'nri_business', 'A', 'metro', 'ഗൾഫിലുള്ള സഹോദരന്\nനാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ\nഇതറിയാമോ?', [('A', 'wide', 'കിരണേ, നാട്ടിൽ പുതിയ ഷോപ്പ് തുടങ്ങാൻ പ്ലാൻ ഉണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ടേൺഓവർ 40 ലക്ഷം കടക്കുമോ എന്ന് നോക്കിയോ?'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ GST എടുക്കാൻ വൈകരുത്.'), ('V', 'wide', 'അല്ലെങ്കിൽ വലിയ തുക പിഴ വരാൻ സാധ്യതയുണ്ട്.')],
 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന\nസഹോദരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്നവർ ടേൺഓവർ പരിധി ശ്രദ്ധിക്കണം. 40 ലക്ഷം കടന്നാൽ GST രജിസ്ട്രേഷൻ എടുത്തിരിക്കണം. ഇത് നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='NRIs planning a business in Kerala must track their turnover. Crossing 40 lakh requires GST registration to avoid penalties. Send this to your brother planning to start a shop.',
 cap_mg='Naattil business thudangunnavar turnover paridhi sradhikkanam. 40 lakh kadannal GST registration eduthirikkanam. Ithu naattil business thudangan agrahikkunna ningalude sahodharanu ayachu kodukkoo.')

duo('gd172', 'new_company', 'B', 'library', 'കച്ചവടം ഇല്ലാത്ത മാസം\nറിട്ടേൺ നൽകണോ?\nപലരും തെറ്റിക്കുന്നു', [('A', 'wide', 'അനൂപേ, ഈ മാസം കച്ചവടം ഒന്നുമില്ല അതുകൊണ്ട് റിട്ടേൺ വേണ്ടല്ലോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അങ്ങനെ വിചാരിക്കരുത് നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം.'), ('A', 'A', 'അതിനും വൈകിയാൽ ഓരോ ദിവസവും പിഴ വരും.'), ('V', 'wide', 'വിൽപ്പന ഇല്ലെങ്കിലും കൃത്യസമയത്ത് റിട്ടേൺ നൽകണം.')],
 'വിൽപ്പന ഇല്ലെങ്കിലും\nറിട്ടേൺ മറക്കരുത്', topics.CTAS['gst'][1], theme='faq',
 cap_ml='ബിസിനസ്സിൽ വിൽപന ഇല്ലാത്ത മാസങ്ങളിലും GST റിട്ടേൺ ഫയൽ ചെയ്യണം. ഇതിനെ നിൽ റിട്ടേൺ എന്ന് പറയുന്നു. വൈകിയാൽ ദിവസേന പിഴ അടക്കേണ്ടി വരും. നിങ്ങൾ കൃത്യമായി റിട്ടേൺ ഫയൽ ചെയ്യാറുണ്ടോ?',
 cap_en='Even with zero sales, you must file a GST return known as a Nil return. Delaying this leads to daily late fees. Are you filing your returns on time?',
 cap_mg='Businessil vilpana illatha masangaliulm GST return file cheyyanam. Ithine Nil return ennu parayunnu. Vaikiyal divasena pizha adakkendi varum. Ningal krithyamayi return file cheyyarundo?')

duo('gd173', 'trader', 'B', 'rooftop', '3 വർഷം റിട്ടേൺ നൽകിയില്ല\nGST പോർട്ടൽ ബ്ലോക്ക് ആയോ?\nപുതിയ വഴി', [('A', 'wide', 'ശ്യാമേ, മൂന്ന് വർഷമായി റിട്ടേൺ നൽകിയില്ല പോർട്ടൽ ബ്ലോക്ക് ആയി.'), ('V', 'V', 'ആര്യേ, അൺബാറിംഗ് റിക്വസ്റ്റ് നൽകാൻ ഇപ്പോൾ സൗകര്യമുണ്ട്.'), ('A', 'A', 'പോർട്ടലിൽ കയറി പുതിയ റിക്വസ്റ്റ് നൽകി നോക്കൂ.'), ('V', 'wide', 'ഓഫീസർ അനുമതി നൽകിയാൽ പഴയത് ഫയൽ ചെയ്യാം.')],
 'പോർട്ടലിൽ അൺബാറിംഗ്\nറിക്വസ്റ്റ് നൽകാം', topics.CTAS['gst'][0], theme='new',
 cap_ml='മൂന്ന് വർഷം റിട്ടേൺ നൽകാത്തവരുടെ പോർട്ടൽ ബ്ലോക്ക് ആയാലും ഇപ്പോൾ അപേക്ഷ നൽകാൻ വഴിുണ്ട്. പോർട്ടലിലെ സർവീസസ് മെനുവിൽ അൺബാറിംഗ് റിക്വസ്റ്റ് നൽകാം. നിങ്ങളുടെ GST ലോഗിൻ ബ്ലോക്ക് ആണോ?',
 cap_en='If your GST returns are blocked after 3 years, you can now raise an Unbarring Request on the portal. The jurisdictional officer will decide on the request. Is your GST portal access blocked?',
 cap_mg='Moonnu varsham return nalkathavarude portal block ayalum ippol apeksha nalkan vazhiyundu. Portalile Services menuvil Unbarring Request nalkam. Ningalude GST login block aano?')

duo('gt174', 'trader', 'B', 'classroom', '3 കാര്യം:\nGST അപേക്ഷയിൽ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ആദർശേ, GST അപേക്ഷ നൽകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ആധാർ ലിങ്ക് ചെയ്ത മൊബൈൽ കയ്യിൽ വേണം.'), ('A', 'A', 'രണ്ടാമത് അഡ്രസ് പ്രൂഫ് കൃത്യമായി അപ്ലോഡ് ചെയ്യണം.'), ('V', 'wide', 'മൂന്നാമത് ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് അല്ലെങ്കിൽ ചെക്ക് വേണം.')],
 'പേപ്പറുകൾ കൃത്യമായാൽ\nഅപ്രൂവൽ എളുപ്പമാകും', topics.CTAS['gst'][1], theme='tip',
 cap_ml='GST രജിസ്ട്രേഷന് പ്രധാനമായും പാൻ, ആധാർ, ഫോട്ടോ, ബിസിനസ് അഡ്രസ് പ്രൂഫ്, ബാങ്ക് വിവരങ്ങൾ എന്നിവ വേണം. ആധാർ ലിങ്ക് ചെയ്ത മൊബൈലിൽ OTP വരുന്നത് നിർബന്ധമാണ്. നിങ്ങളുടെ രേഖകൾ എല്ലാം കയ്യിലുണ്ടോ?',
 cap_en='For GST registration, ensure you have your PAN, Aadhaar, photo, address proof, and bank details ready. Aadhaar OTP is essential for verification. Do you have all the documents ready?',
 cap_mg='GST registrationu pradhanamayum PAN, Aadhaar, photo, business address proof, bank vivarangal enniva venam. Aadhaar link cheytha mobileil OTP varunnathu nirbandhamanu. Ningalude rekhakal ellam kayyilundo?')

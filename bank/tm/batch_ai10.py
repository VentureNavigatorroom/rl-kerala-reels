# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd061', 'd2c_brand', 'B', 'office', 'ലോഗോ മാറിയാൽ പഴയ\nട്രേഡ്മാർക്ക് നടക്കുമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ഡിസൈൻ മാറ്റിയപ്പോൾ ട്രേഡ്മാർക്ക് വീണ്ടും എടുക്കേണ്ടി വരുമോ?'), ('V', 'V', 'നേഹ, പഴയ അപേക്ഷ നിലനിൽക്കില്ലേ?'), ('A', 'A', 'ലോഗോയിൽ വലിയ മാറ്റം വരുത്തിയാൽ പുതിയ അപേക്ഷ നൽകണം.'), ('V', 'wide', 'ബ്രാൻഡ് ഐഡന്റിറ്റി മാറുമ്പോൾ പുതിയ ഫയലിംഗ് വേണം.')],
 'ലോഗോ മാറിയാൽ\nഫയലിംഗ് പുതിയത്', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ബ്രാൻഡ് ലോഗോ മാറ്റുമ്പോൾ ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിയുക. പ്രധാന മാറ്റങ്ങൾ വരുമ്പോൾ പുതിയ അപേക്ഷ നൽകേണ്ടി വരും. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാണോ?',
 cap_en='Learn what happens to your trademark when you redesign your brand logo. Significant changes require a fresh filing. Is your brand identity protected?',
 cap_mg='Brand logo maattumbol trademark apekshayil shraddhikkenda kaaryangal ariyuka. Pradhaana maattangal varumbol puthiya apeaksha nalkenda varum. Ningalude brand surakshithamaano?')

duo('tmd062', 'food_brand', 'A', 'home', 'ഫയൽ ചെയ്തു എന്ന് കരുതി\nആർ ചിഹ്നം വെയ്ക്കരുത്', [('A', 'wide', 'അരുണേ, സർട്ടിഫിക്കറ്റ് കിട്ടും മുമ്പ് ലേബലിൽ ആർ ചിഹ്നം പ്രിന്റ് ചെയ്തു.'), ('V', 'V', 'സ്നേഹേ, അപേക്ഷ കൊടുത്ത ഉടൻ വെയ്ക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഫയൽ ചെയ്യുമ്പോൾ ടിഎം ചിഹ്നവും രജിസ്ട്രേഷൻ കിട്ടിയ ശേഷമേ ആർ ചിഹ്നവും ഉപയോഗിക്കാവൂ.'), ('V', 'wide', 'നിയമപരമായ രജിസ്ട്രേഷൻ പൂർത്തിയാകാതെ ആർ ചിഹ്നം പാടില്ല.')],
 'ഗൾഫിൽ നിന്ന് വന്ന്\nകട തുടങ്ങുന്ന കൂട്ടുകാരന് അയക്കൂ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ഉടൻ ആർ ചിഹ്നം ഉപയോഗിക്കുന്നത് തെറ്റാണ്. രജിസ്ട്രേഷൻ ലഭിച്ച ശേഷം മാത്രമേ അത് ഉപയോഗിക്കാൻ പാടുള്ളൂ. ഇത് നാട്ടിൽ കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Using the registered symbol before getting official trademark approval is incorrect. Use the TM symbol during filing and R symbol only after registration. Send this to your friend starting a business back home.',
 cap_mg='Trademark file cheytha udan R symbol upayogikkunnath thettaanu. Registration labhicha shesham maathramae ath upayogikkaan paadullu. ith naattil kada thudangunna suhruthinu ayachu kodukkoo.')

duo('tmd063', 'salon_clinic', 'B', 'hospital', 'ക്ലിനിക് പേര് MCA നൽകിയാൽ\nബ്രാൻഡ് സുരക്ഷിതമാണോ?', [('A', 'wide', 'ജോസഫേ, കമ്പനി പേര് ലഭിച്ചതുകൊണ്ട് എന്റെ ബ്രാൻഡ് സുരക്ഷിതമായി എന്ന് കരുതി.'), ('V', 'V', 'ലക്ഷ്മീ, അത് പോരേ ബിസിനസ് നടത്താൻ?'), ('A', 'A', 'കമ്പനി പേര് അനുവദിക്കുന്നത് ബ്രാൻഡ് ട്രേഡ്മാർക്ക് സംരക്ഷണം നൽകില്ല.'), ('V', 'wide', 'ബ്രാൻഡ് പേര് വേറെ തന്നെ രജിസ്റ്റർ ചെയ്യണം.')],
 'കമ്പനി പേരല്ല\nബ്രാൻഡ് സംരക്ഷണം', topics.CTAS['tm'][0], theme='new',
 cap_ml='കമ്പനി രജിസ്ട്രേഷനും ബ്രാൻഡ് ട്രേഡ്മാർക്കും രണ്ടാണ്. MCA നൽകുന്ന പേര് ബ്രാൻഡ് സംരക്ഷണം ഉറപ്പാക്കില്ല. നിങ്ങളുടെ സ്ഥാപനത്തിന് ബ്രാൻഡ് സംരക്ഷണം ഉണ്ടോ?',
 cap_en='Company name approval from MCA does not automatically grant trademark protection for your brand. Both are distinct legal processes. Have you registered your brand separately?',
 cap_mg='Company registration um brand trademark um rendaanu. MCA nalkunna peru brand samrakshanam urappaakkilla. Ningalude sthaapanathinu brand samrakshanam undo?')

duo('tmd064', 'app_founder', 'B', 'metro', 'ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നു.\nഎത്ര നാളകം മറുപടി നൽകണം?', [('A', 'wide', 'കിരണേ, പോർട്ടലിൽ അപേക്ഷയ്ക്ക് ഒബ്ജക്ഷൻ വന്നു എന്ന് കാണുന്നു.'), ('V', 'V', 'അഞ്ജലീ, മറുപടി നൽകാൻ സമയം ഉണ്ടോ?'), ('A', 'A', 'ഒബ്ജക്ഷൻ നോട്ടീസ് വന്നാൽ മുപ്പത് ദിവസത്തിനകം വ്യക്തമായ മറുപടി നൽകണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് മറുപടി നൽകാതിരുന്നാൽ അപേക്ഷ ഉപേക്ഷിക്കപ്പെടാം.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസം', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ഒബ്ജക്ഷൻ വന്നാൽ കൃത്യസമയത്ത് മറുപടി നൽകേണ്ടതുണ്ട്. മുപ്പത് ദിവസത്തിനുള്ളിൽ മറുപടി നൽകിയില്ലെങ്കിൽ അപേക്ഷ നിരസിക്കപ്പെടാം. നിങ്ങളുടെ അപേക്ഷ സ്റ്റാറ്റസ് പരിശോധിക്കാറുണ്ടോ?',
 cap_en='Responding to a trademark objection within thirty days is critical to keep your filing active. Delay can lead to abandonment of the application. Do you track your trademark status regularly?',
 cap_mg='Trademark apekshayil objection vannaal krithyasamayath marupadi nalkendathund. Muppath divasathinnullil marupadi nalkiyillengil apeksha nirasikkappadaam. Ningalude apeksha status parishodikkaarundo?')

duo('tmd065', 'copied_brand', 'B', 'beach', 'ജേണലിൽ വന്ന പരസ്യം\nശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും', [('A', 'wide', 'നിഖിലേ, നമ്മുടെ ബ്രാൻഡിന് സമാനമായ പേര് ജേണലിൽ പ്രസിദ്ധീകരിച്ചു.'), ('V', 'V', 'ദിവ്യേ, ഇനി എന്ത് ചെയ്യാൻ പറ്റും?'), ('A', 'A', 'ജേണൽ പ്രസിദ്ധീകരിച്ച് നാല് മാസത്തിനകം ഓപ്പോസിഷൻ ഫയൽ ചെയ്യാം.'), ('V', 'wide', 'സമയപരിധി കഴിഞ്ഞാൽ പിന്നെ എതിർക്കാൻ കഴിയില്ല.')],
 'ഓപ്പോസിഷൻ നൽകാൻ\n4 മാസം', topics.CTAS['tm'][0], theme='crm',
 cap_ml='സമാനമായ ബ്രാൻഡ് പേരുകൾ ട്രേഡ്മാർക്ക് ജേണലിൽ വരുമ്പോൾ എതിർക്കാൻ നാല് മാസം സമയമുണ്ട്. സമയബന്ധിതമായി നടപടി എടുത്തില്ലെങ്കിൽ ബ്രാൻഡ് കൈവിട്ടുപോകാം. നിങ്ങളുടെ ബ്രാൻഡ് പേര് മറ്റാരെങ്കിലും ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='You have a four-month window to file opposition when a similar brand name gets published in the trademark journal. Timely legal action is essential. Are you monitoring official trademark publications?',
 cap_mg='Samaanamaaya brand perukal trademark journalil varumbol ethirkkaan naal maasam samayamund. Samayabandhithamaayi nadapadi eduthillengil brand kaivittupogaam. Ningalude brand peru mattaarengilum upayogikkunnundo?')

duo('tmd066', 'copied_brand', 'B', 'gym', 'ജിമ്മും പ്രോട്ടീനും ഒന്നിച്ചാണോ\nട്രേഡ്മാർക്ക് ചെയ്യേണ്ടത്?', [('A', 'wide', 'ജസ്റ്റിനേ, ജിമ്മിന്റെ അതേ പേരിൽ പ്രോട്ടീൻ പൗഡറും ഇറക്കാൻ പോകുകയാണ്.'), ('V', 'V', 'റിയാ, ഒരു അപേക്ഷ മതിയാകുമോ?'), ('A', 'A', 'ആകെ നാല്പത്തഞ്ച് ക്ലാസുകൾ ഉണ്ട്, ബിസിനസ് ചെയ്യുന്ന ക്ലാസുകളിൽ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'സേവനവും ഉൽപ്പന്നവും വ്യത്യസ്ത ക്ലാസുകളിൽ വരും.')],
 'ചെയ്യുന്ന ബിസിനസിന്\nകൃത്യമായ ക്ലാസ്', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷനിൽ നാൽപ്പത്തഞ്ച് ക്ലാസുകൾ ഉണ്ട്. നിങ്ങളുടെ ബിസിനസ്സ് ഉൽപ്പന്നമാണോ സേവനമാണോ എന്ന് നോക്കി ശരിയായ ക്ലാസിൽ അപേക്ഷ നൽകണം. നിങ്ങളുടെ ക്ലാസ് ഏതാണെന്ന് അറിയാമോ?',
 cap_en='Trademark registration spans forty-five distinct classes covering products and services. Filing under the correct class ensures full legal protection. Do you know which class your business belongs to?',
 cap_mg='Trademark registrationil naallpathanju classukal und. Ningalude business ulppannamaano sevanamaano enn nokki shariyaaya classil apeksha nalkanam. Ningalude class edhaann ariyaamo?')

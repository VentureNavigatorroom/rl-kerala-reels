# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd235', 'trader', 'B', 'office', 'കച്ചവടത്തിന്റെ GST അപ്രൂവൽ കിട്ടാൻ\nവൈകുമോ?', [('A', 'wide', 'രാഹുലേ, കടയുടെ GST അപ്രൂവൽ കിട്ടാൻ ഒരു മാസത്തോളം വൈകുമോ?'), ('V', 'V', 'നേഹ, ഇല്ലല്ലോ. രേഖകൾ ശരിയാണെങ്കിൽ വേഗത്തിൽ കിട്ടില്ലേ?'), ('A', 'A', 'റിസ്ക് കുറഞ്ഞ അപേക്ഷകൾക്ക് മൂന്ന് പ്രവൃത്തി ദിവസത്തിനകം ഓട്ടോ അപ്രൂവൽ ലഭിക്കും.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ നൽകിയാൽ അനാവശ്യ താമസം ഒഴിവാക്കാം.')],
 'രേഖകൾ കൃത്യമെങ്കിൽ\nലഭിക്കും ഓട്ടോ അപ്രൂവൽ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ ജി.എസ്.ടി അപ്രൂവലിനായി കാത്തിരിക്കുകയാണോ? റിസ്ക് കുറഞ്ഞ അപേക്ഷകൾക്ക് മൂന്ന് പ്രവൃത്തി ദിവസത്തിനകം സിസ്റ്റം വഴി ഓട്ടോ അപ്രൂവൽ ലഭിക്കും. മറ്റ് കേസുകളിൽ സാധാരണയായി ഏഴ് പ്രവൃത്തി ദിവസമാണ് എടുക്കുക. കൃത്യമായ പ്രൂഫുകൾ സമർപ്പിക്കാൻ ശ്രദ്ധിക്കുമല്ലോ?',
 cap_en='Are you waiting for your GST registration approval? Low-risk applications get auto-approved within 3 working days. Otherwise, it usually takes 7 working days. Have you filed your application with correct address documents?',
 cap_mg='Business thudangumbol GST approval-nayi kathirikkukayano? Risk kuranja applications 3 working days-nakam auto-approve akum. Krithyamaya documents nalkiyittundo?')

duo('gd236', 'trader', 'B', 'home', 'GST രജിസ്ട്രേഷന് കെട്ടിടവുടമയുടെ\nNOC വേണമെന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, വാടകക്കടയുടെ GST രജിസ്ട്രേഷന് ഉടമയുടെ NOC വേണമെന്നുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ വേറെ രേഖ വേണോ?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതി, ഉടമയുടെ NOC ആവശ്യപ്പെടാൻ പാടില്ല.'), ('V', 'wide', 'നിയമപരമായ രേഖകൾ മാത്രം സമർപ്പിച്ചാൽ അപേക്ഷ നിരസിക്കില്ല.')],
 'വാടകക്കരാർ മാത്രം മതി\nഉടമയുടെ NOC വേണ്ട', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വാടകക്കെട്ടിടത്തിൽ ബിസിനസ് നടത്തുന്നവർക്ക് GST അപേക്ഷിക്കാൻ രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതിയാകും. കെട്ടിട ഉടമയുടെ NOC പ്രത്യേകം നൽകേണ്ടതില്ലെന്ന് സർക്കുലർ 257/03/2026 വ്യക്തമാക്കുന്നു. കൂടുതൽ സംശയങ്ങൾ താഴെ കുറിക്കുമല്ലോ?',
 cap_en="A registered rent agreement alone is sufficient proof for GST registration in a rented place of business. Officers cannot insist on the landlord's NOC as per Circular 257/03/2026. Do you have a registered rent agreement for your shop?",
 cap_mg='Vadakkedutha sthalathu GST registration-u landlord-nte NOC avashyamundo? Registered rent agreement mathram mathiyakum. Ithu kurichu kooduthal ariyano?')

duo('gd237', 'online_seller', 'B', 'beach', 'കേരളത്തിനകത്ത് ഓൺലൈൻ\nവിൽപനയ്ക്ക് GST വേണോ?', [('A', 'wide', 'നിഖിലേ, കേരളത്തിൽ മാത്രം ഓൺലൈൻ വിൽപന നടത്തിയാൽ ആദ്യമേ GST വേണോ?'), ('V', 'V', 'ദിവ്യേ, ലിമിറ്റ് എത്തുന്നതുവരെ ജി.എസ്.ടി ഇല്ലാതെ വിൽക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'കേരളത്തിനകത്ത് മാത്രമാണെങ്കിൽ പാൻ അടിസ്ഥാനമാക്കിയ എൻറോൾമെന്റ് നമ്പർ മതിയാകും.'), ('V', 'wide', 'വിൽപന 40 ലക്ഷം കവിയുമ്പോൾ മാത്രം GST എടുത്താൽ മതി.')],
 'സംസ്ഥാനത്തിനകത്ത് വിറ്റാൽ\nപാൻ എൻറോൾമെന്റ് മതി', topics.CTAS['gst'][1], theme='new',
 cap_ml='കേരളത്തിനകത്ത് മാത്രം ഓൺലൈൻ വിൽപന നടത്തുന്ന ചെറുകിട കച്ചവടക്കാർക്ക് ആശ്വാസം. ടേൺഓവർ പരിധി എത്തുന്നതുവരെ പാൻ അടിസ്ഥാനമാക്കിയ എൻറോൾമെന്റ് നമ്പർ ഉപയോഗിച്ച് വിൽപന നടത്താം. ഈ വിവരം ഓൺലൈൻ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു നൽകുമല്ലോ?',
 cap_en='Selling online within Kerala only? Small sellers below the threshold limit can use a PAN-based enrolment number on supported marketplaces. Send this to a friend who sells online.',
 cap_mg='Kerala-kkakathu mathram online sales ullavarkku GST compulsory ano? Limit ethunnathu vare PAN-based enrolment number upayogikkam. Online sales thudangan nilkkunna koottukarkku ithu ayachu kodukkoo.')

duo('gd238', 'service_pro', 'B', 'office', 'മറ്റ് സംസ്ഥാനത്തേക്ക് സർവീസ് നൽകാൻ\nGST വേണോ?', [('A', 'wide', 'രാഹുലേ, മറ്റ് സംസ്ഥാനത്തേക്ക് സർവീസ് നൽകാൻ ആദ്യമേ GST വേണമെന്നുണ്ടോ?'), ('V', 'V', 'നേഹ, സാധനങ്ങൾ വിൽക്കുന്നത് പോലെ സർവീസിനും അത് നിർബന്ധമാണോ?'), ('A', 'A', 'വർഷത്തിൽ 20 ലക്ഷം രൂപ വരെയുള്ള സർവീസുകൾക്ക് നിർബന്ധമില്ല.'), ('V', 'wide', 'സാധനങ്ങൾ അയക്കുന്നതുപോലെയല്ല സർവീസ് നൽകുന്നത്.')],
 '20 ലക്ഷം വരെ\nസർവീസിന് GST ഇളവ്', topics.CTAS['gst'][1], theme='crm',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലെ ക്ലയന്റുകൾക്ക് സർവീസ് നൽകുന്ന ഫ്രീലാൻസർമാരും ഏജൻസികളും അറിയാൻ. നിങ്ങളുടെ ആകെ ടേൺഓവർ 20 ലക്ഷം രൂപ കടക്കുന്നതുവരെ ഇന്റർസ്റ്റേറ്റ് സർവീസുകൾക്ക് GST രജിസ്ട്രേഷൻ നിർബന്ധമല്ല. നിങ്ങളുടെ ബിസിനസ് ടേൺഓവർ എത്രയാണ്?',
 cap_en='Providing services to clients outside Kerala? Inter-state services remain exempt from GST up to an aggregate turnover of Rs 20 lakh a year. Do you provide services outside your state?',
 cap_mg='Mattu samsthanangalilekku service nalkumbol GST edukkanamo? Turnover 20 lakh ethunnathu vare ithu nirbandhamalla. Ningalude doubt enthanu?')

duo('gd239', 'new_company', 'A', 'library', 'കച്ചവടമില്ലാത്ത മാസത്തിൽ\nGST റിട്ടേൺ കൊടുക്കണമോ?', [('A', 'wide', 'അനൂപേ, കച്ചവടമൊന്നുമില്ലാത്ത മാസത്തിലും GST റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, വിൽപന പൂജ്യമാണെങ്കിൽ റിട്ടേൺ സമർപ്പിക്കാതിരുന്നാൽ എന്താ?'), ('A', 'A', 'ഒരു രൂപയുടെ കച്ചവടമില്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ പ്രതിദിനം നിശ്ചിത തുക പിഴയായി വരും.')],
 'വിൽപനയില്ലെങ്കിലും ഫയൽ ചെയ്യണം\nനിൽ റിട്ടേൺ മുടക്കരുത്', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വ്യാപാരം നടക്കാത്ത മാസങ്ങളിൽ GST റിട്ടേൺ നൽകേണ്ടതില്ലെന്ന് കരുതരുത്. ഒരു വിൽപനയുമില്ലെങ്കിലും GSTR-3B നിൽ റിട്ടേൺ നൽകണം. ഫയൽ ചെയ്യാതിരുന്നാൽ ദിവസേന പിഴ ഈടാക്കുന്നതാണ്. റിട്ടേണുകൾ കൃത്യമായി സമർപ്പിക്കാറുണ്ടോ?',
 cap_en='Even if you have zero sales in a month, filing nil GST returns is mandatory. Late fees accumulate daily for non-filing. Are you filing your monthly nil returns on time?',
 cap_mg='Kachavadam illatha masathil GST return file cheyyenda aavashyamundo? Nil return mandatory aayi kodukkanam. Ningalude returns krithyamano?')

duo('gd240', 'nri_business', 'A', 'rooftop', 'GST നോട്ടീസ് വന്നാൽ\nമറുപടി നൽകാൻ സമയം എത്ര?', [('A', 'wide', 'ശ്യാമേ, അപേക്ഷയിൽ GST ഓഫീസറുടെ നോട്ടീസ് വന്നാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ആര്യേ, പോർട്ടൽ വഴി തിരുത്തലുകൾ വരുത്താൻ എത്ര ദിവസമുണ്ട്?'), ('A', 'A', 'ഫോം REG-04 വഴി ഏഴ് പ്രവൃത്തി ദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ അപേക്ഷ നിരസിക്കപ്പെടാൻ സാധ്യതയുണ്ട്.')],
 'നോട്ടീസ് വന്നാൽ മറുപടിക്ക്\n7 പ്രവൃത്തി ദിവസം', topics.CTAS['gst'][0], theme='new',
 cap_ml='GST അപേക്ഷയിൽ clarification ചോദിച്ച് ഓഫീസർ FORM GST REG-03 പോർട്ടലിൽ നോട്ടീസ് അയച്ചാൽ, 7 പ്രവൃത്തി ദിവസത്തിനകം FORM GST REG-04 വഴി മറുപടി നൽകണം. പാൻ, മൊബൈൽ നമ്പർ എന്നിവ ഈ ഘട്ടത്തിൽ മാറ്റാൻ കഴിയില്ല. ഇത്തരത്തിൽ നോട്ടീസ് ലഭിച്ചിട്ടുണ്ടോ?',
 cap_en='If a GST officer issues a notice in FORM GST REG-03 regarding your application, you must reply via FORM GST REG-04 within 7 working days. Have you received any query on your GST application?',
 cap_mg='GST application-il officer query chothichal 7 working days-nakam REG-04 vazhi marupadi nalkanam. Ningalkku aringenkilum notice vannitto?')

duo('gt241', 'trader', 'A', 'metro', '3 കാര്യം: GST എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'കിരണേ, കടയ്ക്കായി GST അപേക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ പറയാം.'), ('V', 'V', 'അഞ്ജലീ, വിലാസത്തിന്റെ തെളിവായി എന്തൊക്കെ രേഖകൾ നൽകാം?'), ('A', 'A', 'സ്വന്തം കെട്ടിടമെങ്കിൽ ബിൽ, വാടകയ്ക്കെങ്കിൽ വാടകക്കരാർ മതിയാകും.'), ('V', 'wide', 'കൂടാതെ റദ്ദാക്കിയ ചെക്കോ പാസ്ബുക്കോ ബാങ്ക് പ്രൂഫായി നൽകണം.')],
 'രേഖകൾ കൃത്യമായി നൽകുക\nGST അനായാസം സ്വന്തമാക്കുക', topics.CTAS['gst'][0], theme='tip',
 cap_ml='GST രജിസ്ട്രേഷനായി അപേക്ഷിക്കുമ്പോൾ ബാങ്ക് പ്രൂഫിനായി റദ്ദാക്കിയ ചെക്കോ പാസ്ബുക്കോ നൽകാം. സ്വന്തം കെട്ടിടമാണെങ്കിൽ ബിൽ ലൈറ്റ്/ടാക്സ് രസീതും വാടകക്കെട്ടിടമാണെങ്കിൽ വാടകക്കരാറും മതി. കൂടുതൽ വിവരങ്ങൾക്ക് വ്യക്തമായ ഗൈഡുകൾ പിന്തുടരൂ. സംശയങ്ങൾ എന്തെങ്കിലും ഉണ്ടോ?',
 cap_en='3 crucial documents for GST registration: correct address proof (electricity bill or registered rent agreement), cancelled cheque/passbook for bank proof, and PAN/Aadhaar details. Do you have all these documents ready?',
 cap_mg='GST edukkuvaan aavashyamaya 3 pradhana karyangal ivayaanu. Address proof, bank proof, PAN matrum Aadhaar. Ningalude doubts comment cheyyoo.')


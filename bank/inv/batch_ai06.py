# inv: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd084', 'family_money', 'A', 'home', 'അളിയൻ തന്ന പണം\nലാഭത്തിൽ നിന്ന് കൊടുക്കാം?', [('A', 'wide', 'അരുണേ, അളിയൻ അഞ്ച് ലക്ഷം തന്നു, ബിസിനസ് ലാഭമാകുമ്പോൾ തിരിച്ചു കൊടുത്താൽ പോരേ?'), ('V', 'V', 'സ്നേഹേ, ഇത് കടമല്ലെങ്കിൽ ഇൻവെസ്റ്റ്\u200cമെന്റ് ആണ്, കൃത്യമായി ഷെയർ നൽകണം.'), ('A', 'A', 'ബന്ധുക്കളുടെ പണമായാലും കമ്പനി പോർട്ടലിൽ കൃത്യമായി ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'സ്വന്തക്കാരുടെ പണത്തിനും നിയമം ഒന്നുതന്നെയാണ്.')],
 'സ്വന്തക്കാരുടെ പണത്തിനും\nനിയമം നിർബന്ധമാണ്', topics.CTAS['inv'][0], theme='crm',
 cap_ml='ബന്ധുക്കളിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ വാങ്ങുന്ന തുകയും നിക്ഷേപമായി കണക്കാക്കും. ഇതിന് കൃത്യമായ കരാറുകളും ഫയലിംഗുകളും ആവശ്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് ഡയറക്ട് മെസ്സേജ് ചെയ്യൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യുമല്ലോ?',
 cap_en='Money taken from friends or family is still an investment. Proper documentation and MCA filings are required just like any investment. Direct message us for details. What doubts do you have?',
 cap_mg='Bhandhukkalil ninno suhruthukkalil ninno vaangunna thukayum investment aayi kanakakkum. Idhinu krithyamaya kararukalum filingsum aavashyamaanu. Kooduthal vivarangal ariyaan DM cheyyoo. Ningalude samshayangal comment cheyyumallo?')

duo('vd086', 'angel', 'A', 'rooftop', 'എൻജൽ ടാക്സ് പേടി\nഇപ്പോഴും ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ സാമ്പത്തിക വർഷത്തിൽ ഇൻവെസ്റ്റ്\u200cമെന്റ് വന്നാൽ എൻജൽ ടാക്സ് അടയ്ക്കണമോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല, നടപ്പ് സാമ്പത്തിക വർഷം മുതൽ എൻജൽ ടാക്സ് പൂർണ്ണമായി ഒഴിവാക്കി.'), ('A', 'A', 'ഇനി ഇൻവെസ്റ്റർമാരിൽ നിന്ന് തുക വാങ്ങുമ്പോൾ ഈ നികുതി പേടിക്കേണ്ടതില്ല.'), ('V', 'wide', 'സ്റ്റാർട്ടപ്പുകൾക്ക് ഇത് വലിയ ആശ്വാസമാണ്.')],
 'എൻജൽ ടാക്സ്\nഇനി പേടിക്കേണ്ട', topics.CTAS['inv'][0], theme='new',
 cap_ml='നടപ്പ് സാമ്പത്തിക വർഷം മുതൽ എൻജൽ ടാക്സ് പൂർണ്ണമായും നിർത്തലാക്കി. നിക്ഷേപം സ്വീകരിക്കുന്ന സ്റ്റാർട്ടപ്പുകൾക്ക് ഇത് വലിയ ആശ്വാസമാണ്. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിലെ സംശയങ്ങൾ താഴെ കുറിക്കുമല്ലോ?',
 cap_en='Angel tax has been abolished for all investors from FY 2024-25. This provides great relief for startups raising funds. Do you have questions about raising investment?',
 cap_mg='Nadappu saambathika varsham muthal angel tax poornnamayum nirthalaakki. Nikshepam sweekarikkunna start-up kalkku idhu valiya aashwasamaanu. Ningalude start-up ile samshayangal thazhe kurikkumallo?')

duo('vd088', 'founder_raising', 'B', 'classroom', 'ടേം ഷീറ്റ് കഴിഞ്ഞാൽ\nഅടുത്ത ഘട്ടം എന്ത്?', [('A', 'wide', 'ആദർശേ, ഇൻവെസ്റ്റർ ടേം ഷീറ്റ് തന്നു, ഇനി അടുത്തതായി എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ആദ്യം SSA ഒപ്പിടണം, പിന്നീട് SHA തയ്യാറാക്കണം.'), ('A', 'A', 'ഈ കരാറുകളുടെ ക്രമം തെറ്റിയാൽ നിക്ഷേപ പ്രക്രിയ തടസ്സപ്പെടും.'), ('V', 'wide', 'നിക്ഷേപ രേഖകൾ കൃത്യമായ ക്രമത്തിൽ ചെയ്യുക.')],
 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['inv'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റ്\u200cമെന്റ് ലഭിക്കുമ്പോൾ ടേം ഷീറ്റിന് ശേഷം SSA, SHA എന്നിവ കൃത്യമായ ക്രമത്തിൽ പൂർത്തിയാക്കണം. ഈ വിവരങ്ങൾ അറിയാൻ സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='When raising investment, standard documentation follows the sequence of Term Sheet, SSA, and then SHA. Send this video to a friend who is starting a business.',
 cap_mg='Investment labhikkumbol term sheetinu shesham SSA, SHA enniva krithyamaya kramathil poorthiyakkanam. Ee vivarangal ariyaan startup thudangunna ningalude koottukaaranu idhu ayachukodukkoo.')

duo('vt089', 'family_money', 'B', 'gym', '3 കാര്യം:\nപ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റിൽ ചെയ്യേണ്ടത്', [('A', 'wide', 'ജസ്റ്റിനേ, പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റ് വഴി പണം വാങ്ങുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'റിയാ, പ്രത്യേക ബാങ്ക് അക്കൗണ്ടിൽ പണം വാങ്ങി 60 ദിവസത്തിനകം ഓഹരി നൽകണം.'), ('A', 'A', 'ഓഹരി നൽകിയ ശേഷം 15 ദിവസത്തിനുള്ളിൽ PAS-3 ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'PAS-3 ഫയൽ ചെയ്ത ശേഷമേ പണം ഉപയോഗിക്കാവൂ.')],
 'നിയമങ്ങൾ പാലിച്ച്\nഫണ്ട് ഉപയോഗിക്കൂ', topics.CTAS['inv'][0], theme='tip',
 cap_ml='പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റ് നടത്തുമ്പോൾ ഓഹരികൾ നൽകുന്നതിനും PAS-3 ഫയൽ ചെയ്യുന്നതിനും വ്യക്തമായ സമയപരിധിയുണ്ട്. PAS-3 ഫയൽ ചെയ്ത ശേഷമേ പണം ഉപയോഗിക്കാവൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യുമല്ലോ?',
 cap_en='During private placement, allot shares within 60 days and file PAS-3 within 15 days. Money cannot be used before filing PAS-3. What questions do you have about allotment?',
 cap_mg='Private placement nadathumbol oharikal nalkunnathinum PAS-3 file cheyyunnathinum vyakthamaya samayaparidhiyunde. PAS-3 file cheytha sheshame panam உபayogikkaavoo. Ningalude samshayangal comment cheyyumallo?')

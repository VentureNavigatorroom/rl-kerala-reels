# sui: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud095', 'grant_seeker', 'A', 'office', 'DPIIT കിട്ടിയാൽ \nടാക്സ് ഒഴിവാകുമോ?', [('A', 'wide', 'രാഹുലേ, DPIIT കിട്ടിയ സ്ഥിതിക്ക് ഇനി ഇൻകം ടാക്സ് കൊടുക്കേണ്ടല്ലേ?'), ('V', 'V', 'നേഹ, സർട്ടിഫിക്കറ്റ് വന്നാൽ തനിയെ ടാക്സ് ഫ്രീ ആകുമോ?'), ('A', 'A', 'ടാക്സ് ഇളവിന് പ്രത്യേകം അപേക്ഷ കൊടുക്കണം.'), ('V', 'wide', 'ബോർഡ് അംഗീകാരം ലഭിച്ചാൽ മാത്രമേ ഇളവ് കിട്ടൂ.')],
 'ടാക്സ് ഇളവ് \nഓട്ടോമാറ്റിക് അല്ല', topics.CTAS['sui'][1], theme='crm',
 cap_ml='DPIIT അംഗീകാരം കിട്ടിയാൽ തനിയെ ടാക്സ് ഹൗസ് ഇളവ് ലഭിക്കില്ല. ഇതിനായി ഇൻറർ മിനിസ്റ്റീരിയൽ ബോർഡിന് പ്രത്യേകം അപേക്ഷ നൽകേണ്ടതുണ്ട്. നിങ്ങളുടെ കമ്പനിക്ക് ടാക്സ് ഇളവ് ലഭിച്ചിട്ടുണ്ടോ?',
 cap_en='DPIIT recognition does not automatically grant a tax holiday. A separate application to the Inter-Ministerial Board is required. Has your startup applied for tax exemption?',
 cap_mg='DPIIT recognition kittiyall thaniye tax holiday kittilla. Ithinaayi prathyekam application nalkanam. Ningalute startup tax exemption-nu apply cheythitto?')

duo('ud096', 'tech_founder', 'B', 'rooftop', 'പേറ്റന്റ് എടുക്കാൻ \nഒരു വൻ ആനുകൂല്യം!', [('A', 'wide', 'ശ്യാമേ, സോഫ്റ്റ്\u200cവെയറിന് പേറ്റന്റ് ഫയൽ ചെയ്യാൻ ഒരുങ്ങുകയാണ്.'), ('V', 'V', 'ആര്യേ, DPIIT അംഗീകാരം കമ്പനിക്ക് ഉണ്ടോ?'), ('A', 'A', 'DPIIT ഉള്ളവർക്ക് പേറ്റന്റ് ഫയലിംഗിൽ എൺപത് ശതമാനം ഇളവുണ്ട്.'), ('V', 'wide', 'ട്രേഡ്മാർക്കിന് അൻപത് ശതമാനം ഇളവും കിട്ടും.')],
 'പേറ്റന്റ് ഇളവ് \nDPIIT വഴി ലഭിക്കും', topics.CTAS['sui'][0], theme='new',
 cap_ml='DPIIT അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് പേറ്റന്റ്, ട്രേഡ്മാർക്ക് ഫയലിംഗുകളിൽ വലിയ ഇളവുകൾ ലഭ്യമാണ്. കൂടാതെ വേഗത്തിൽ പരിശോധനയും നടക്കും. നിങ്ങൾ പേറ്റന്റ് അപേക്ഷിക്കാൻ പദ്ധതിയിടുന്നുണ്ടോ?',
 cap_en='DPIIT recognized startups get major rebates on patent and trademark filings, along with faster examination. Are you planning to apply for IP rights?',
 cap_mg='DPIIT recognition ullavarkku patent trademark filing-il nalla ilavukal labhikkum. Ningal IP rights-nu apply cheyyaan uddheshikkunundo?')

duo('ud097', 'traditional_innovator', 'A', 'home', 'ടേൺഓവർ കൂടിയാൽ \nDPIIT പൂട്ടുമോ?', [('A', 'wide', 'അരുണേ, ഇത്തവണ ബിസിനസ് വലിയ വളർച്ചയിലായിരുന്നു.'), ('V', 'V', 'സ്നേഹേ, നൂറ് കോടി ടേൺഓവർ കഴിഞ്ഞാൽ അയോഗ്യതയാകുമോ?'), ('A', 'A', 'ഇപ്പോൾ ഇരുന്നൂറ് കോടി വരെ ടേൺഓവർ ആകാം.'), ('V', 'wide', 'ഡീപ് ടെക് കമ്പനികൾക്ക് മൂന്നൂറ് കോടി വരെയാണ് പരിധി.')],
 'ഉയർന്ന ടേൺഓവർ \nപരിധി ലഭ്യമാണ്', topics.CTAS['sui'][1], theme='crm',
 cap_ml='DPIIT സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തിനുള്ള വർഷിക ടേൺഓവർ പരിധി ഇരുന്നൂറ് കോടി വരെയായി ഉയർത്തിയിട്ടുണ്ട്. ഡീപ് ടെക് കമ്പനികൾക്ക് ഇത് മൂന്നൂറ് കോടിയാണ്. നിങ്ങളുടെ കമ്പനിയുടെ ടേൺഓവർ പരിധിക്കുള്ളിലാണോ?',
 cap_en='The turnover threshold for DPIIT recognition is up to 200 crore, and up to 300 crore for Deep Tech startups. Is your company within this turnover limit?',
 cap_mg='DPIIT recognition-u ullha turnover limit ippol 200 crore vare aanu. Ningalute company ee limit-inu ullilaano?')

duo('ud098', 'investor_ready', 'B', 'metro', 'അഞ്ചു വർഷമായ കമ്പനിക്ക് \nDPIIT കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, കമ്പനി തുടങ്ങി അഞ്ചു വർഷം കഴിഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, ഇനി DPIIT സർട്ടിഫിക്കറ്റ് കിട്ടില്ലേ?'), ('A', 'A', 'പത്ത് വർഷം വരെ പഴക്കമുള്ള കമ്പനികൾക്ക് അപേക്ഷിക്കാം.'), ('V', 'wide', 'ഡീപ് ടെക് ആണെങ്കിൽ ഇരുപത് വർഷം വരെ സമയമുണ്ട്.')],
 'പത്ത് വർഷം വരെ \nDPIIT അപേക്ഷിക്കാം', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കമ്പനി രജിസ്റ്റർ ചെയ്ത് പത്ത് വർഷം വരെ DPIIT അംഗീകാരത്തിനായി അപേക്ഷിക്കാവുന്നതാണ്. ഡീപ് ടെക് കമ്പനികൾക്ക് ഇരുപത് വർഷം വരെ സമയമുണ്ട്. നിങ്ങളുടെ കമ്പനി രജിസ്റ്റർ ചെയ്തിട്ട് എത്ര വർഷമായി?',
 cap_en='Companies up to 10 years old can apply for DPIIT startup recognition, while Deep Tech companies get up to 20 years. How old is your registered company?',
 cap_mg='Company register cheythu 10 varsham vare DPIIT recognition-u apply cheyyaam. Ningalute company thudangeittu ethra varsham aayi?')

duo('ud099', 'grant_seeker', 'B', 'beach', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന കൂട്ടുകാരന് \nഒരു പ്രധാന വിവരം!', [('A', 'wide', 'നിഖിലേ, സുഹൃത്ത് പുതിയ സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ പോകുന്നു.'), ('V', 'V', 'ദിവ്യേ, DPIIT രജിസ്ട്രേഷൻ ചെയ്താൽ എന്താണ് ലാഭം?'), ('A', 'A', 'ലേബർ എൻവയോൺമെന്റ് നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്തൽ നടത്താം.'), ('V', 'wide', 'ടെൻഡറുകളിലും ഗവൺമെന്റ് സ്കീമുകളിലും പ്രത്യേക പരിഗണന കിട്ടും.')],
 'പുതിയ സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന \nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['sui'][1], theme='new',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ചാൽ വിവിധ സർക്കാർ സ്കീമുകളിലും ടെൻഡറുകളിലും മുൻഗണന ലഭിക്കും. തൊഴിൽ പരിസ്ഥിതി നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്തലും സാധ്യമാണ്. ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='DPIIT recognition brings self-certification under laws and tender relaxations for startups. Send this reel to your founder friend who is starting up.',
 cap_mg='DPIIT recognition labhichaal self-certification-um government schemes-il priority-yum kittum. Business thudangunna ningalute koottukaaranu ee video ayachu kodukkoo.')

duo('ut100', 'student_founder', 'A', 'library', '3 കാര്യം: \nDPIIT അപേക്ഷിക്കും മുൻപ്!', [('A', 'wide', 'അനൂപേ, DPIIT കിട്ടാൻ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, കമ്പനി രജിസ്ട്രേഷനും ടേൺഓവറും മാത്രം മതിയോ?'), ('A', 'A', 'ഉൽപ്പന്നത്തിൽ ഇന്നൊവേഷനോ സ്കേലബിളിറ്റിയോ വേണം.'), ('V', 'wide', 'ശരിയായ രേഖകൾ കൃത്യമായി പോർട്ടലിൽ അപ്\u200cലോഡ് ചെയ്യണം.')],
 'ഇന്നൊവേഷൻ വേണം \nDPIIT അംഗീകാരത്തിന്', topics.CTAS['sui'][0], theme='tip',
 cap_ml='DPIIT അംഗീകാരം നേടാൻ വെറുമൊരു കമ്പനി രജിസ്ട്രേഷൻ മാത്രം പോരാ, ബിസിനസിൽ ഇന്നൊവേഷനോ അല്ലെങ്കിൽ വളർച്ചാ സാധ്യതയോ തെളിയിക്കേണ്ടതുണ്ട്. നിങ്ങളുടെ ബിസിനസിൽ ഇന്നൊവേഷൻ ഉണ്ടോ?',
 cap_en='To get DPIIT recognition, your business must show innovation or scalability beyond just company registration. Does your product have an innovative model?',
 cap_mg='DPIIT recognition kittaan company registration maathram pora, business-il innovation venam. Ningalute business-il innovation undo?')

# gst: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd330', 'service_pro', 'B', 'rooftop', 'മറ്റ് സംസ്ഥാനത്തെ ക്ലയന്റ്\nGST എടുക്കണോ?', [('A', 'wide', 'ശ്യാമേ, ബെംഗളൂരുവിലെ കമ്പനിക്ക് സർവീസ് നൽകാൻ GST എടുക്കണോ?'), ('V', 'V', 'ആര്യേ, നിങ്ങളുടെ വർഷത്തെ വരുമാനം 20 ലക്ഷം കഴിഞ്ഞോ?'), ('A', 'A', 'ഇല്ല, ബിസിനസ് തുടങ്ങിയിട്ടല്ലേയുള്ളൂ.'), ('V', 'wide', 'എങ്കിൽ സർവീസ് ചെയ്യുന്നവർക്ക് പരിധി വരെ GST വേണ്ട.')],
 'സർവീസുകൾക്ക്\nപരിധി വരെ ഇളവുണ്ട്', topics.CTAS['gst'][1], theme='faq',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സർവീസ് നൽകുന്നവർക്ക് 20 ലക്ഷം രൂപ വരെ GST രജിസ്ട്രേഷൻ നിർബന്ധമില്ല. സാധനങ്ങൾ വിൽക്കുന്നവർക്കുള്ള നിയമമല്ല സർവീസ് നൽകുന്നവർക്കുള്ളത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Service providers can provide inter-state services without GST registration up to a turnover of 20 lakh rupees. The rules for services differ from those for goods. What is your doubt? Comment below and we will make a reel for good questions.',
 cap_mg='Matte samsthanangalilekk service nalkunnavarkku 20 lakh roopa vare GST registration nirbandhamilla. Sadhanangal vilkkunnavarkkulla niyamamalla ithu. Ningalkku ithil enthu samshayamannu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('gd332', 'trader', 'A', 'beach', 'കച്ചവടം ഇല്ലാത്ത മാസം\nറിട്ടേൺ നൽകണോ?', [('A', 'wide', 'നിഖിലേ, ഈ മാസം കച്ചവടം ഒന്നും നടന്നില്ല, റിട്ടേൺ ഒഴിവാക്കാമോ?'), ('V', 'V', 'ദിവ്യേ, ഇല്ല, കച്ചവടം ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നൽകണം.'), ('A', 'A', 'വൈകിയാൽ ഓരോ ദിവസവും പിഴ അടയ്ക്കേണ്ടി വരും.'), ('V', 'wide', 'രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ കൃത്യമായി ഫയൽ ചെയ്യുക.')],
 'നിൽ റിട്ടേൺ\nമറക്കാതെ ചെയ്യുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='GST രജിസ്ട്രേഷൻ ഉള്ളവർ കച്ചവടം ഇല്ലാത്ത മാസങ്ങളിലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം. വൈകിയാൽ ഓരോ ദിവസവും ലേറ്റ് ഫീ നൽകേണ്ടി വരും. റിട്ടേൺ ഫയലിംഗിൽ നിങ്ങൾ തെറ്റുകൾ വരുത്താറുണ്ടോ?',
 cap_en='Even if there are no sales, GST registered persons must file nil returns. Delay will lead to daily late fees. Do you make mistakes in your return filing?',
 cap_mg='GST registration ullavar kachavadam illatha masangalum nil return file cheyyanam. Vaikiyal late fee adakkendi varum. Return filingil ningal thettukal varutharundo?')

duo('gd333', 'nri_business', 'B', 'classroom', 'കട പൂട്ടി ദുബായിലേക്ക്\nGST എന്ത് ചെയ്യും?', [('A', 'wide', 'ആദർശേ, നാട്ടിലെ കട പൂട്ടി, ഇനി GST ക്യാൻസൽ ചെയ്യണം.'), ('V', 'V', 'നിമ്മീ, ബാധ്യതകൾ എല്ലാം തീർത്ത് റിട്ടേൺ ഫയൽ ചെയ്തോ?'), ('A', 'A', 'അതെല്ലാം റെഡിയാണ്, ഇനി ഓൺലൈനായി അപേക്ഷിക്കാം.'), ('V', 'wide', 'പഴയ ബാധ്യതകൾ ഇല്ലെങ്കിൽ ഇത് വേഗത്തിൽ നടക്കും.')],
 'ഗൾഫിലേക്ക് പോകുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['gst'][0], theme='new',
 cap_ml='ബിസിനസ് നിർത്തുമ്പോൾ GST രജിസ്ട്രേഷൻ കൃത്യമായി ക്യാൻസൽ ചെയ്യണം. ബാധ്യതകൾ തീർത്ത് ഓൺലൈനായി അപേക്ഷിച്ചാൽ ഇപ്പോൾ നടപടികൾ വേഗത്തിലാണ്. ബിസിനസ് നിർത്തി വിദേശത്തേക്ക് പോകുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When closing a business, ensure you cancel your GST registration properly. If all liabilities are cleared, the process is now faster online. Send this to someone moving abroad after closing their business.',
 cap_mg='Business nirthumpol GST registration krithyamayi cancel cheyyanam. Badhyathakal theerthu onlineayi apekshichal nadapadikal vegathil nadakkum. Business nirthi videshethekku pokunnavarkku ithu ayachu kodukku.')

duo('gd334', 'new_company', 'B', 'library', 'ജി.എസ്.ടി എടുക്കാൻ\nഎത്ര ദിവസമെടുക്കും?', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനിക്ക് GST കിട്ടാൻ ഒരുപാട് വൈകുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, റിസ്ക് കുറഞ്ഞ അപേക്ഷകൾ ഇപ്പോൾ 3 ദിവസത്തിൽ ലഭിക്കും.'), ('A', 'A', 'ഓഫീസർ നേരിട്ട് പരിശോധനയ്ക്ക് വന്നാലോ?'), ('V', 'wide', 'സ്ഥലം പരിശോധിക്കണമെങ്കിൽ 30 ദിവസം വരെ എടുത്തേക്കാം.')],
 'രേഖകൾ കൃത്യമെങ്കിൽ\nവേഗത്തിൽ ലഭിക്കും', topics.CTAS['gst'][0], theme='faq',
 cap_ml='GST രജിസ്ട്രേഷൻ ഇപ്പോൾ 3 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ ഓട്ടോമാറ്റിക് ആയി ലഭിക്കാൻ സൗകര്യമുണ്ട്. എന്നാൽ കൃത്യമായ പരിശോധന ആവശ്യമുണ്ടെങ്കിൽ സമയം നീളാം. നിങ്ങളുടെ അപേക്ഷ എത്ര ദിവസം കൊണ്ട് അപ്രൂവ് ആയി?',
 cap_en='GST registration can now be auto-approved within 3 working days for low-risk applicants. However, it can take up to 30 days if physical verification is needed. How many days did your application take for approval?',
 cap_mg='GST registration ippol 3 working daysinnullil automatic ayi labhikkan saukaryamundu. Ennal physical verification avashyamundenkil samayam neelam. Ningalude apeksha ethra divasam kondu approve ayi?')

desk('gk009', 'online_seller', 'A', 'ആമസോണിൽ വിറ്റാൽ\nആദ്യ സെയിൽസിൽ ജി.എസ്.ടി വേണോ?', [('W', 'wide', 'സത്യം പറ, ആമസോണിൽ ആദ്യമായി സാധനം വിറ്റു. ഞാൻ ഉടൻ ജി.എസ്.ടി എടുത്തേ തീരൂ എന്ന് പറയാൻ പറ്റുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ തന്നെ കാര്യം അറിയണം.'), ('W', 'close', 'കേരളത്തിനകത്ത് മാത്രമാണ് വിൽപന എങ്കിലോ?'), ('K', 'panel:docs', 'കിരൺ കേരളത്തിനകത്ത് മാത്രം വിൽക്കുന്ന ചെറിയ വിൽപ്പനക്കാരൻ ആയതിനാൽ പാൻ നമ്പർ മാത്രം മതിയാകും.'), ('K', 'panel:tick', 'മാർക്കറ്റ്\u200cപ്ലേസ് അത് സപ്പോർട്ട് ചെയ്യണം എന്ന് മാത്രം.'), ('W', 'think:calendar', 'പുറത്തേക്ക് വിൽക്കുമ്പോൾ എന്താകും അവസ്ഥ?'), ('K', 'panel:warning', 'ഇന്റർസ്റ്റേറ്റ് സപ്ലൈ ആണെങ്കിൽ ടേൺഓവർ നോക്കാതെ ജി.എസ്.ടി നിർബന്ധമാണ്.'), ('K', 'panel:bank', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞു മാത്രം മുന്നോട്ട് പോവുക.'), ('W', 'gag:shake', 'എല്ലാം തലകീഴായി മറിയുന്നു!'), ('K', 'react:laugh', 'ആശങ്ക വേണ്ട, നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.'), ('W', 'close', 'ശരി, ഇനി തെറ്റ് വരുത്താതെ നോക്കാം.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nബിസിനസ് ചെയ്യാം', topics.CTAS['gst'][0], example='കിരൺ', theme='faq', opener='laptop',
 cap_ml='ആമസോൺ വഴി വിൽക്കുമ്പോൾ ജി.എസ്.ടി ആവശ്യമാണോ എന്ന് നോക്കാം. കേരളത്തിനകത്ത് മാത്രമാണെങ്കിൽ പാൻ എൻറോൾമെന്റ് മതിയാകും.',
 cap_en='Check if GST is required when selling through online marketplaces. PAN-based enrolment works for intra-state sales.',
 cap_mg='online seller gst rules kerala')

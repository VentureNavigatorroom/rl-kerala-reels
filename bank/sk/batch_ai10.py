# sk: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md104', 'idea_stage', 'B', 'rooftop', 'ഐഡിയ മാത്രം മതിയോ?\nKSUM ഗ്രാന്റ് കിട്ടാൻ\nഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ശ്യാമേ, കമ്പനി തുടങ്ങുന്നതിന് മുൻപ് ഐഡിയ ഗ്രാന്റിന് അപേക്ഷിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആര്യേ, പറ്റും, പക്ഷേ പണം അക്കൗണ്ടിൽ വരണമെങ്കിൽ ഒരു കണ്ടീഷൻ ഉണ്ട്.'), ('A', 'A', 'അതെന്താണ്? സെലക്ഷൻ കിട്ടിയാൽ പോരേ?'), ('V', 'wide', 'പോരാ, പണം റിലീസ് ചെയ്യുന്നതിന് മുൻപ് കമ്പനി രജിസ്റ്റർ ചെയ്ത് യുണീക്ക് ഐഡി എടുക്കണം.')],
 'ഐഡിയക്ക് മുൻപേ\nരജിസ്\u200cട്രേഷൻ പ്ലാൻ ചെയ്യൂ', topics.CTAS['sk'][1], theme='new',
 cap_ml='ഐഡിയ ഗ്രാന്റിന് അപേക്ഷിക്കാൻ കമ്പനി നിർബന്ധമില്ല. പക്ഷേ സെലക്ഷന് ശേഷം പണം ലഭിക്കാൻ കമ്പനി രജിസ്\u200cട്രേഷനും KSUM യുണീക്ക് ഐഡിയും വേണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='You can apply for an idea grant before incorporating. However, the company registration and KSUM Unique ID are mandatory before the funds are released. Want to know more?',
 cap_mg='Idea grant-inu apekshikkan company nirbandhamilla. Pakshe cash kittan company registration-um KSUM Unique ID-yum venam. Ithine kurichu kooduthal ariyanamo?')

duo('md105', 'kerala_registered', 'A', 'office', 'ബാംഗ്ലൂർ രജിസ്\u200cട്രേഷൻ ആണോ?\nകേരളത്തിലെ ഗ്രാന്റ്\nകിട്ടാൻ വഴിയിതാ', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സ്റ്റാർട്ടപ്പ് ബാംഗ്ലൂരിൽ രജിസ്റ്റർ ചെയ്താൽ KSUM ഗ്രാന്റ് കിട്ടുമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, കേരളത്തിൽ രജിസ്റ്റർ ചെയ്ത സ്റ്റാർട്ടപ്പുകൾക്ക് മാത്രമാണ് ഈ ആനുകൂല്യം.'), ('A', 'A', 'അപ്പോൾ DPIIT സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിലും കാര്യമില്ലേ?'), ('V', 'wide', 'കേരളത്തിലെ അഡ്രസ്സിൽ രജിസ്റ്റർ ചെയ്ത് MCA പോർട്ടലിൽ ആക്ടീവ് സ്റ്റാറ്റസ് വേണം.')],
 'കേരളത്തിൽ രജിസ്റ്റർ ചെയ്യൂ\nഗ്രാന്റുകൾ സ്വന്തമാക്കൂ', topics.CTAS['sk'][0], theme='faq',
 cap_ml='KSUM ഗ്രാന്റുകൾക്കും ഇൻക്യുബേഷനും അപേക്ഷിക്കണമെങ്കിൽ സ്റ്റാർട്ടപ്പ് കേരളത്തിൽ തന്നെ രജിസ്റ്റർ ചെയ്യണം. ഒപ്പം MCA പോർട്ടലിൽ കമ്പനി ആക്ടീവ് ആയിരിക്കുകയും വേണം. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en="To apply for KSUM grants, your startup must be registered in Kerala. It should also maintain an 'Active' status on the MCA portal. Ask your doubts below.",
 cap_mg='KSUM grant kittan startup Kerala-yil thanne register cheyyanam. Oppam MCA portal-il active status-um venam. Ningalude samshayam chothikku.')

duo('md106', 'returnee', 'B', 'beach', 'ഗൾഫിൽ നിന്ന് വന്ന്\nബിസിനസ് തുടങ്ങുന്നവർ\nഇതറിയാതെ പോകരുത്', [('A', 'wide', 'നിഖിലേ, നാട്ടിൽ സ്റ്റാർട്ടപ്പ് തുടങ്ങുമ്പോൾ KSUM സീഡ് ഫണ്ട് ഗ്രാന്റ് പോലെ കിട്ടുമോ?'), ('V', 'V', 'ദിവ്യേ, സീഡ് ഫണ്ട് ഒരു ഗ്രാന്റ് അല്ല, അത് തിരിച്ചടയ്ക്കേണ്ട ലോൺ ആണ്.'), ('A', 'A', 'അയ്യോ, ഞാൻ വിചാരിച്ചത് തിരിച്ചു കൊടുക്കേണ്ടാത്ത പണം ആണെന്നാണ്.'), ('V', 'wide', 'ഗ്രാന്റുകൾ പലതുണ്ട്, പക്ഷേ സീഡ് ഫണ്ട് സോഫ്റ്റ് ലോൺ ആണെന്ന് ഓർക്കണം.')],
 'ലോണും ഗ്രാന്റും\nമാറിപ്പോകരുത്', topics.CTAS['sk'][0], theme='crm',
 cap_ml='KSUM സീഡ് ഫണ്ട് എന്നത് ഒരു ഗ്രാന്റ് അല്ല, മറിച്ച് കുറഞ്ഞ പലിശയ്ക്കുള്ള ലോൺ ആണ്. തിരിച്ചടയ്ക്കേണ്ടാത്ത ഗ്രാന്റുകൾക്കായി മറ്റ് സ്കീമുകൾ പരിശോധിക്കണം. ഈ വിവരം ഉപകാരപ്പെട്ടോ?',
 cap_en='KSUM Seed Fund is a soft loan, not a grant. You need to repay it. Check other KSUM schemes if you are looking for non-repayable grants. Was this helpful?',
 cap_mg='KSUM Seed Fund oru grant alla, loan aanu. Thirichu kodukkendaatha grant-ukalkkayi matta scheme-ukal nokkanam. Ee vivaram upakarappetto?')

duo('md107', 'women_founder', 'B', 'home', 'ഗ്രാന്റ് കിട്ടി\nപക്ഷേ പകുതി പണം\nഎവിടെപ്പോയി?', [('A', 'wide', 'അരുണേ, ഗ്രാന്റ് പാസ്സായിട്ടും പകുതി തുക മാത്രമാണല്ലോ അക്കൗണ്ടിൽ വന്നത്?'), ('V', 'V', 'സ്നേഹേ, അത് ഗ്രാന്റുകൾ പല ഘട്ടങ്ങളിലായാണ് നൽകുന്നത്, അതിനെ ട്രാൻഷസ് എന്ന് പറയും.'), ('A', 'A', 'ബാക്കി പണം എപ്പോൾ കിട്ടും?'), ('V', 'wide', 'ആദ്യ ഗണ്ണിന്റെ റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും നൽകിയാൽ ബാക്കി കിട്ടും.')],
 'റിപ്പോർട്ട് നൽകൂ\nബാക്കി പണം വാങ്ങൂ', topics.CTAS['sk'][1], theme='new',
 cap_ml='KSUM ഇന്നൊവേഷൻ ഗ്രാന്റുകൾ പല ഘട്ടങ്ങളിലായാണ് ലഭിക്കുക. ഓരോ ഘട്ടത്തിന് ശേഷവും റിപ്പോർട്ടും സർട്ടിഫിക്കറ്റും സമർപ്പിക്കേണ്ടതുണ്ട്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='KSUM Innovation grants are paid in tranches. You need to submit an interim report and utilization certificate to receive the next installment. Want to know more?',
 cap_mg='KSUM Innovation grant-ukal pala ghattangalayi aanu kittuka. Oro ghattathinu sheshavum report-um certificate-um nalkanam. Ithine kurichu kooduthal ariyanamo?')

duo('md108', 'campus', 'B', 'classroom', 'ഫൗണ്ടർ സാലറി\nഗ്രാന്റിൽ നിന്ന്\nഎടുക്കാൻ പറ്റുമോ?', [('A', 'wide', 'ആദർശേ, ഗ്രാന്റ് കിട്ടിയാൽ അത് വെച്ച് എനിക്ക് ശമ്പളം എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, ഗ്രാന്റ് പണം ഉപയോഗിച്ച് ഫൗണ്ടർമാർക്ക് ശമ്പളം നൽകാൻ പാടില്ല.'), ('A', 'A', 'പിന്നെ ഓഫീസ് വാടക കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'വാടകയ്ക്കും ശമ്പളത്തിനും ഗ്രാന്റ് ഉപയോഗിക്കാൻ കഴിയില്ല, അത് പ്രൊജക്റ്റിന് മാത്രമാണ്.')],
 'ബിസിനസ് ചിലവുകൾക്ക്\nമാത്രം ഗ്രാന്റ്', topics.CTAS['sk'][0], theme='faq',
 cap_ml='KSUM ഗ്രാന്റ് തുക ഫൗണ്ടർമാരുടെ ശമ്പളത്തിനോ ഓഫീസ് വാടകയ്ക്കോ ഉപയോഗിക്കാൻ പാടില്ല. ഇത് പ്രൊജക്റ്റുമായി ബന്ധപ്പെട്ട കാര്യങ്ങൾക്ക് മാത്രമേ ഉപയോഗിക്കാവൂ. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='KSUM grant funds cannot be used for founder salaries or office rent. The money is strictly for project-related expenses. Comment your doubts.',
 cap_mg='KSUM grant thoka founders-nte salary-kko vaadaka-ykko upayogikkan paadilla. Ithu project karyangal-kku mathrame upayogikkavu. Samshayangal comment cheyyu.')

duo('md109', 'kerala_registered', 'B', 'metro', 'മൊത്തം പണവും\nസർക്കാർ തരുമോ?\nഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'കിരണേ, നമ്മുടെ പ്രൊജക്റ്റിന് വേണ്ട മുഴുവൻ പണവും ഗ്രാന്റായി കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, ഫൗണ്ടർ സ്വന്തം കയ്യിൽ നിന്ന് കുറച്ച് പണം മുടക്കണം, അതിനെ മാർജിൻ മണി എന്ന് പറയും.'), ('A', 'A', 'എത്ര ശതമാനം നമ്മൾ ഇടേണ്ടി വരും?'), ('V', 'wide', 'ഐഡിയ ഗ്രാന്റിന് പത്ത് ശതമാനം മുതൽ സ്കെയിൽ അപ്പിന് അമ്പത് ശതമാനം വരെ നൽകണം.')],
 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['sk'][1], theme='crm',
 cap_ml='KSUM ഗ്രാന്റുകൾക്ക് ഫൗണ്ടറുടെ ഭാഗത്തുനിന്ന് മാർജിൻ മണി ആവശ്യമാണ്. ഇത് ഓരോ ഗ്രാന്റിനും വ്യത്യസ്തമായിരിക്കും. നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="KSUM grants require a founder's margin money contribution, ranging from 10% to 50% depending on the scheme. Send this to a friend starting a business back home.",
 cap_mg='KSUM grant-ukalkku founder-nte bhagathu ninnu margin money avashyam aanu. Ithu oro scheme-inum vyathyasappettirikkum. Naattil business thudangunna koottukaaranu ithu ayachu kodukkoo.')

duo('mt110', 'idea_stage', 'B', 'library', '3 കാര്യം:\nKSUM പോർട്ടലിൽ\nരജിസ്റ്റർ ചെയ്യാൻ', [('A', 'wide', 'അനൂപേ, KSUM പോർട്ടലിൽ ആദ്യം എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യം ഒരു അക്കൗണ്ട് എടുത്ത് സ്റ്റാർട്ടപ്പ് വിവരങ്ങൾ നൽകണം.'), ('A', 'A', 'അതിന് ശേഷം യുണീക്ക് ഐഡി കിട്ടുമോ?'), ('V', 'wide', 'അതെ, ഐഡി കിട്ടിയാൽ മാത്രമേ ഗ്രാന്റുകൾക്കും ഇൻക്യുബേഷനും അപേക്ഷിക്കാൻ കഴിയൂ.')],
 'യുണീക്ക് ഐഡി\nആദ്യം നേടൂ', topics.CTAS['sk'][0], theme='tip',
 cap_ml='KSUM സ്കീമുകളുടെ ഭാഗമാകാൻ ആദ്യം സ്റ്റാർട്ടപ്പ് പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്ത് യുണീക്ക് ഐഡി സ്വന്തമാക്കണം. ഇതിനുള്ള സ്റ്റെപ്പുകൾ അറിയണമെന്നുണ്ടോ?',
 cap_en='To access KSUM schemes, you must first register on the startup portal and obtain a Unique ID. Do you want to know the steps for registration?',
 cap_mg='KSUM scheme-ukalude bhagamakan aadyam startup portal-il register cheythu Unique ID swanthamakkanam. Ithinu vendi enthu cheyyanam ennariyamo?')

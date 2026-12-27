# sui: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud256', 'student_founder', 'B', 'classroom', 'ഇൻഡിവിജ്വൽ പേരിൽ DPIIT കിട്ടുമോ?', [('A', 'wide', 'ആദർശേ, പ്രൊജക്റ്റ് തുടങ്ങിയ ആൾക്ക് DPIIT കിട്ടുമോ?'), ('V', 'V', 'നിമ്മീ, ഏത് തരം ബിസിനസ് ആണ് രജിസ്റ്റർ ചെയ്തത്?'), ('A', 'A', 'സോളോ രജിസ്ട്രേഷനിൽ DPIIT കിട്ടില്ല.'), ('V', 'wide', 'പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP വേണം.')],
 'കമ്പനി രീതി ആദ്യം\nകൃത്യമായി തെരഞ്ഞെടുക്കൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='വ്യക്തിഗതമായി ചെയ്യുന്ന ബിസിനസിന് DPIIT രജിസ്ട്രേഷൻ ലഭിക്കില്ല. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി അല്ലെങ്കിൽ LLP പോലെയുള്ള ഘടനകൾ ഇതിന് ആവശ്യമാണ്. ശരിയായ രീതി തുടക്കത്തിലേ തിരഞ്ഞെടുക്കുക. നിങ്ങൾക്ക് ബിസിനസ് രജിസ്ട്രേഷനെ കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='Individual proprietorships cannot get DPIIT startup recognition. You need a Registered Partnership, LLP, or Private Limited entity. Choose the right legal structure early. Do you have doubts about choosing your business entity?',
 cap_mg='Individual peyril DPIIT kittumo? Solo businessinu DPIIT kittilla. Private Limited allenkil LLP venam. Ningalkku business registration directional doubt undo?')

duo('ud257', 'tech_founder', 'B', 'office', 'DPIIT കിട്ടിയാൽ ടാക്സ് ഒഴിവ് തനിയെ\nലഭിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, DPIIT കിട്ടി, ഇനി ടാക്സ് അടക്കേണ്ടല്ലോ?'), ('V', 'V', 'നേഹ, അത് തനിയെ കിട്ടുന്ന ആനുകൂല്യമല്ല.'), ('A', 'A', 'ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡ് അനുമതി വേണം.'), ('V', 'wide', 'രണ്ടും രണ്ട് വേറെ അപേക്ഷകൾ ആണ്.')],
 'DPIIT രജിസ്ട്രേഷനും\nടാക്സ് ഒഴിവാക്കലും വേറെയാണ്', topics.CTAS['sui'][1], theme='faq',
 cap_ml='DPIIT രജിസ്ട്രേഷൻ ലഭിച്ചതുകൊണ്ട് മാത്രം ടാക്സ് ഹൗസ് ബോണസ് തനിയെ ലഭിക്കില്ല. അതിനായി പ്രത്യേക അപേക്ഷ നൽകി അനുമതി വാങ്ങേണ്ടതുണ്ട്. നിങ്ങളുടെ കമ്പനിക്ക് ആദായനികുതി ഇളവ് ആവശ്യമുണ്ടോ? എന്താണ് നിങ്ങളുടെ സംശയം?',
 cap_en='Getting DPIIT recognition does not automatically grant a tax holiday. Section 140 tax exemption requires a separate application to the Inter-Ministerial Board. Are you planning to apply for startup tax benefits?',
 cap_mg='DPIIT kittiyal tax holiday thaniye kittumo? Illa, ithinayi prathyekam aapeksa nalkanam. Tax exemption kurichu ningalkku enthanu samshayam?')

duo('ud260', 'grant_seeker', 'A', 'home', 'PMEGP പോർട്ടലിൽ അപേക്ഷിക്കാൻ\nപറ്റുന്നില്ലേ?', [('A', 'wide', 'അരുണേ, PMEGP പുതിയ സൈറ്റിൽ അപേക്ഷ എടുക്കുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ നിർത്തി.'), ('A', 'A', 'ഇനി ഇപ്പോൾ എന്ത് ചെയ്യാൻ സാധിക്കും?'), ('V', 'wide', 'Mudra അല്ലെങ്കിൽ CGTMSE വഴി ബാങ്കിനെ സമീപിക്കൂ.')],
 'PMEGP കാത്തിരിക്കാതെ\nമറ്റു വഴികൾ നോക്കൂ', topics.CTAS['sui'][0], theme='faq',
 cap_ml='PMEGP 2.0 പോർട്ടലിൽ പുതിയ അപേക്ഷകൾ താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുകയാണ്. പുതിയ നിർദ്ദേശങ്ങൾ വന്ന ശേഷമേ ഇത് പുനരാരംഭിക്കൂ. തൽക്കാലം CGTMSE അല്ലെങ്കിൽ Mudra വഴി ലോൺ സാധ്യതകൾ പരിശോധിക്കാം. ഈ വിവരം ഒരു ബിസിനസ്സ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Fresh applications on the PMEGP 2.0 portal are currently unavailable until revised guidelines are approved. In the meantime, explore Mudra or CGTMSE collateral-free bank loans. Send this to a friend who is waiting for PMEGP.',
 cap_mg='PMEGP portalil fresh application nirthivechirikkukayanu. PMEGP kkaayi kaathirikkunna ningalude suhruthinithu ayachu kodukkoo.')

duo('ud261', 'student_founder', 'B', 'metro', 'ലേബർ ഇൻസ്പെക്ഷൻ പേടിയാണോ?', [('A', 'wide', 'കിരണേ, ലേബർ നിയമങ്ങളുടെ തടസ്സങ്ങൾ പേടിയാണ്.'), ('V', 'V', 'അഞ്ജലീ, DPIIT അംഗീകാരം കമ്പനിക്ക് ഉണ്ടോ?'), ('A', 'A', 'ഉണ്ട്, അത് കൊണ്ട് എന്താണ് പ്രയോജനം?'), ('V', 'wide', 'മൂന്ന് വർഷം സ്വയം സർട്ടിഫൈ ചെയ്യാം.')],
 'DPIIT ഉണ്ടെങ്കിൽ\nലേബർ നടപടികൾ ലളിതം', topics.CTAS['sui'][1], theme='new',
 cap_ml='DPIIT അംഗീകാരമുള്ള ബിസിനസുകൾക്ക് തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങൾക്ക് കീഴിൽ 3 വർഷത്തേക്ക് സ്വയം സർട്ടിഫിക്കേഷൻ നടത്താനുള്ള അനുവാദമുണ്ട്. ഇത് പരിശോധന നടപടികൾ എളുപ്പമാക്കുന്നു. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിന്റെ സംശയങ്ങൾ താഴെ കൊടുക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='DPIIT recognition allows startups to self-certify compliance under labor and environmental laws for up to 3 years. This significantly reduces compliance burden. What questions do you have about this? Comment below and we will make a reel on good questions.',
 cap_mg='DPIIT ullavarkku labour environmental laws 3 varshathekku self-certify cheyyam. Ningalkku ithil enthu samshayamuLLath? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

duo('ut262', 'tech_founder', 'A', 'library', '3 കാര്യം: DPIIT ലഭിക്കാൻ വേണ്ടത്', [('A', 'wide', 'അനൂപേ, DPIIT കിട്ടാൻ എന്തൊക്കെ കാര്യങ്ങൾ വേണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമായി ശ്രദ്ധിക്കണം.'), ('A', 'A', 'കമ്പനി രജിസ്ട്രേഷൻ, ഇന്നൊവേഷൻ, പത്ത് വർഷം.'), ('V', 'wide', 'ഈ യോഗ്യതകൾ ഉണ്ടെങ്കിൽ അപേക്ഷിക്കാം.')],
 'കൃത്യമായ വിവരങ്ങളോടെ\nDPIIT സർട്ടിഫിക്കറ്റ് വാങ്ങൂ', topics.CTAS['sui'][0], theme='tip',
 cap_ml='DPIIT സ്റ്റാർട്ടപ്പ് അംഗീകാരം ലഭിക്കുന്നതിന് അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. 1. പ്രൈവറ്റ് ലിമിറ്റഡ്, LLP അല്ലെങ്കിൽ രജിസ്റ്റേർഡ് പാർട്ട്ണർഷിപ്പ് ആയിരിക്കണം. 2. ബിസിനസ്സ് തുടങ്ങി 10 വർഷത്തിൽ താഴെയായിരിക്കണം. 3. ഉൽപ്പന്നത്തിൽ ഇന്നൊവേഷൻ ഉണ്ടായിരിക്കണം. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിന് സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='3 essential criteria for DPIIT startup recognition: 1. Must be a Pvt Ltd, LLP, or Registered Partnership. 2. Under 10 years from incorporation. 3. Working on product innovation or scalability. Do you have any questions on this?',
 cap_mg='DPIIT kittan vendi sradhikkenda 3 karyangal: Entity type, Incorporation age, Innovation. Ningalude startup-in eethokke thakaraarukalaanu ullath?')


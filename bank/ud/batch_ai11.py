# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd103', 'trader_ud', 'A', 'office', 'വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ\nഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ കടയ്ക്ക് ഉദ്യം എടുത്തു,\nപക്ഷേ ആനുകൂല്യങ്ങൾ കിട്ടുന്നില്ല.'), ('V', 'V', 'നേഹ, റിട്ടേൺസും രജിസ്ട്രേഷനും\nശരിയായി ചെയ്തോ നോക്കിയോ?'), ('A', 'A', 'റീറ്റൈൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്ക്\nപ്രിയോറിറ്റി സെക്ടർ ലെൻഡിംഗിന് മാത്രമാണ്.'), ('V', 'wide', '45 ദിവസത്തെ പേയ്മെന്റ് പരിരക്ഷ\nവ്യാപാരികൾക്ക് ബാധകമല്ല.')],
 'വ്യാപാരികളുടെ ഉദ്യം\nനിയമങ്ങൾ മനസ്സിലാക്കുക', topics.CTAS['ud'][0], theme='faq',
 cap_ml='വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ട് എന്തൊക്കെ ഗുണങ്ങളുണ്ട്? വിശദമായി അറിയാം.\nനിയമപരമായ കാര്യങ്ങൾ കൃത്യമായി മനസ്സിലാക്കുക.\nനിങ്ങളുടെ അഭിപ്രായങ്ങൾ താഴെ പങ്കുവെക്കൂ.',
 cap_en='What are the benefits of Udyam registration for traders? Understand the rules clearly.\nKnow the exact scope of your registration.\nShare your thoughts below.',
 cap_mg='Vyaparikalude udyam registration kondentokke gunangalanullathu? Vishadamaayi ariyam.\nNiyamaparaya karyangal kruthyamaayi manassilakkuka.\nNingalude abhiprayangal thazhe പങ്കുവെക്കൂ.')

duo('yd104', 'manufacturer', 'B', 'library', 'ബിൽ തുക വൈകിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'അനൂപേ, ഉൽപ്പന്നം കൊടുത്തിട്ട്\n90 ദിവസമായി പണം കിട്ടിയില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഉദ്യം ഉള്ളതുകൊണ്ട് പരാതി\nകൊടുക്കാൻ സാധിക്കുമോ?'), ('A', 'A', 'എംഎസ്എംഇ സമാധാനാൻ പോർട്ടലിൽ\nപരാതി രജിസ്റ്റർ ചെയ്യാം.'), ('V', 'wide', 'വൈകുന്ന തുകയ്ക്ക് ചട്ടപ്രകാരം\nകൂടുതൽ പലിശ ലഭിക്കും.')],
 'കൃത്യസമയത്ത് പണം\nവാങ്ങാൻ നിയമമുണ്ട്', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ബിൽ തുക വൈകിയാൽ എവിടെ പരാതി നൽകണം? നിയമപരമായ വഴികൾ അറിയാം.\nനിങ്ങളുടെ ബിസിനസ്സിൽ ഇത്തരം പ്രശ്നങ്ങൾ വരാറുണ്ടോ?\nഇത് കൂട്ടുക്കാരിലേക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Where to complain if bill payments are delayed? Know the legal ways.\nDo you face such issues in your business?\nSend this to a friend who needs it.',
 cap_mg='Bill thuka vaikiyal evide parathi nalkanam? Niyamaparaya vazhikal ariyam.\nNingalude businessil ithu thanne prashnam varunnundo?\nIthu koottukarilekku ayachu kodukku.')

duo('yd105', 'service_unit', 'B', 'rooftop', 'സർവീസ് യൂണിറ്റ് ടേൺഓവർ പരിധി?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയുടെ ടേൺഓവർ\nഇപ്പോൾ പത്ത് കോടി കവിഞ്ഞു.'), ('V', 'V', 'ആര്യേ, ഇനി മൈക്രോ കാറ്റഗറിയിൽ\nതുടരാൻ പറ്റുമോ?'), ('A', 'A', 'ഇൻവെസ്റ്റ്മെന്റും ടേൺഓവറും\nരണ്ടും കണക്കാക്കിയാണ് പരിധി.'), ('V', 'wide', 'ഒരു പരിധി കഴിഞ്ഞാൽ\nഅടുത്ത കാറ്റഗറിയിലേക്ക് മാറും.')],
 'വ്യാപാരികൾ കണക്കുകൾ\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['ud'][0], theme='new',
 cap_ml='സർവീസ് യൂണിറ്റുകളുടെ പുതിയ പരിധികൾ എന്തൊക്കെയാണ്? കൃത്യമായ വിവരങ്ങൾ അറിയാം.\nനിങ്ങളുടെ സ്ഥാപനം ഏത് കാറ്റഗറിയിലാണ്?\nഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='What are the new limits for service units? Know the exact details.\nWhich category does your firm fall under?\nShare this valuable information with others.',
 cap_mg='Service unitukalude puthiya paridhikal entokke yan? Kruthyamaaya vivarangal ariyam.\nNingalude sthapanam ethu categoryil aanu?\nEe vivaram mattullavarishekku ethikkuka.')

duo('yt106', 'loan_seeker', 'A', 'hospital', '3 കാര്യം: ഉദ്യം ലോൺ രേഖകൾ', [('A', 'wide', 'ജോസഫേ, ബാങ്കിൽ ലോണിന് അപേക്ഷിക്കുമ്പോൾ\nഉദ്യം നമ്പർ ചോദിക്കുന്നുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഈ നമ്പറും ബാങ്ക് ലോണും\nതമ്മിൽ എന്താണ് ബന്ധം?'), ('A', 'A', 'കൊലാറ്ററൽ ഫ്രീ ലോണുകൾക്ക്\nഈ രജിസ്ട്രേഷൻ ആവശ്യമാണ്.'), ('V', 'wide', 'ശരിയായ പ്രൊജക്ട് റിപ്പോർട്ട്\nതയ്യാറാക്കി സമർപ്പിക്കുക.')],
 'ബാങ്ക് ലോൺ നേടാൻ\nരേഖകൾ കൃത്യമാക്കുക', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ബാങ്ക് ലോൺ എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? അറിയാം.\nനിങ്ങൾക്ക് ലോൺ അപേക്ഷയിൽ എന്തെങ്കിലും സംശയമുണ്ടോ?\nകമന്റ് ചെയ്താൽ ഞങ്ങൾ മറുപടി നൽകാം.',
 cap_en="What are the key things to note while taking a bank loan? Let's check.\nDo you have any doubts regarding loan applications?\nComment below and we will answer.",
 cap_mg='Bank loan edukkayil shraddhikkanam? Ariyam.\nNingalkku loan abhyarthanayil enthenkilum samshayam undo?\nComment cheyyal njangal marupadi nalkam.')

duo('yd107', 'supplier_unpaid', 'B', 'beach', 'ബയർ പണം തരാൻ വൈകുന്നുവോ?', [('A', 'wide', 'നിഖിലേ, സാധനങ്ങൾ നൽകി മാസങ്ങൾ\nകഴിഞ്ഞിട്ടും പണം ലഭിച്ചില്ല.'), ('V', 'V', 'ദിവ്യേ, ഇതിന് ആദായ നികുതി വകുപ്പിന്റെ\nഎന്തെങ്കിലും നിയമമുണ്ടോ?'), ('A', 'A', 'വൈകി തുക നൽകുന്ന ബയർക്ക്\nനികുതി ഇളവ് ലഭിക്കില്ല.'), ('V', 'wide', 'നിയമപരമായ പരിരക്ഷ\nഉദ്യം ഉള്ളവർക്ക് കിട്ടും.')],
 'ബില്ലുകൾ കൃത്യമായി\nസൂക്ഷിക്കുക', topics.CTAS['ud'][0], theme='crm',
 cap_ml='പണം തരാൻ വൈകുന്ന ബയർമാർക്ക് എതിരെ എന്തൊക്കെ നിയമപരമായ നടപടികൾ എടുക്കാം?\nനിങ്ങളുടെ ബിസിനസ്സിൽ പണം തടസ്സപ്പെടാറുണ്ടോ?\nഇത് നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What legal actions can be taken against buyers who delay payments?\nDo payments get stuck in your business?\nSend this to your business friend.',
 cap_mg='Panam tharan vaikunna buyermarkku ethire entokke niyamaparaya nadapadikal edukkaam?\nNingalude businessil panam thadassappedarundo?\nIthu ningalude business koottukaranu ayachu kodukku.')

duo('yd108', 'manufacturer', 'B', 'metro', 'ഉദ്യം രജിസ്ട്രേഷൻ പുതുക്കണോ?', [('A', 'wide', 'കിരണേ, പഴയ ഉദ്യം സർട്ടിഫിക്കറ്റ്\nവീണ്ടും റിന്യൂവൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് കാലാവധി തീരുന്ന\nതിയതി ഉണ്ടോ?'), ('A', 'A', 'ഇതിന് പുതുക്കൽ ആവശ്യമില്ല,\nപക്ഷേ വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'വിവരങ്ങളിൽ മാറ്റം വന്നാൽ\nപോർട്ടലിൽ തിരുത്തുക.')],
 'വിവരങ്ങൾ എപ്പോഴും\nപുതുക്കി സൂക്ഷിക്കുക', topics.CTAS['ud'][1], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ പുതുക്കേണ്ട ആവശ്യമുണ്ടോ? നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.\nനിങ്ങൾ വിവരങ്ങൾ സമയബന്ധിതമായി മാറ്റാറുണ്ടോ?\nകൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en="Is Udyam registration required to be renewed? Let's check the rules.\nDo you update your details on time?\nComment to know more.",
 cap_mg='Udyam registration puthukkenamundo? Niyamangal entokke yanennu nokkam.\nNingal vivarangal samayabandhithamayi mattarundo?\nKooduthal ariyan comment cheyyoo.')

duo('yd109', 'loan_seeker', 'A', 'home', 'പുതിയ പരിധി അനുസരിച്ച് ലോൺ', [('A', 'wide', 'അരുണേ, ബിസിനസ് വികസിപ്പിക്കാൻ\nലോൺ എടുക്കാൻ നോക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, മൈക്രോ സ്മാൾ പരിധികൾ\nഎങ്ങനെയാണ് നിശ്ചയിക്കുന്നത്?'), ('A', 'A', 'നിക്ഷേപവും ടേൺഓവറും\nരണ്ടും മാനദണ്ഡമാണ്.'), ('V', 'wide', 'ഏതെങ്കിലും ഒന്ന് കൂടിയാൽ\nഅടുത്ത വിഭാഗത്തിലേക്ക് മാറും.')],
 'ബിസിനസ് വളർച്ചയ്ക്ക്\nരേഖകൾ കൃത്യമാക്കുക', topics.CTAS['ud'][0], theme='new',
 cap_ml='പുതിയ പരിധി പ്രകാരം നിങ്ങളുടെ ബിസിനസ്സ് ഏത് വിഭാഗത്തിലാണ് വരുന്നത്? അറിയാം.\nനിങ്ങൾക്ക് ഈ വിഷയത്തിൽ എന്തെങ്കിലും സംശയമുണ്ടോ?\nനിങ്ങൾക്ക് അറിയേണ്ട വിഷയം കമന്റ് ചെയ്യൂ.',
 cap_en='Which category does your business fall under as per the new limits? Find out.\nDo you have any doubts on this topic?\nComment the topic you want next.',
 cap_mg='Puthiya paridhi prakaram ningalude business ethu vibhagathil aanu varunnathu? Ariyam.\nNingalkku ee vishayathil enthenkilum samshayam undo?\nNingalkku ariyenda vishayam comment cheyyoo.')


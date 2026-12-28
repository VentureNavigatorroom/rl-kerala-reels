# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd054', 'investor_asked', 'B', 'library', 'ഇൻവെസ്റ്റർ ചോദിച്ചു\nലിങ്ക് അയക്കാൻ\nതുറന്നപ്പോൾ എന്ത് കാണും?', [('A', 'wide', 'അനൂപേ, ഫണ്ടിംഗിനായി ഡാറ്റ റൂം ലിങ്ക് അയച്ചു നൽകി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇൻവെസ്റ്റർ പറഞ്ഞു ഫോൾഡറുകൾ ഒന്നും ക്ലിയർ അല്ലെന്ന്.'), ('A', 'A', 'ആവശ്യമായ രേഖകൾ കൃത്യമായ ഫോൾഡറുകളിൽ വെക്കണം.'), ('V', 'wide', 'സുരക്ഷിതമായ ഓൺലൈൻ ഫോൾഡറാണ് ഡാറ്റ റൂം.')],
 'രേഖകൾ കൃത്യമായി\nസംഘടിപ്പിക്കുക', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർക്ക് ഡാറ്റ റൂം ലിങ്ക് അയക്കുമ്പോൾ രേഖകൾ എല്ലാം കൃത്യമായ ഫോൾഡറുകളിൽ ആയിരിക്കണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='When sending a data room link to an investor, all documents must be neatly organized in folders.\nWhat is your question on this? Comment below, and we will make a reel on good questions.',
 cap_mg='Investorukku data room link ayakkumbol രേഖകൾ ellaam krityamaya folderkalil ayirikkanam.\nNingalkku ithil entu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('drd056', 'selling_business', 'B', 'hospital', 'കമ്പനി വിൽക്കാൻ\nആലോചിക്കുമ്പോൾ\nആദ്യം ചോദിക്കുന്നത് എന്താണ്?', [('A', 'wide', 'ജോസഫേ, ബിസിനസ് കൈമാറാൻ നോക്കുമ്പോൾ വാങ്ങുന്നയാൾ രേഖകൾ ചോദിക്കും.'), ('V', 'V', 'ലക്ഷ്മീ, കമ്പനിയുടെ ആസ്തിയും ബാധ്യതകളും നോക്കാനാണ് ഇത്.'), ('A', 'A', 'ഇൻകോർപ്പറേഷൻ രേഖകളും ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റും വേണം.'), ('V', 'wide', 'ഇത് ഡ്യൂ ഡിലിജൻസ് പ്രക്രിയ എളുപ്പമാക്കും.')],
 'വിൽപന വേഗത്തിലാക്കാൻ\nരേഖകൾ തയ്യാറാക്കുക', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ബിസിനസ് വിൽക്കുമ്പോൾ ഡ്യൂ ഡിലിജൻസിനായി എല്ലാ രേഖകളും കൃത്യമായി സൂക്ഷിക്കേണ്ടതുണ്ട്.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='When selling a business, keeping all documents ready for due diligence is crucial.\nWhat is your question on this? Comment below, and we will make a reel on good questions.',
 cap_mg='Business vilkkumbol due diligencinayi ella രേഖകൾ krityamaya sookshikkendatundu.\nNingalkku ithil entu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('drd057', 'unregistered_dr', 'A', 'classroom', 'രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ\nഡാറ്റ റൂം നൽകാൻ\nപറ്റുമോ?', [('A', 'wide', 'ആദർശേ, കമ്പനി രജിസ്ട്രേഷൻ പൂർത്തിയാകാതെ ഫണ്ടിംഗിന് പോകരുത്.'), ('V', 'V', 'നിമ്മീ, നിയമപരമായ രേഖകൾ ഇല്ലാതെ ഡാറ്റ റൂം അപൂർണ്ണമാണ്.'), ('A', 'A', 'ആദ്യം കമ്പനി രജിസ്ട്രേഷനും കംപ്ലയൻസും ശരിയാക്കണം.'), ('V', 'wide', 'അതിന് ശേഷമാണ് ഡാറ്റ റൂം നിർമ്മിക്കേണ്ടത്.')],
 'രജിസ്ട്രേഷനാണ്\nആദ്യം പ്രധാനം', topics.CTAS['dr'][0], theme='faq',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ പൂർത്തിയാക്കാതെ ഡാറ്റ റൂം ഉണ്ടാക്കാൻ സാധിക്കില്ല. ആദ്യം നിയമപരമായ രേഖകൾ ശരിയാക്കണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='You cannot build a data room without company registration. Legal documents come first.\nWhat is your question on this? Comment below, and we will make a reel on good questions.',
 cap_mg='Company registration poorthiyakkathe data room undakkaan sadikkilla. Aadyam niyamaparamaya രേഖകൾ shariyakkanam.\nNingalkku ithil entu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('drt058', 'raising_first', 'A', 'gym', '3 കാര്യം:\nഡാറ്റ റൂം രേഖകൾ\nശരിയാക്കാൻ', [('A', 'wide', 'ജസ്റ്റിനേ, ആദ്യം ഇൻകോർപ്പറേഷൻ രേഖകളും പാൻ കാർഡും വെക്കുക.'), ('V', 'V', 'റിയാ, രണ്ടാമതായി ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റും ബാങ്ക് സ്റ്റേറ്റ്മെന്റും.'), ('A', 'A', 'മൂന്നാമതായി ടാക്സ് റിട്ടേൺസും ROC ഫയലിങ് വിവരങ്ങളും.'), ('V', 'wide', 'ഈ ക്രമത്തിൽ രേഖകൾ വെക്കുന്നത് പരിശോധന എളുപ്പമാക്കും.')],
 'കൃത്യമായ ഫോൾഡർ\nവിജയം ഉറപ്പാക്കും', topics.CTAS['dr'][1], theme='tip',
 cap_ml='ഡാറ്റ റൂമിൽ ഏതൊക്കെ രേഖകൾ എങ്ങനെയൊക്കെ വെക്കണം എന്ന് നോക്കാം. ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.\nസുഹൃത്ത് പുതിയ ബിസിനസ് തുടങ്ങുന്നുണ്ടെങ്കിൽ ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en="Let's see what documents to keep in a data room and how. Note these three things.\nSend this video to a friend who is starting a new business.",
 cap_mg='Data roomil ethente രേഖകൾ enganeyokke vekkannam ennu nokkam. Ee moonu karyangal shraddhikkuka.\nSuhritputhiya business thudangunundengil ee video ayachu kodukku.')


# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud130', 'tech_founder', 'B', 'office', 'കമ്പനി തുടങ്ങി പത്ത് വർഷം കഴിഞ്ഞു.', [('A', 'wide', 'രാഹുലേ, കമ്പനി തുടങ്ങി പത്ത് വർഷം കഴിഞ്ഞു. ഇനി സ്റ്റാർട്ടപ്പ് അംഗീകാരം ഉണ്ടാകുമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, പത്ത് വർഷം കഴിഞ്ഞാൽ അംഗീകാരം കിട്ടത്തില്ല.'), ('A', 'A', 'രജിസ്ട്രേഷൻ ചെയ്ത തീയതി മുതൽ പത്ത് വർഷമാണ് പരിധി.'), ('V', 'wide', 'ഡീപ് ടെക് ആണെങ്കിൽ ഇളവ് ഇരുപത് വർഷമാണ്.')],
 'കാലപരിധി അറിയുക\nനിയമം പാലിക്കുക', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ പ്രായം സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തെ ബാധിക്കും. പത്ത് വർഷമാണ് സാധാരണ പരിധി. ഡീപ് ടെക് കമ്പനികൾക്ക് ഇരുപത് വർഷമാണ്.',
 cap_en='Company age affects startup recognition. Ten years is the normal limit. Deep tech companies get twenty years.',
 cap_mg='Kaniyude praayam startup angikaarathai baadhikkum. Pathu varshamaanu saadhaarna paridhi. Deep tech kampanikalukku irupathu varshamaanu.')

duo('ud132', 'student_founder', 'A', 'classroom', 'ടേൺഓവർ പരിധി മാറിയത് അറിഞ്ഞോ?', [('A', 'wide', 'ആദർശേ, ടേൺഓവർ പരിധി മാറിയത് അറിഞ്ഞോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, എന്താണ് പുതിയ പരിധി?'), ('A', 'A', 'ഇപ്പോൾ ഇരുനൂറ് കോടി വരെ ആക്കിയിട്ടുണ്ട്.'), ('V', 'wide', 'ഡീപ് ടെക് ആണെങ്കിൽ മുന്നൂറ് കോടിയാണ്.')],
 'പരിധി പരിശോധിക്കുക\nമുന്നോട്ട് പോവുക', topics.CTAS['sui'][1], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തിനായുള്ള വാർഷിക വിറ്റുവരവ് പരിധി മാറിയിട്ടുണ്ട്. പുതിയ മാറ്റങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.',
 cap_en='The annual turnover limit for startup recognition has changed. Act knowing the new updates.',
 cap_mg='Startup angikaarathinaayulla vaarshika vittuvaravu paridhi maariyittuundo. Puthiya maatangal arinju pravartikkuka.')

duo('ud133', 'investor_ready', 'B', 'metro', 'ടാക്സ് ഹോളിഡേയും അംഗീകാരവും ഒന്നാണോ?', [('A', 'wide', 'കിരണേ, അംഗീകാരം കിട്ടിയാൽ ടാക്സ് ഹോളിഡേ തനിയെ കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, അത് രണ്ടും വേറെ അപേക്ഷയാണ്.'), ('A', 'A', 'ബോർഡ് പ്രത്യേകം അനുമതി നൽകേണ്ടതുണ്ട്.'), ('V', 'wide', 'രണ്ടും കൂട്ടി കുഴയ്ക്കരുത്.')],
 'വ്യത്യസ്ത അപേക്ഷകൾ\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['sui'][0], theme='faq',
 cap_ml='സ്റ്റാർട്ടപ്പ് അംഗീകാരം ലഭിച്ച ഉടനെ ടാക്സ് ഇളവ് ലഭിക്കില്ല. അതിനായി പ്രത്യേകം അപേക്ഷ സമർപ്പിക്കേണ്ടതുണ്ട്.',
 cap_en='Tax relief does not come automatically with startup recognition. A separate application is needed for that.',
 cap_mg='Startup angikaaram labhicha udane tax ilavu labhikkilla. Athinaayi prathyekam apeksha samarpikkendathundu.')

duo('ud134', 'tech_founder', 'A', 'home', 'തൊഴിൽ നിയമങ്ങളിൽ പുതിയ ഇളവുകൾ ഉണ്ടോ?', [('A', 'wide', 'അരുണേ, തൊഴിൽ നിയമങ്ങൾ പാലിക്കാൻ വലിയ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'സ്നേഹേ, അംഗീകൃത സ്റ്റാർട്ടപ്പുകൾക്ക് സ്വയം സാക്ഷ്യപ്പെടുത്താം.'), ('A', 'A', 'പരിസ്ഥിതി നിയമങ്ങളിലും ഈ ഇളവ് ബാധകമാണ്.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ എളുപ്പമാകും.')],
 'ഇളവുകൾ അറിയുക\nസമയം ലാഭിക്കുക', topics.CTAS['sui'][1], theme='crm',
 cap_ml='അംഗീകൃത സ്റ്റാർട്ടപ്പുകൾക്ക് തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്തൽ സൗകര്യം ലഭിക്കും.',
 cap_en='Recognized startups get self-certification facility under labor and environment laws.',
 cap_mg='Angikrutha startupukalukku thozhil, paristhithi niyamangalil swayam saakshyappaduthal soukaryam labhikkum.')


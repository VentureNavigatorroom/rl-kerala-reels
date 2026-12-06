# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud086', 'tech_founder', 'A', 'office', 'ഡീപ് ടെക് കമ്പനിക്ക്\nകാലാവധി എത്ര?', [('A', 'wide', 'രാഹുലേ, പത്ത് വർഷമല്ലേ സാധാരണ കാലാവധി.'), ('V', 'V', 'നേഹ, ഡീപ് ടെക് സംരംഭങ്ങൾക്ക് മറ്റൊരു നിയമമുണ്ട്.'), ('A', 'A', 'ഇരുപത് വർഷം വരെയാണ് കാലാവധി കണക്കാക്കുന്നത്.'), ('V', 'wide', 'ശരിയായ വിവരങ്ങൾ അറിഞ്ഞു മാത്രം മുന്നോട്ട് പോകുക.')],
 'കാലാവധി അറിയുക\nശരിയായ വഴി', topics.CTAS['sui'][1], theme='faq',
 cap_ml='ഡീപ് ടെക് കമ്പനികൾക്ക് DPIIT അംഗീകാരത്തിന്റെ കാലാവധി ഇരുപത് വർഷമാണ്. ഇത് സാധാരണ കമ്പനികളിൽ നിന്ന് വ്യത്യാസപ്പെട്ടിരിക്കുന്നു. കൂടുതൽ വിവരങ്ങൾക്ക് ബന്ധപ്പെടുക.',
 cap_en='Deep tech companies have a twenty-year period for DPIIT recognition. This differs from normal companies. Check the details before applying.',
 cap_mg='Deep tech kompaniyakk DPIIT angീകാരത്തിന്റെ kaalavadhi irupathu varshamanu. ithu sadharana kompaniyil ninnu vyathyasamanu. kooduthal vivarangalariyuka.')

duo('ud089', 'investor_ready', 'A', 'metro', 'സ്വയം സാക്ഷ്യപ്പെടുത്തൽ\nഎങ്ങനെ ബാധകം?', [('A', 'wide', 'കിരണേ, തൊഴിൽ നിയമങ്ങൾ പാലിക്കുന്നത് ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഇതിനുള്ള പരിഹാരം എന്താണെന്ന് അറിയാമോ.'), ('A', 'A', 'ചില നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്താം.'), ('V', 'wide', 'പരിസ്ഥിതി നിയമങ്ങളിലും ഈ സൗകര്യമുണ്ട്.')],
 'സ്വയം സാക്ഷ്യപ്പെടുത്തൽ\nസമയം ലാഭിക്കുക', topics.CTAS['sui'][1], theme='crm',
 cap_ml='തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്താനുള്ള സൗകര്യം ലഭിക്കും. ഇത് സംരംഭങ്ങളുടെ പ്രവർത്തനം എളുപ്പമാക്കുന്നു.',
 cap_en='Get the facility of self-certification under labor and environment laws. This makes business operations easy.',
 cap_mg='Thozhil, paristhithi niyamangalil svayam sakshyappaduthuvanulla soukaryam labhikkum. ithu sambarangalude pravarthanam eluppamakkunnu.')

duo('ud090', 'tech_founder', 'B', 'home', 'ടാക്സ് ഹോളിഡേ\nസ്വയം കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, അംഗീകാരം കിട്ടിയാൽ ടാക്സ് ഒഴിവാകില്ലേ.'), ('V', 'V', 'സ്നേഹേ, രണ്ടും രേത മീറ്റിംഗുകൾ ആണെന്നാണ് കേൾക്കുന്നത്.'), ('A', 'A', 'പ്രത്യേക അപേക്ഷ നൽകി അനുമതി വാങ്ങണം.'), ('V', 'wide', 'ബോർഡിന്റെ അനുമതി നിർബന്ധമാണ്.')],
 'പ്രത്യേക അപേക്ഷ\nതീരുമാനം അറിയുക', topics.CTAS['sui'][0], theme='faq',
 cap_ml='അംഗീകാരം ലഭിച്ച ഉടൻ ടാക്സ് ഇളവ് ലഭിക്കില്ല. അതിനായി പ്രത്യേക അപേക്ഷ നൽകി ബോർഡിന്റെ അംഗീകാരം നേടേണ്ടതുണ്ട്.',
 cap_en='Tax relief does not come automatically with recognition. You need to apply separately and get board approval.',
 cap_mg='Angikaram labhitha udan tax ilavu labhikkilla. athinayi prathyeka abpeksha nalki boardinte angikaram nedandathu undu.')

duo('ut091', 'student_founder', 'B', 'office', '3 കാര്യം:\nഅംഗീകാരത്തിന്റെ നേട്ടങ്ങൾ', [('A', 'wide', 'രാഹുലേ, ആദ്യം പേറ്റന്റ് ഇളവുകൾ പരിശോധിക്കുക.'), ('V', 'V', 'നേഹ, രണ്ടാമത് സർക്കാർ ടെൻഡറുകളിലെ പങ്കാളിത്തം നോക്കുക.'), ('A', 'A', 'മൂന്നാമത് നിയമപരമായ ഇളവുകൾ മനസ്സിലാക്കുക.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ കൃത്യമായി ചെയ്യുക.')],
 'മൂന്ന് കാര്യങ്ങൾ\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['sui'][1], theme='tip',
 cap_ml='അംഗീകാരം നേടുന്നതിലൂടെ ലഭിക്കുന്ന പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ അറിയുക. പേറ്റന്റ് ആനുകൂല്യങ്ങളും ടെൻഡറുകളും പ്രയോജനപ്പെടുത്താം.',
 cap_en='Know the three important things you get through recognition. Utilise patent benefits and tender opportunities.',
 cap_mg='Angikaram nedunathilude labhikkunna pradhanapetta moonu karyangal ariyuka. patent anukulyangalum tenderukalum prayojanappadutham.')

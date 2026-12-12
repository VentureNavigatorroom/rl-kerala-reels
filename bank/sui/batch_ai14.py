# sui: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud124', 'tech_founder', 'A', 'office', '200 കോടി ടേൺഓവർ ഉണ്ടോ? \n DPIIT അംഗീകാരം മാറുന്നു', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ കമ്പനി 150 കോടി കടന്നു. ഇനി സ്റ്റാർട്ടപ്പ് ഇന്ത്യയിൽ ഉണ്ടാകുമോ?'), ('V', 'V', 'നേഹ, പുതിയ നിയമം വന്നല്ലോ. ലിമിറ്റ് 100 കോടിയിൽ നിന്ന് 200 ആക്കി മാറ്റി.'), ('A', 'A', 'അപ്പൊ 200 കോടി വരെ നമുക്ക് DPIIT അംഗീകാരത്തിൽ തുടരാം അല്ലേ?'), ('V', 'wide', 'അതെ, ഡീപ്പ് ടെക് ആണെങ്കിൽ അത് 300 കോടി വരെയാണ്.')],
 'വലിയ സ്റ്റാർട്ടപ്പുകൾക്കും \n ഇനി ആനുകൂല്യങ്ങൾ', topics.CTAS['sui'][1], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഇന്ത്യയുടെ പുതിയ നിബന്ധനകൾ അറിയാമോ? ടേൺഓവർ പരിധി ഇപ്പോൾ 200 കോടിയായി ഉയർത്തിയിട്ടുണ്ട്. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='The turnover limit for DPIIT recognition has been increased to 200 crore. Deep Tech startups have an even higher limit. Want to know more?',
 cap_mg='Startup India turnover limit 200 crore aayi uyarthi. Deep Tech enkil 300 crore aanu limit. Kooduthal ariyan comment cheyyu.')

duo('ud125', 'grant_seeker', 'B', 'metro', 'DPIIT സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ \n ടാക്സ് അടയ്ക്കേണ്ടേ?', [('A', 'wide', 'കിരണേ, എനിക്ക് DPIIT സർട്ടിഫിക്കറ്റ് കിട്ടി. ഇനി 3 വർഷം ടാക്സ് ഫ്രീ ആണോ?'), ('V', 'V', 'അഞ്ജലീ, അതല്ല കാര്യം. ടാക്സ് ഹോളിഡേ കിട്ടാൻ വേറെ തന്നെ അപേക്ഷിക്കണം.'), ('A', 'A', 'അപ്പൊ ഈ സർട്ടിഫിക്കറ്റ് മാത്രം പോരെ?'), ('V', 'wide', 'പോരാ, ബോർഡിന്റെ പ്രത്യേക അംഗീകാരം കിട്ടിയാൽ മാത്രമേ ടാക്സ് ഇളവ് ലഭിക്കൂ.')],
 'അംഗീകാരം വേറെ \n ടാക്സ് ഇളവ് വേറെ', topics.CTAS['sui'][0], theme='faq',
 cap_ml='DPIIT recognition കിട്ടിയാൽ ഉടൻ ടാക്സ് ഇളവ് ലഭിക്കില്ല. അതിനായി സെക്ഷൻ 140 പ്രകാരം പ്രത്യേകം അപേക്ഷ നൽകണം. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en="DPIIT recognition doesn't mean automatic tax holiday. You need a separate approval for the 3-year tax benefit. Do you have questions?",
 cap_mg='DPIIT recognition kittiyaal udan tax ilavu kittilla. Athinayi prathyekam apekshikkanam. Ningalkku doubts undo?')

duo('ud128', 'tech_founder', 'B', 'beach', 'ഗൾഫിലുള്ള സുഹൃത്തിന് \n ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'നിഖിലേ, നാട്ടിൽ വന്ന് ഒരു ടെക് ബിസിനസ് തുടങ്ങിയാലോ എന്ന് ആലോചിക്കുന്നു.'), ('V', 'V', 'ദിവ്യേ, എങ്കിൽ DPIIT അംഗീകാരം എടുക്കാൻ മറക്കരുത്. ഒരുപാട് ലാഭമുണ്ട്.'), ('A', 'A', 'പത്ത് വർഷം കഴിഞ്ഞ കമ്പനിക്ക് കിട്ടുമോ?'), ('V', 'wide', 'ഇല്ല, പത്ത് വർഷത്തിൽ താഴെ പ്രായമുള്ള കമ്പനികൾക്കേ ഇത് ലഭിക്കൂ.')],
 'ബിസിനസ് തുടങ്ങുന്ന \n സുഹൃത്തിന് അയക്കൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്കായി ഈ വിവരം പങ്കുവെക്കൂ. 10 വർഷത്തിൽ താഴെ പ്രായമുള്ള സ്റ്റാർട്ടപ്പുകൾക്കാണ് DPIIT അംഗീകാരം ലഭിക്കുക. ഈ വീഡിയോ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Share this with your friend planning to start a business. DPIIT recognition is for startups under 10 years old. Send this to that person.',
 cap_mg='Naattil puthiya business thudangan aagrahikkunnavarkkayi ithu share cheyyu. 10 varshathil thazhe ulla startupsinu ithu kittum. Ee video suhruthinu ayaku.')

duo('ut129', 'investor_ready', 'A', 'office', '3 കാര്യങ്ങൾ: \n DPIIT എടുക്കുന്നവർക്ക്', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ബിസിനസ് മോഡലിൽ ഇന്നൊവേഷൻ ഉണ്ടോ എന്ന് നോക്കണം.'), ('V', 'V', 'നേഹ, സ്കെയിലബിൾ ആയ ബിസിനസ് ആയിരിക്കണം രണ്ടാമത്തെ കാര്യം.'), ('A', 'A', 'പിന്നെ ടേൺഓവർ 200 കോടിയിൽ താഴെ ആയിരിക്കണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഉണ്ടെങ്കിൽ നമുക്ക് ധൈര്യമായി അപേക്ഷിക്കാം.')],
 'കൃത്യമായ പ്ലാനിംഗ് \n വിജയത്തിന് വഴി', topics.CTAS['sui'][1], theme='tip',
 cap_ml='DPIIT അംഗീകാരത്തിന് അപേക്ഷിക്കുന്നതിന് മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഇന്നൊവേഷനും സ്കെയിലബിലിറ്റിയും ഇതിൽ പ്രധാനമാണ്. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Check these 3 criteria before applying for DPIIT recognition: Innovation, Scalability, and Turnover limits. Want a detailed checklist?',
 cap_mg='DPIIT recognitionu apply cheyyum munpu ee 3 karyangal sradhikku. Innovationum scalabilityum pradhanamanu. Kooduthal ariyan comment cheyyu.')


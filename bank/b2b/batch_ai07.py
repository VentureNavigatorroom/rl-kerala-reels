# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd057', 'supplier_deal', 'B', 'office', '15 ദിവസമായി പണം തന്നില്ലേ', [('A', 'wide', 'രാഹുലേ, ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ നാല്പത്തിയഞ്ച് ദിവസമാണ് പരമാവധി.'), ('V', 'V', 'നേഹ, അതിന് മുൻപ് തന്നില്ലെങ്കിലോ?'), ('A', 'A', 'ബയർ പലിശ നൽകേണ്ടി വരും.'), ('V', 'wide', 'വൈകിയാൽ MSME സമാധാൻ പോർട്ടലിൽ പരാതിപ്പെടാം.')],
 'ഉദ്യം നമ്പർ\nകരാറിൽ വേണം', topics.CTAS['b2b'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള സപ്ലയർമാർക്ക് പണം നൽകേണ്ട കാലാവധി എത്രയെന്ന് അറിയാമോ? വൈകിയാൽ ബയർ പലിശ നൽകേണ്ടി വരും. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know the maximum payment timeline for suppliers with Udyam registration? If delayed, the buyer must pay interest. Drop your questions below.',
 cap_mg='Udyam registration ulla suppliers nu panam nalkanulla kalavadhi ethreyennu ariamo? Vayakiyal buyer palisha nalkendi varum. Samshayangal comment cheyoo.')

duo('bzd058', 'collab_deal', 'A', 'library', 'ലാഭം പകുതി എന്ന് വാക്കാൽ പറഞ്ഞു', [('A', 'wide', 'അനൂപേ, ലാഭം എങ്ങനെ കണക്കാക്കുമെന്ന് എഴുതി വെച്ചോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ഞങ്ങൾ തമ്മിൽ നല്ല വിശ്വാസമാണ്.'), ('A', 'A', 'വിശ്വാസം മാത്രം പോരാ, നിക്ഷേപവും പങ്കിടലും എഴുതി വെക്കണം.'), ('V', 'wide', 'ആര് ഇൻവോയ്സ് ചെയ്യും എന്നതും വ്യക്തമാക്കണം.')],
 'വാക്കിന്റെ വില\nകരാറിൽ തീരും', topics.CTAS['b2b'][1], theme='crm',
 cap_ml='ബിസിനസ് കൊളാബറേഷനിൽ ലാഭം പകുതി എന്ന് വാക്കാൽ പറഞ്ഞാൽ പോരാ, എല്ലാം കരാറിൽ വ്യക്തമായി എഴുതി വെക്കണം. നിങ്ങളുടെ അഭിപ്രായം പങ്കുവെക്കൂ.',
 cap_en='In business collaborations, a verbal promise of half profit is not enough; everything must be in writing. Share your thoughts.',
 cap_mg='Business collaborationil labham pakuthi ennu vakkal paranjaal pora, ellaam kararil vyaktamaayi ezhuthi vekkanam. Ningalude abhiprayam pankuvekku.')

duo('bzd059', 'distributor_deal', 'B', 'rooftop', 'കേരളം മുഴുവൻ നൽകി എക്സ്ക്ലൂസീവ്\nഅവകാശം', [('A', 'wide', 'ശ്യാമേ, ഡിസ്ട്രിബ്യൂട്ടർക്ക് കേരളം മുഴുവൻ കൊടുത്തു.'), ('V', 'V', 'ആര്യേ, കാലാവധി വെച്ചില്ലെങ്കിൽ പണിയാകും.'), ('A', 'A', 'എക്സ്ക്ലൂസീവ് അവകാശം നൽകിയാൽ സമയപരിധി വെക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ബിസിനസ് സ്തംഭിക്കും.')],
 'കാലാവധി ഇല്ലാത്ത\nഅവകാശം വേണ്ട', topics.CTAS['b2b'][0], theme='new',
 cap_ml='ഡിസ്ട്രിബ്യൂഷൻ റൈറ്റ്സ് നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? സമയപരിധി വെക്കാത്ത കരാറുകൾ ബിസിനസിനെ എങ്ങനെ ബാധിക്കും? കമന്റ് ചെയ്യൂ.',
 cap_en='What things to keep in mind while giving distribution rights? How do time-unlimited contracts affect business? Comment below.',
 cap_mg='Distribution rights nalkumbol shraddikkenda karyangal entokkeyaanu? Samayaparidhi vekkatha kararukal businessine engane badhikkum? Comment cheyoo.')

duo('bzt061', 'corporate_vendor', 'A', 'hospital', '3 കാര്യം: വെണ്ടർ ഫോം\nപൂരിപ്പിക്കുമ്പോൾ', [('A', 'wide', 'ജോസഫേ, വലിയ കമ്പനിയുടെ വെണ്ടർ ഫോം വന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഉദ്യം നമ്പറും ജിഎസ്ടിയും നൽകണം.'), ('A', 'A', 'നാല്പത്തിയഞ്ച് ദിവസത്തെ പേയ്മെന്റ് കാലാവധിയും ടിഡിഎസും നോക്കണം.'), ('V', 'wide', 'കൃത്യമായ നിബന്ധനകൾ ഉറപ്പാക്കുക.')],
 'വെണ്ടർ ഫോം\nശ്രദ്ധിച്ച് പൂരിപ്പിക്കുക', topics.CTAS['b2b'][0], theme='tip',
 cap_ml='വലിയ കമ്പനികളുടെ വെണ്ടർ ഫോം പൂരിപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en="What are the three things to watch out for when filling a large company's vendor form? Comment your opinion.",
 cap_mg='Valiya kompaniyinude vendor form purippikkumbol shraddikkenda moonu karyangal entokkeyaanu? Ningalude abhiprayam comment cheyoo.')

duo('bzd063', 'supplier_deal', 'A', 'beach', 'സാമ്പിൾ ഓക്കെ പറഞ്ഞു', [('A', 'wide', 'നിഖിലേ, സാമ്പിൾ ഇഷ്ടപ്പെട്ടു എന്ന് പറഞ്ഞിട്ടുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, ഇനി നേരിട്ട് ബൾക്ക് ഓർഡർ എടുക്കാമല്ലോ?'), ('A', 'A', 'ഇല്ല, അപ്പ്രൂവ് ചെയ്ത സാമ്പിൾ കരാറിനൊപ്പം വെക്കണം.'), ('V', 'wide', 'ഗുണനിലവാര തർക്കങ്ങൾ ഒഴിവാക്കാൻ ഇത് അത്യാവശ്യമാണ്.')],
 'സാമ്പിൾ പ്രൂഫ്\nകരാറിൽ വേണം', topics.CTAS['b2b'][0], theme='faq',
 cap_ml='ബൾക്ക് ഓർഡർ എടുക്കുന്നതിന് മുൻപ് സാമ്പിൾ അപ്പ്രൂവ് ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ? ഈ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know how to approve a sample before taking bulk orders? Send this to a friend starting a business.',
 cap_mg='Bulk order edukkunnumbe munpu sample approve cheyyendathu enganeyennu ariamo? Indu ee chankinu ithu ayachukodukku.')


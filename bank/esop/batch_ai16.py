# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd164', 'key_hire', 'A', 'office', 'സ്റ്റാഫ് രാജി വെച്ചു.\nഓപ്ഷൻ എടുത്താലോ?', [('A', 'wide', 'രാഹുലേ, വലിയ ശമ്പളം കൊടുക്കാൻ ഇല്ല. കീ സ്റ്റാഫിന് ഓപ്ഷൻ കൊടുത്താലോ?'), ('V', 'V', 'നേഹ, ഓപ്ഷൻ കൊടുത്താൽ ഉടൻ അവർ കമ്പനിയുടെ ഷെയർ ഉടമ ആകുമോ?'), ('A', 'A', 'ഇല്ല, കമ്പനി ഷെയർ അല്ല കിട്ടുന്നത്. പിന്നീട് ഷെയർ വാങ്ങാനുള്ള അവകാശമാണ്.'), ('V', 'wide', 'ഗ്രാന്റിനും വെസ്റ്റിംഗിനും ഇടയിൽ നിയമപ്രകാരം കുറഞ്ഞത് ഒരു വർഷം വേണം.')],
 'ഓപ്ഷൻ വെറുമൊരു വാഗ്ദാനമല്ല;\nനിയമപരമായ ഒരു അവകാശമാണ്.', topics.CTAS['esop'][0], theme='faq',
 cap_ml='കീ സ്റ്റാഫിന് ഓപ്ഷൻ കൊടുക്കുമ്പോൾ എന്ത് ശ്രദ്ധിക്കണം? ഓപ്ഷൻ എന്നാൽ ഷെയർ അല്ലെന്ന് അറിയാമോ? നിങ്ങളുടെ സംശയം കമന്റ് ചെയ്യൂ.',
 cap_en='Are you planning to give options to your key hire instead of high salary? Understand how it works and comment your questions below.',
 cap_mg='Key staffinu option kodukkubol enthu sradhikkanam? Option ennath share allennariyamo? Ningalude samshayam comment cheyyu.')

duo('esd166', 'esop_employee', 'B', 'rooftop', 'ഓപ്ഷൻ എക്സർസൈസ് ചെയ്തു.\nപിന്നാലെ നികുതി വന്നു!', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാഫ് ഓപ്ഷൻ എക്സർസൈസ് ചെയ്ത ഉടനെ വലിയൊരു തുക നികുതി വന്നു.'), ('V', 'V', 'ആര്യേ, ഫെയർ വാല്യൂവും എക്സർസൈസ് വിലയും തമ്മിലുള്ള വ്യത്യാസം ശമ്പളമായി കണക്കാക്കും.'), ('A', 'A', 'ഇതിന്മേൽ പെർക്വിസിറ്റ് ആയി നികുതി അടക്കേണ്ടി വരും.'), ('V', 'wide', 'സ്റ്റാർട്ടപ്പിന് പ്രത്യേക സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ മാത്രമേ നികുതി നീട്ടിവെക്കാൻ പറ്റൂ.')],
 'നികുതി നിയമങ്ങൾ അറിഞ്ഞുമാത്രം\nഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുക.', topics.CTAS['esop'][0], theme='new',
 cap_ml='എക്സർസൈസ് ചെയ്യുമ്പോൾ വരുന്ന നികുതിയെക്കുറിച്ച് അറിയാമോ? ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Did you know about the tax when exercising options? Send this reel to a friend who needs to know.',
 cap_mg='Exercise cheyyubol varunna nikuthikkurichu ariyamo? EE reel ningalude suhruthinu ayachu kodukku.')

duo('esd168', 'founder_esop', 'B', 'metro', 'സ്റ്റാർട്ടപ്പിലെ പ്രൊമോട്ടർക്ക്\nഓപ്ഷൻ കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ള പ്രൊമോട്ടർക്ക് ഓപ്ഷൻ കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, സാധാരണ കമ്പനികളിൽ പത്ത് ശതമാനത്തിന് മുകളിലുള്ളവർക്ക് ഇത് ലഭ്യമല്ല.'), ('A', 'A', 'എന്നാൽ ഡിപിഐഐടി അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് ഇതിൽ ഇളവുണ്ട്.'), ('V', 'wide', 'സ്ഥാപനം തുടങ്ങി പത്ത് വർഷം വരെ പ്രൊമോട്ടർമാർക്കും ഇത് നൽകാം.')],
 'ചട്ടങ്ങൾ കൃത്യമായി അറിഞ്ഞാൽ\nമാത്രമേ ആശയക്കുഴപ്പം ഒഴിവാകൂ.', topics.CTAS['esop'][0], theme='crm',
 cap_ml='പ്രൊമോട്ടർമാർക്ക് ഓപ്ഷൻ ലഭിക്കുന്നതിന്റെ വ്യവസ്ഥകൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്ത് സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='What are the conditions for promoters to get options? Comment your questions below.',
 cap_mg='Promotermaurku option labhikkunna vyavasthakal enthokkeyanu? Comment cheythu samshayangal chodikku.')

duo('esd169', 'first_hires', 'A', 'office', 'വാട്സാപ്പിൽ ഓഫർ കൊടുത്താൽ\nഅത് നടക്കുമോ?', [('A', 'wide', 'രാഹുലേ, വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഓപ്ഷൻ തരാം എന്ന് പറഞ്ഞു രണ്ട് വർഷമായി.'), ('V', 'V', 'നേഹ, ഇത് വെച്ച് പിന്നീട് ലീഗൽ ആയി ഓപ്ഷൻ ചോദിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'വാട്സാപ്പ് വാഗ്ദാനത്തിന് നിയമപരമായ സാധുത ലഭിക്കണമെന്നില്ല.'), ('V', 'wide', 'സ്കീം രേഖകളും കൃത്യമായ ഗ്രാൻ്റ് ലെറ്ററും തന്നെ വേണം.')],
 'വാക്കുകൾ വിശ്വസിക്കാതെ\nരേഖകൾ കൃത്യമായി സൂക്ഷിക്കുക.', topics.CTAS['esop'][1], theme='new',
 cap_ml='വാട്സാപ്പ് വാഗ്ദാനങ്ങൾക്ക് നിയമപരമായ വിലയുണ്ടോ? ഈ റീൽ നിങ്ങളുടെ സംരംഭകനായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do WhatsApp promises hold legal value? Send this reel to your entrepreneur friend.',
 cap_mg='Whatsapp vagdanamkalukku niyamaparama vilayundo? EE reel ningalude samrambakananaya suhruthinu ayachu kodukku.')

duo('est170', 'key_hire', 'B', 'classroom', '3 കാര്യം:\nഓപ്ഷൻ നൽകും മുൻപ്', [('A', 'wide', 'ആദർശേ, കമ്പനിയിൽ ഓപ്ഷൻ നടപ്പാക്കാൻ ഉദ്ദേശിക്കുന്നുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ബോർഡ് മീറ്റിംഗും സ്പെഷ്യൽ റെസല്യൂഷനും പാസാക്കണം.'), ('A', 'A', 'രണ്ടാമത് ഗ്രാൻ്റിനും വെസ്റ്റിംഗിനും ഒരു വർഷമെങ്കിലും കാക്കണം.'), ('V', 'wide', 'മൂന്നാമത് നികുതി ബാധ്യതകളെക്കുറിച്ച് വ്യക്തമായ ധാരണ വേണം.')],
 'ചട്ടങ്ങൾ പാലിച്ചു ചെയ്താൽ\nഭാവിയിൽ തടസ്സങ്ങൾ ഒഴിവാക്കാം.', topics.CTAS['esop'][0], theme='tip',
 cap_ml='ഓപ്ഷൻ നൽകും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What are the key things to know before granting options? Comment your questions below.',
 cap_mg='Option nalkum munpu arinjirikkenda pradhana karyangal enthokkeyanu? Ningalude samshayangal comment cheyyu.')


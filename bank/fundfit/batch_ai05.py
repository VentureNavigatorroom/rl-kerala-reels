# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd046', 'profitable_shop', 'A', 'office', 'ലോണോ ഇൻവെസ്റ്ററോ?\nഏതാണ് നല്ലത്?', [('A', 'wide', 'രാഹുലേ, സ്ഥിരമായി ലാഭമുള്ള ബിസിനസിന് പണം വേണം.'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്ററെ കൂട്ടിയാൽ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'ലാഭത്തിന്റെ വിഹിതം കൊടുത്തുകൊണ്ടേയിരിക്കണം.'), ('V', 'wide', 'പലിശ തീരും മുൻപ് ലാഭം പോകരുത്.')],
 'വളർച്ചയ്ക്ക് മുമ്പ്\nപണത്തിന്റെ വഴി നോക്കൂ', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ലാഭമുള്ള ബിസിനസിന് ലോണാണോ ഇൻവെസ്റ്ററാണോ നല്ലത്? പലിശയും ലാഭവിഹിതവും തമ്മിലുള്ള വ്യത്യാസം നോക്കാം.',
 cap_en="Loan or investor for a profitable business? Let's check interest versus profit share.",
 cap_mg='Labhamulla businessin loan aano investor aano nallathu? Palisayum labhavihithavum thammulla vyathyasam nokkaam.')

duo('ffd047', 'stock_credit', 'B', 'library', 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nഒളിഞ്ഞിരിക്കുന്ന ചെലവ്', [('A', 'wide', 'അനൂപേ, കടത്തിന് സ്റ്റോക്ക് എടുത്താൽ പ്രശ്നമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, സപ്ലൈയർ വിലയും ഡിസ്കൗണ്ടും നോക്കിയോ?'), ('A', 'A', 'വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ പലപ്പോഴും ലാഭമാണ്.'), ('V', 'wide', 'കണക്ക് കൂട്ടാതെ തീരുമാനം എടുക്കരുത്.')],
 'കടം വാങ്ങും മുൻപ്\nയഥാർത്ഥ ചെലവ് അറിയുക', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ഒളിഞ്ഞിരിക്കുന്ന ചെലവ് എന്താണെന്ന് അറിയാമോ? കണക്ക് കൂട്ടി നോക്കൂ.',
 cap_en="Do you know the hidden cost of buying stock on credit? Let's calculate it.",
 cap_mg='Kadamayi stock edukkumbol olinjirikkunna chilavu enthanennu ariyamoo? Kanakku kootti nokku.')

duo('ffd048', 'partnership_raise', 'A', 'rooftop', 'പാർട്ണർഷിപ്പ് ഫേമിന്\nഷെയർ കൊടുക്കാമോ?', [('A', 'wide', 'ശ്യാമേ, ഫേമിലേക്ക് പുതിയ പണം വേണം.'), ('V', 'V', 'ആര്യേ, ഇൻവെസ്റ്റർക്ക് ഷെയർ നൽകാൻ പറ്റുമോ?'), ('A', 'A', 'പാർട്ണർഷിപ്പിൽ ഷെയറുകൾ ഇല്ല.'), ('V', 'wide', 'LLP ആക്കിയാൽ മാത്രമേ സാധിക്കൂ.')],
 'നിയമപരമായ വഴി\nആദ്യം മനസ്സിലാക്കൂ', topics.CTAS['fundfit'][0], theme='new',
 cap_ml='പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയർ കൊടുത്ത് പണം വാങ്ങാൻ പറ്റുമോ? നിയമപരമായ വഴികൾ അറിയൂ.',
 cap_en='Can a partnership firm give shares and raise funds? Know the legal ways.',
 cap_mg='Partnership firmin share koduthu panam vaangan pattumo? Niyamaparaya vazhikal ariyoo.')

duo('ffd049', 'returnee_expand', 'B', 'beach', 'PMEGP ലോൺ കിട്ടാൻ\nഇപ്പോൾ കാത്തിരിക്കണോ?', [('A', 'wide', 'നിഖിലേ, പുതിയ യൂണിറ്റിന് PMEGP നോക്കുന്നുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, പോർട്ടലിൽ അപേക്ഷ ഇപ്പോൾ കിട്ടുമോ?'), ('A', 'A', 'പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ നിർത്തിവച്ചു.'), ('V', 'wide', 'മുദ്ര ലോണിനെക്കുറിച്ച് ബാങ്കിൽ ചോദിക്കൂ.')],
 'പ്രൊജക്റ്റ് റിപ്പോർട്ട്\nതയ്യാറാക്കി ബാങ്കുകളെ\nസമീപിക്കൂ', topics.CTAS['fundfit'][1], theme='faq',
 cap_ml='PMEGP ലോണിനായി ഇപ്പോൾ അപേക്ഷിക്കാൻ പറ്റുമോ? പുതിയ അറിയിപ്പുകൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ.',
 cap_en='Can you apply for a PMEGP loan right now? Check out the latest updates.',
 cap_mg='PMEGP loaninayi ippol abeshikkan pattumo? Puthiya ariyappukal enthanennu nokku.')

duo('fft050', 'direct_import', 'A', 'classroom', '3 കാര്യം:\nനേരിട്ട് ഇംപോർട്ട് ചെയ്യുമ്പോൾ', [('A', 'wide', 'ആദർശേ, പുറത്തുനിന്ന് സ്റ്റോക്ക് നേരിട്ട് വാങ്ങുന്നുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ഏത് രേഖയാണ് ആദ്യം വേണ്ടത്?'), ('A', 'A', 'IEC നമ്പർ നിർബന്ധമായും വേണം.'), ('V', 'wide', 'കസ്റ്റംസ് നിയമങ്ങളും ശ്രദ്ധിക്കണം.')],
 'ചെലവുകൾ അറിഞ്ഞ്\nവ്യാപാരം തുടങ്ങൂ', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='നേരിട്ട് ഇറക്കുമതി ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Three important things to keep in mind when importing directly.',
 cap_mg='Nerittu irakkumathi cheyumbol shraddhenda pradhanapetta moonu karyangal enthenkilum?')

duo('ffd051', 'stock_credit', 'A', 'metro', 'ഈടില്ലാത്ത ലോൺ\nCGTMSE വഴി എടുക്കാമോ?', [('A', 'wide', 'കിരണേ, സ്ഥാപനത്തിന് ജാമ്യമില്ലാതെ ലോൺ വേണം.'), ('V', 'V', 'അഞ്ജലീ, എങ്ങനെയാണ് ഇത് ലഭിക്കുന്നത്?'), ('A', 'A', 'അർഹമായ സ്ഥാപനങ്ങൾക്ക് ബാങ്കുകൾ നൽകും.'), ('V', 'wide', 'അനുമതി നൽകുന്നത് ബാങ്കാണ്.')],
 'ശരിയായ പദ്ധതികൾ\nതിരഞ്ഞെടുക്കുക', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='ഈടില്ലാത്ത ലോണുകൾക്കായി CGTMSE പദ്ധതി എങ്ങനെയാണ് പ്രയോജനപ്പെടുത്തുന്നത്? അറിയേണ്ട കാര്യങ്ങൾ.',
 cap_en='How to utilize the CGTMSE scheme for collateral-free loans. Things to know.',
 cap_mg='Eedillatha loanukalkayi CGTMSE padhathi eenganeyanu prayojanappeduthunnathu? Ariyenda karyangal.')

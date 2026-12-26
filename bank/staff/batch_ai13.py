# staff: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad079', 'staff_left', 'B', 'beach', 'ജോലി വിട്ട സ്റ്റാഫ്\nക്ലയന്റുകളെ കൊണ്ടുപോയാലോ?\nതടയാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, മാനേജർ ജോലി വിട്ടു, കൂടെ നമ്മുടെ പഴയ ക്ലയന്റുകളെയും കൊണ്ടുപോയി.'), ('V', 'V', 'ദിവ്യേ, കരാറിൽ നോൺ സോളിസിറ്റേഷൻ ക്ലോസ് ഉണ്ടോ എന്ന് നോക്കിയോ?'), ('A', 'A', 'ജോലിയിലുള്ളപ്പോൾ ക്ലയന്റുകളെ മാറ്റുന്നത് തടയാൻ എഗ്രിമെന്റിൽ എഴുതാം.'), ('V', 'wide', 'പഴയ ജീവനക്കാർ ബിസിനസ് തകർക്കുന്നത് തടയാൻ കൃത്യമായ കരാർ വേണം.')],
 'ക്ലയന്റുകളെ സംരക്ഷിക്കാൻ\nകരാറിൽ എഴുതണം', topics.CTAS['staff'][0], theme='crm',
 cap_ml='ജീവനക്കാർ പോകുമ്പോൾ ക്ലയന്റുകളെയും കൂടെ കൊണ്ടുപോകുന്നത് എങ്ങനെ തടയാം? കരാറിൽ ഇതിനുള്ള ക്ലോസുകൾ ചേർക്കേണ്ടതുണ്ട്. സംശയങ്ങൾക്ക് STAFF എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How to prevent staff from taking your clients when they leave? You need specific non-solicitation clauses in your agreement. Comment STAFF for doubts.',
 cap_mg='Staff pokumbol clientsine koode kondupokathe engane thadayam? Agreementil ithinu clauses venam. Samshayangalkku STAFF ennu comment cheyyu.')

duo('sad080', 'tech_team', 'A', 'home', 'ഡെവലപ്പർ പോയാൽ\nസോഫ്റ്റ്\u200cവെയർ കോഡ്\nകമ്പനിക്ക് കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, ഡെവലപ്പർ ജോലി വിട്ടു, പക്ഷേ എഴുതിയ കോഡ് തരാൻ തയ്യാറല്ല.'), ('V', 'V', 'സ്നേഹേ, അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ഐപി അസൈൻമെന്റ് ക്ലോസ് ഉണ്ടായിരുന്നോ?'), ('A', 'A', 'ജോലി സമയത്ത് ചെയ്യുന്നതെല്ലാം കമ്പനിയുടെ സ്വന്തമാണെന്ന് എഴുതി വെക്കണം.'), ('V', 'wide', 'കോഡും ഡാറ്റയും അക്കൗണ്ടുകളും തിരികെ വാങ്ങാൻ കരാർ സഹായിക്കും.')],
 'ഐപി കമ്പനിയുടേതാണ്\nഎന്ന് ഉറപ്പാക്കണം', topics.CTAS['staff'][1], theme='new',
 cap_ml='നിങ്ങളുടെ കമ്പനിയിൽ ഡെവലപ്പർമാർ ചെയ്യുന്ന ജോലിയുടെ അവകാശം ആർക്കാണ്? അത് കമ്പനിയുടെ സ്വന്തമാണെന്ന് കരാറിൽ വ്യക്തമാക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് OFFERLETTER എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Who owns the code written by your developers? Ensure your staff agreement assigns all IP to the company. Comment OFFERLETTER for more details.',
 cap_mg='Ningale companyil developers cheyyunna joliyude avakasham aarkkanu? Ithu companyudethu aanennu kararoil ezhuthanam. Ariyan OFFERLETTER ennu comment cheyyu.')

duo('sad082', 'consultant_intern', 'A', 'library', 'ഫ്രീലാൻസർക്കും\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nനൽകേണ്ടതുണ്ടോ?', [('A', 'wide', 'അനൂപേ, ഡിസൈൻ ചെയ്യുന്ന ഫ്രീലാൻസർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അവർക്ക് കൺസൾട്ടന്റ് എഗ്രിമെന്റ് ആണ് നൽകേണ്ടത്, ലെറ്റർ അല്ല.'), ('A', 'A', 'ചെയ്യേണ്ട ജോലിയും അത് കഴിഞ്ഞുള്ള അവകാശങ്ങളും അതിൽ വേണം.'), ('V', 'wide', 'സ്റ്റാഫും കൺസൾട്ടന്റും തമ്മിലുള്ള വ്യത്യാസം കരാറിൽ ഉണ്ടാകണം.')],
 'ഫ്രീലാൻസർക്ക് വേണ്ടത്\nകൺസൾട്ടന്റ് എഗ്രിമെന്റ്', topics.CTAS['staff'][1], theme='new',
 cap_ml='ഫ്രീലാൻസർമാരുമായി കരാറിൽ ഏർപ്പെടുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെ? അപ്പോയിന്റ്മെന്റ് ലെറ്ററിന് പകരം കൺസൾട്ടന്റ് എഗ്രിമെന്റ് ആണ് വേണ്ടത്. OFFERLETTER എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What to keep in mind when hiring freelancers? Use a consultant agreement instead of an appointment letter. Comment OFFERLETTER for info.',
 cap_mg='Freelancersumayi kararil erppedumbol sradhikkyuka. Appointment letterinu pakaram consultant agreement aanu vendathu. Ariyan OFFERLETTER ennu comment cheyyu.')

duo('sad083', 'staff_left', 'A', 'rooftop', 'രണ്ട് വർഷം\nമറ്റൊരിടത്ത് ജോലി\nചെയ്യാൻ പാടില്ലേ?', [('A', 'wide', 'ശ്യാമേ, ജോലി വിട്ടാൽ അടുത്ത രണ്ട് വർഷം ഈ ഫീൽഡിൽ നിൽക്കരുതെന്ന് കരാറിൽ ഉണ്ട്.'), ('V', 'V', 'ആര്യേ, ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ട് സെക്ഷൻ 27 പ്രകാരം ഇത് നടപ്പിലാക്കാൻ പ്രയാസമാണ്.'), ('A', 'A', 'ജോലിക്ക് ശേഷമുള്ള നോൺ കോംപീറ്റ് ക്ലോസുകൾ കോടതി തള്ളിക്കളയാറുണ്ട്.'), ('V', 'wide', 'രഹസ്യങ്ങളും ഡാറ്റയും സംരക്ഷിക്കാനാണ് കൂടുതൽ ശ്രദ്ധിക്കേണ്ടത്.')],
 'ഈ വീഡിയോ\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['staff'][0], theme='crm',
 cap_ml='ജോലി വിട്ട ശേഷം മറ്റൊരു സ്ഥാപനത്തിൽ പോകുന്നത് തടയാൻ കഴിയുമോ? നോൺ കോംപീറ്റ് ക്ലോസുകളുടെ നിയമസാധുത അറിഞ്ഞിരിക്കണം. ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you stop an employee from joining a competitor after they leave? Understand the validity of non-compete clauses. Send this to a friend starting a business.',
 cap_mg='Joli vitta shesham mattoru sthapanathil pokunnathu thadayan pattumo? Non-compete clause kurichu ariyanam. Business thudangunna suhruthinu ithu ayachu kodukku.')

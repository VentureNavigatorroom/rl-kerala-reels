# sk: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md091', 'idea_stage', 'A', 'office', 'ഐഡിയ ഗ്രാന്റ് പണം\nഎന്തുകൊണ്ട് വൈകുന്നു?', [('A', 'wide', 'രാഹുലേ, എനിക്ക് അപ്രൂവൽ കിട്ടിയ ഗ്രാന്റ് പണം അക്കൗണ്ടിൽ വന്നില്ല.'), ('V', 'V', 'നേഹ, പോർട്ടലിൽ യുണീക്ക് ID ചേർത്തോ?'), ('A', 'A', 'കമ്പനി രജിസ്റ്റർ ചെയ്ത് KSUM യുണീക്ക് ID കൊടുത്താലേ പണം തരൂ.'), ('V', 'wide', 'ഐഡിയ പോരാ, ബാങ്ക് അക്കൗണ്ടിലേക്ക് എത്തുമ്പോൾ യുണീക്ക് ID വേണം.')],
 'യുണീക്ക് ID വേണം\nപണം എത്താൻ', topics.CTAS['sk'][0], theme='crm',
 cap_ml='ഐഡിയ ഗ്രാന്റ് അംഗീകാരം കിട്ടിയാലും പണം അക്കൗണ്ടിൽ എത്താൻ കമ്പനി രജിസ്ട്രേഷനും KSUM യുണീക്ക് ID യും വേണം. ഇത് പോർട്ടലിൽ അപ്\u200cഡേറ്റ് ചെയ്ത ശേഷം മാത്രമേ ഗ്രാന്റ് തുക കൈമാറൂ. നിങ്ങളുടെ അപേക്ഷയിൽ ഇത് പൂർത്തിയാക്കിയോ?',
 cap_en='Even if your idea grant gets approved, money reaches the account only after incorporation and adding your KSUM Unique ID. Complete these steps on the startup portal. Is your ID updated?',
 cap_mg='Idea grant approval kittiyalum panam account-il ethaan company registration-um KSUM Unique ID-yum venam. Ithu portal-il update cheytho?')

duo('md092', 'kerala_registered', 'B', 'home', 'KSUM ഗ്രാന്റിന് മറ്റ്\nസംസ്ഥാന കമ്പനി മതിയോ?', [('A', 'wide', 'അരുണേ, ബാംഗ്ലൂരിൽ രജിസ്റ്റർ ചെയ്ത കമ്പനിക്ക് KSUM ഗ്രാന്റ് കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, ഇവിടുത്തെ പോർട്ടലിൽ അപ്ലൈ ചെയ്യാൻ പറ്റുമ്പോഴോ?'), ('A', 'A', 'കമ്പനി കേരളത്തിൽ രജിസ്റ്റർ ചെയ്തതാണെന്ന് ഉറപ്പാക്കണം.'), ('V', 'wide', 'കേരളത്തിലെ വിലാസം ഉണ്ടെങ്കിൽ മാത്രമേ ആനുകൂല്യങ്ങൾ കിട്ടൂ.')],
 'കേരളത്തിൽ രജിസ്ട്രേഷൻ\nനിർബന്ധമാണ്', topics.CTAS['sk'][0], theme='faq',
 cap_ml='കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ വഴിയുള്ള ഗ്രാന്റുകൾക്കും ആനുകൂല്യങ്ങൾക്കും കമ്പനി കേരളത്തിൽ രജിസ്റ്റർ ചെയ്തതായിരിക്കണം. വിദേശത്തോ മറ്റ് സംസ്ഥാനങ്ങളിലോ ഉള്ള രജിസ്ട്രേഷൻ ഇതിന് പ്രാബല്യത്തിലാകില്ല. നിങ്ങളുടെ കമ്പനി കേരളത്തിലാണോ രജിസ്റ്റർ ചെയ്തത്?',
 cap_en='To access KSUM grants and schemes, the business must be registered in Kerala. Registrations in other states will not qualify. Where is your startup registered?',
 cap_mg='KSUM grants labhikkaan company Kerala-yil register cheythathaayirikkanam. Mattu samsthanangalile registration pattilla. Ningalude startup ivide aano register cheythath?')

duo('md093', 'women_founder', 'B', 'rooftop', 'KSUM ഗ്രാന്റ് മുഴുവൻ\nഒരുമിച്ച് കിട്ടില്ലേ?', [('A', 'wide', 'ശ്യാമേ, ഗ്രാന്റ് തുക മുഴുവൻ ഒറ്റത്തവണയായി ബാങ്കിൽ വരില്ലേ?'), ('V', 'V', 'ആര്യേ, ഘട്ടങ്ങളായിട്ട് അല്ലേ പണം റിലീസ് ചെയ്യുക?'), ('A', 'A', 'റിപ്പോർട്ടും ചെലവ് സർട്ടിഫിക്കറ്റും കൊടുത്ത ശേഷമേ അടുത്ത പങ്ക് തരൂ.'), ('V', 'wide', 'ഓരോ ഘട്ടവും കൃത്യമായി പൂർത്തിയാക്കിയാലേ ബാക്കി തുക കിട്ടൂ.')],
 'റിലീസ് ഘട്ടങ്ങളായി\nമാത്രം', topics.CTAS['sk'][0], theme='new',
 cap_ml='KSUM ഇന്നൊവേഷൻ ഗ്രാന്റുകൾ ഘട്ടങ്ങളായിട്ടാണ് കൈമാറുന്നത്. ആദ്യ ഗഡു ലഭിച്ച ശേഷം റിപ്പോർട്ടും സർട്ടിഫിക്കറ്റും സമർപ്പിച്ചാലേ ബാക്കി തുക റിലീസ് ചെയ്യൂ. ഈ വിവരം അറിഞ്ഞിരുന്നോ?',
 cap_en='KSUM innovation grants are disbursed in tranches. The remaining funds are released only after submitting an interim report and utilization certificate. Did you know this process?',
 cap_mg='KSUM innovation grants ghattangalayi maathramaanu labhikka. Interim report-um utilisation certificate-um koduthaale baaki panam kittoo. Ee karyam ariyaamairunno?')

duo('md094', 'returnee', 'B', 'metro', 'സീഡ് ഫണ്ട് എന്നാൽ\nസൗജന്യ ഗ്രാന്റാണോ?', [('A', 'wide', 'കിരണേ, KSUM നൽകുന്ന സീഡ് ഫണ്ട് തിരിച്ചു കൊടുക്കേണ്ടേ?'), ('V', 'V', 'അഞ്ജലീ, ഇത് ഗ്രാന്റ് അല്ലേ, പിന്നെന്തിനാ കൊടുക്കുന്നത്?'), ('A', 'A', 'KSUM സീഡ് ഫണ്ട് ഗ്രാന്റല്ല, കുറഞ്ഞ പലിശയിലെ സോഫ്റ്റ് ലോണാണ്.'), ('V', 'wide', 'തിരിച്ചു നൽകേണ്ട വായ്പയാണെന്ന് ഓർത്ത് വേണം അപേക്ഷിക്കാൻ.')],
 'പ്രവാസി സുഹൃത്തിന്\nഇത് അയക്കൂ', topics.CTAS['sk'][0], theme='faq',
 cap_ml='KSUM നൽകുന്ന സീഡ് ഫണ്ട് എന്നത് തിരിച്ചു അടക്കേണ്ട സോഫ്റ്റ് ലോൺ ആണ്. ഇതൊരു സൌജന്യ ഗ്രാന്റല്ല എന്ന് മനസ്സിലാക്കി വേണം പദ്ധതി തയ്യാറാക്കാൻ. നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസി സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='KSUM seed fund is a soft loan that needs to be repaid, not a free grant. Plan your cash flow accordingly before applying. Share this with your NRI friend planning a startup in Kerala.',
 cap_mg='KSUM seed fund ennath thirichu adakkenda soft loan aanu, grant alla. Gulf-il ninnu vannu startup thudangan ulla friend-nu ithu ayachu kodukkoo.')

duo('md096', 'idea_stage', 'A', 'library', 'ഗ്രാന്റ് തുകയിൽ നിന്ന്\nശമ്പളം എടുക്കാമോ?', [('A', 'wide', 'അനൂപേ, ഗ്രാന്റ് പണം ഉപയോഗിച്ച് സ്ഥാപകന് ശമ്പളം കൊടുക്കാമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഓഫീസ് വാടക കൊടുക്കാൻ ആ പണം എടുക്കാലോ?'), ('A', 'A', 'KSUM ഗ്രാന്റിൽ നിന്ന് ശമ്പളമോ ഓഫീസ് വാടകയോ നൽകാൻ പാടില്ല.'), ('V', 'wide', 'അനുവാദമുള്ള കാര്യങ്ങൾക്ക് മാത്രം ഗ്രാന്റ് പണം ചെലവാക്കുക.')],
 'ശമ്പളത്തിനും വാടകയ്ക്കും\nഗ്രാന്റ് ഇല്ല', topics.CTAS['sk'][0], theme='new',
 cap_ml='KSUM അനുവദിക്കുന്ന ഇന്നൊവേഷൻ ഗ്രാന്റുകൾ ഉപയോഗിച്ച് സ്ഥാപകരുടെ ശമ്പളമോ ഓഫീസ് വാടകയോ നൽകാൻ അനുവാദമില്ല. ഉൽപ്പന്ന വികസനത്തിനും മറ്റ് അംഗീകൃത ചെലവുകൾക്കും മാത്രമേ ഇത് ഉപയോഗിക്കാവൂ. ഈ നിയമം ശ്രദ്ധിച്ചിരുന്നോ?',
 cap_en='KSUM innovation grant funds cannot be used to pay founder salaries or office rent. They are strictly meant for product development and approved expenses. Did you check the usage rules?',
 cap_mg='KSUM grant panam upayogichu founder salary-o office rent-o kodukkaan pattilla. Product development-nu maathrame upayogikkaavoo. Ee rule ariyaamo?')

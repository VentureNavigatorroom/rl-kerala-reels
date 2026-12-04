# sk: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md067', 'kerala_registered', 'A', 'metro', 'ഗ്രാന്റ് പണം കിട്ടിയില്ലേ?\nഈ 2 കാര്യം നോക്കൂ!', [('A', 'wide', 'കിരണേ, ഗ്രാന്റ് സെലക്ഷൻ കിട്ടിയിട്ടും പണം അക്കൗണ്ടിൽ വന്നില്ലല്ലോ!'), ('V', 'V', 'അഞ്ജലീ, DPIIT അംഗീകാരവും MCA യിൽ ആക്ടീവ് സ്റ്റാറ്റസും ഉണ്ടോ?'), ('A', 'A', 'ഇല്ല, അത് പരിശോധിച്ചിട്ടില്ല.'), ('V', 'wide', 'ഇവ രണ്ടും ഇല്ലാതെ KSUM പണം റിലീസ് ചെയ്യില്ല.')],
 'പേപ്പർ വർക്ക് പ്രധാനം,\nഗ്രാന്റ് ഉറപ്പാക്കൂ.', topics.CTAS['sk'][1], theme='crm',
 cap_ml='KSUM ഗ്രാന്റുകളും സീഡ് ഫണ്ടും ലഭിക്കാൻ കമ്പനിക്ക് DPIIT അംഗീകാരവും MCA യിൽ ആക്ടീവ് സ്റ്റാറ്റസും ഉണ്ടായിരിക്കണം. ഈ നിബന്ധനകൾ പൂർത്തിയാക്കാതെ ഗ്രാന്റ് പണം ലഭിക്കില്ല. സംശയങ്ങൾക്ക് GRANT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='To receive KSUM grants, your private limited or LLP startup must have DPIIT recognition and Active status at MCA. Ensure your compliance is up to date. Comment GRANT for details.',
 cap_mg='KSUM grant kittan DPIIT recognition-um MCA-yil Active status-um kattayamanu. Ithu illenkil cash rleasaakilla. Kooduthal ariyan GRANT enn comment cheyyu.')

duo('md068', 'women_founder', 'B', 'library', 'ഗ്രാന്റ് ഒറ്റത്തവണയായി കിട്ടില്ല!\nഘട്ടം ഘട്ടമായി പണം', [('A', 'wide', 'അനൂപേ, KSUM ഗ്രാന്റ് തുക മുഴുവൻ ഒറ്റയടിക്ക് കിട്ടുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, പണം ഗഡുക്കളായാണ് അനുവദിക്കുന്നത്.'), ('A', 'A', 'ആദ്യ ഗഡുവിന് ശേഷം റിപ്പോർട്ടും സർട്ടിഫിക്കറ്റും നൽകണം.'), ('V', 'wide', 'വ്യവസ്ഥകൾ മനസ്സിലാക്കി അപേക്ഷിക്കൂ.')],
 'റിപ്പോർട്ട് കൃത്യമാക്കൂ,\nഅടുത്ത ഗഡു വാങ്ങൂ.', topics.CTAS['sk'][0], theme='new',
 cap_ml='KSUM ഇന്നൊവേഷൻ ഗ്രാന്റുകൾ ഗഡുക്കളായാണ് വിതരണം ചെയ്യുന്നത്. ആദ്യ ഗഡു ലഭിച്ച ശേഷം ഇടക്കാല റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും സമർപ്പിച്ചാൽ മാത്രമേ അടുത്ത ഗഡു ലഭിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് KSUM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='KSUM innovation grants are paid in tranches. The second installment is released only after submitting an interim report and utilization certificate. Comment KSUM to get guidance.',
 cap_mg='KSUM innovation grants tranches aayanu tharunnathu. Report-um utilization certificate-um koduthale baaki cash kittu. Kooduthal ariyan KSUM enn comment cheyyu.')

duo('md069', 'campus', 'B', 'classroom', 'വാടക കൊടുക്കാൻ ഗ്രാന്റോ?\nശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും!', [('A', 'wide', 'ആദർശേ, ഗ്രാന്റ് പണം ഉപയോഗിച്ച് ഓഫീസിലെ വാടക കൊടുക്കാമോ?'), ('V', 'V', 'നിമ്മീ, ഒരിക്കലുമില്ല, ഗ്രാന്റ് ഫണ്ട് അതിന് ഉപയോഗിക്കാൻ പാടില്ല.'), ('A', 'A', 'സ്ഥാപകരുടെ ശമ്പളത്തിനും ഈ പണം എടുക്കരുത്.'), ('V', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞ് ഫണ്ട് ചെലവാക്കൂ.')],
 'ഫണ്ട് ശരിയായി വാഴാം,\nനിയമം തെറ്റിക്കരുത്.', topics.CTAS['sk'][1], theme='faq',
 cap_ml='KSUM ഗ്രാന്റുകൾ സ്ഥാപകരുടെ ശമ്പളത്തിനായോ കെട്ടിട വാടകയ്ക്കായോ ഉപയോഗിക്കാൻ അനുവാദമില്ല. ഗ്രാന്റിന്റെ അനുവദനീയമായ ഉപയോഗങ്ങളെക്കുറിച്ച് കൂടുതൽ അറിയാൻ GRANT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='KSUM grants cannot be used to pay founder salaries or office rent. Strictly follow the expenditure guidelines. Comment GRANT for help.',
 cap_mg='KSUM grant cash founder salary-kkaya visual rent-ino upayogikkan paadilla. Rules ariyathathu abhadhamakum. Kooduthal ariyan GRANT enn comment cheyyu.')

duo('md070', 'returnee', 'A', 'rooftop', 'സ്വന്തം കൈയിൽ നിന്നും കാശ്?\nഗ്രാന്റിന് മാർജിൻ മണി!', [('A', 'wide', 'ശ്യാമേ, KSUM ഗ്രാന്റ് കിട്ടിയാൽ സ്വന്തം കാശ് ഇറക്കേണ്ടി വരുമോ?'), ('V', 'V', 'ആര്യേ, ഉണ്ട്, മാർജിൻ മണി സ്ഥാപകൻ തന്നെ കണ്ടെത്തണം.'), ('A', 'A', 'ഐഡിയയിൽ 10% മുതൽ സ്കെയിൽ-അപ്പിൽ 50% വരെ വേണം.'), ('V', 'wide', 'സ്വന്തം വിഹിതം മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക.')],
 'സ്വന്തം വിഹിതം കരുതൂ,\nബിസിനസ് ഉയർത്തൂ.', topics.CTAS['sk'][0], theme='new',
 cap_ml='KSUM ഗ്രാന്റുകൾക്ക് സ്ഥാപകന്റെ സ്വന്തം മാർജിൻ മണി ആവശ്യമാണ്. ഐഡിയ ഗ്രാന്റിന് 10 ശതമാനവും സ്കെയിൽ-അപ്പിന് 50 ശതമാനവും വരെയുമാണ് സ്വന്തം വിഹിതം വേണ്ടത്. സംശയങ്ങൾക്ക് KSUM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="KSUM innovation grants require founder's margin money, ranging from 10% for idea grant up to 50% for scale-up. Prepare your budget accordingly. Comment KSUM for details.",
 cap_mg='KSUM grants-inu founder-ante swantham margin money venam. 10% muthal 50% vare margin money kandethanam. Kooduthal ariyan KSUM enn comment cheyyu.')

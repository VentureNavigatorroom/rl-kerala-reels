# jobsafe: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd028', 'pf_missing', 'A', 'metro', 'ജീവനക്കാരുടെ PF\nപാസ്ബുക്കിൽ കാണാനില്ലേ?', [('A', 'wide', 'കിരണേ, ജീവനക്കാരുടെ PF ശമ്പളത്തിൽ നിന്ന് പിടിച്ചു, പക്ഷേ കാണാനില്ല.'), ('V', 'V', 'അഞ്ജലീ, അതെന്താ പാസ്ബുക്കിൽ പണം വരാത്തത്?'), ('A', 'A', 'കമ്പനി തുക അടയ്ക്കാതിരുന്നാൽ EPFO പോർട്ടലിൽ പരാതി നൽകാം.'), ('V', 'wide', 'ശമ്പളം പിടിച്ചാൽ കൃത്യമായി അടയ്ക്കേണ്ടത് തൊഴിലുടമയുടെ ചുമതലയാണ്.')],
 'PF തുക കൃത്യമായി\nപാസ്ബുക്കിൽ പരിശോധിക്കൂ', topics.CTAS['jobsafe'][1], theme='faq',
 cap_ml='ശമ്പളത്തിൽ നിന്ന് ജീവനക്കാരുടെ PF പിടിച്ചാൽ അത് സമയത്തിന് EPFO-യിൽ അടയ്ക്കണം. ഉദ്യോഗസ്ഥർക്ക് UAN ഉപയോഗിച്ച് പാസ്ബുക്കിൽ ഇത് പരിശോധിക്കാം. പാസ്ബുക്കിൽ പണം വന്നില്ലെങ്കിൽ എന്ത് ചെയ്യണം എന്നറിയാമോ?',
 cap_en='If PF is deducted from employee salary, the employer must deposit it on time. Employees can check their passbook via UAN. Did you face any PF deposit issues?',
 cap_mg='Jeevanakkaarute PF thuka samayathinnu atakkathirunnal EPFO portalil complaint cheyyaam. Ningalkku ithu anubhavam undo?')

duo('jsd029', 'employer_fix', 'B', 'office', 'രാജി വെച്ചയാളുടെ ശമ്പളം\n2 ദിവസത്തിൽ നൽകണം?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് രാജി വെച്ചാൽ അവസാന ശമ്പളം എന്ന് നൽകണം?'), ('V', 'V', 'നേഹ, അടുത്ത മാസത്തെ ശമ്പള ദിനത്തിൽ കൊടുത്താൽ പോരേ?'), ('A', 'A', 'പോരാ, ജോലി നിയമപ്രകാരം 2 പ്രവർത്തി ദിവസത്തിനകം നൽകണം.'), ('V', 'wide', 'അവസാന കണക്കുതീർക്കൽ കൃത്യസമയത്ത് നടത്തി പ്രശ്നം ഒഴിവാക്കാം.')],
 'അവസാന സെറ്റിൽമെന്റ്\nരണ്ടു ദിവസത്തിനകം തീർക്കൂ', topics.CTAS['jobsafe'][1], theme='new',
 cap_ml='സ്ഥാപനത്തിൽ നിന്ന് രാജി വെച്ച് പോകുന്ന ജീവനക്കാരുടെ അവസാന ശമ്പള കുടിശ്ശിക രണ്ട് പ്രവർത്തി ദിവസത്തിനകം നൽകണമെന്ന് നിയമത്തിൽ പറയുന്നു. ഇത് വലിയ നിയമപ്രശ്നങ്ങൾ ഒഴിവാക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിൽ സെറ്റിൽമെന്റ് നിയമം പാലിക്കുന്നുണ്ടോ?',
 cap_en="Under the wages code, full and final settlement must be cleared within two working days of an employee's exit. This helps avoid potential legal disputes. How do you handle exit settlements?",
 cap_mg='Jeevanakkaran raaji vechayaal 2 working days-nakan full and final settlement nalkanam. Ithu ariyamaayirunno?')

duo('jsd030', 'job_seeker', 'B', 'library', 'ഒറിജിനൽ സർട്ടിഫിക്കറ്റ്\nകമ്പനി വാങ്ങിവെക്കാമോ?', [('A', 'wide', 'അനൂപേ, ജോലിയിൽ ചേരുമ്പോൾ ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് നൽകുന്നത് സുരക്ഷിതമാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അവർ സൂക്ഷിക്കാൻ വാങ്ങിവെച്ചതാണ്, കുഴപ്പമുണ്ടോ?'), ('A', 'A', 'രസീത് ഇല്ലാതെ ഒറിജിനൽ നൽകരുത്, അത് വലിയ റിസ്കാണ്.'), ('V', 'wide', 'രേഖകൾ വാങ്ങി വെക്കുന്നത് ജോലി അന്വേഷിക്കുന്നവർക്ക് സൂചനയാണ്.')],
 'രസീത് ഇല്ലാതെ\nഒറിജിനൽ കൊടുക്കരുത്', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='ജോലിയിൽ ചേരുമ്പോൾ രസീത് ഇല്ലാതെ ഒറിജിനൽ സർട്ടിഫിക്കറ്റുകൾ കമ്പനിയിൽ നൽകുന്നത് ഒഴിവാക്കുക. ഔദ്യോഗിക തെളിവില്ലാതെ രേഖകൾ കൈമാറുന്നത് സുരക്ഷിതമല്ല. നിങ്ങൾ ഇതുവരെ സർട്ടിഫിക്കറ്റ് നൽകിയിട്ടുണ്ടോ?',
 cap_en='Never submit original certificates without a written receipt when joining a job. Unverifiable retention is a red flag. Have you ever been asked for originals?',
 cap_mg='Written receipt illathe original certificates nadutharuthe. Ithu ariyamaayirunno?')

duo('jsd031', 'fresher_offer', 'B', 'rooftop', 'ജോലി തരാൻ\nആദ്യം പണം ചോദിച്ചോ?', [('A', 'wide', 'ശ്യാമേ, ഓഫർ ലഭിക്കാൻ ആദ്യം പണം നൽകണം എന്ന് പറഞ്ഞു.'), ('V', 'V', 'ആര്യേ, അയ്യോ, ജോലി കിട്ടാൻ മുൻകൂട്ടി പണം നൽകേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഇല്ല, പണം ആവശ്യപ്പെടുന്നത് തട്ടിപ്പിന്റെ പ്രധാന സൂചനയാണ്.'), ('V', 'wide', 'കമ്പനിയുടെ വിവരങ്ങൾ വെരിഫൈ ചെയ്ത ശേഷം മാത്രം മുന്നോട്ട് പോകുക.')],
 'ജോലിക്ക് പണം\nചോദിച്ചാൽ മാറിയിരിക്കൂ', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ജോലി നൽകാനായി മുൻകൂട്ടി പണം ആവശ്യപ്പെടുന്നത് വ്യാജ ഓഫറുകളുടെ സൂചനയാണ്. കമ്പനിയുടെ വിവരങ്ങൾ വ്യക്തമായി പരിശോധിച്ച് ഉറപ്പാക്കുക. ഇത്തരം അനുഭവങ്ങൾ നിങ്ങൾക്ക് ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='Asking for money to give a job is a major red flag. Always verify company details before accepting an offer. Have you encountered such job offers?',
 cap_mg='Joli kittan aadyam panam chodhichal sradhikuka. Ee reel joli thedunna koottukaaranu ayakkoo.')

duo('jsd032', 'bond_clause', 'A', 'home', 'കമ്പനി വിട്ടാൽ\nവലിയ ബോണ്ട് തുക തരണോ?', [('A', 'wide', 'അരുണേ, കമ്പനിയുടെ ബോണ്ട് തുക മുഴുവൻ കൊടുക്കേണ്ടി വരുമോ?'), ('V', 'V', 'സ്നേഹേ, അവർ പരിശീലനത്തിന് വലിയ തുകയാണോ ചെലവാക്കിയത്?'), ('A', 'A', 'യഥാർത്ഥ ട്രെയിനിംഗ് ചെലവ് മാത്രമേ നിയമപരമായി നിലനിൽക്കൂ.'), ('V', 'wide', 'അല്ലാതെ വലിയ പിഴയായി ചുമത്തുന്ന ബോണ്ടുകൾ സാധുവല്ല.')],
 'ഈ വീഡിയോ ജോലി മാറും\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ടുകൾ യഥാർത്ഥത്തിൽ കമ്പനി നടത്തുന്ന പരിശീലന ചെലവുമായി ബന്ധപ്പെട്ടതായിരിക്കണം. വലിയ തുക പിഴയായി ആവശ്യപ്പെടുന്നത് നിയമപരമായി നിലനിൽക്കില്ല. ഈ വീഡിയോ ജോലി മാറാൻ നിൽക്കുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Training bonds are generally valid only for the actual cost incurred on training, not as an unreasonable penalty. Send this to a friend who is changing jobs.',
 cap_mg='Training bond thuka njaayamaaya chilavukalkku maathrame nilanilkkulloo. Ee video joli maarunna koottukaaranu ayakkoo.')

duo('jst033', 'employer_fix', 'B', 'office', '3 കാര്യം:\nജീവനക്കാരുടെ PF ശരിയാക്കാം', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരുടെ PF തെറ്റില്ലാതെ കൈകാര്യം ചെയ്യാൻ 3 കാര്യങ്ങൾ നോക്കൂ.'), ('V', 'V', 'നേഹ, എന്തൊക്കെയാണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'അലവൻസ് ബേസിക് തുകയ്ക്ക് മുകളിൽ വന്നാൽ ശമ്പളത്തിൽ കൂട്ടണം.'), ('V', 'wide', 'കൃത്യമായ തീയതിയിൽ EPFO-യിൽ അടച്ച് തർക്കം ഒഴിവാക്കുക.')],
 'സ്റ്റാഫ് PF കണക്കുകൾ\nകൃത്യമായി പാലിക്കൂ', topics.CTAS['jobsafe'][1], theme='tip',
 cap_ml='സ്ഥാപനത്തിൽ ജീവനക്കാരുടെ PF നിയമപരമായി കൈകാര്യം ചെയ്യാൻ ശമ്പള ഘടന കൃത്യമാക്കുക. അലവൻസുകൾ നിയമാനുസൃതമായി നൽകുകയും തുക കൃത്യസമയത്ത് അടയ്ക്കുകയും വേണം. നിങ്ങളുടെ സ്ഥാപനത്തിലെ PF കാര്യങ്ങൾ കൃത്യമാണോ?',
 cap_en='To manage employee PF correctly, structure salaries within legal limits and ensure timely EPFO deposits. Is your business staying compliant with PF rules?',
 cap_mg='Jeevanakkaarute PF karyangal krithyamaayi nadathaan ee 3 karyangal sradhikku. Sansehangal undo?')


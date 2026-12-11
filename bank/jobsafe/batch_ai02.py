# jobsafe: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd020', 'employer_fix', 'A', 'office', '8 സ്റ്റാഫ്.\nഒരാൾക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nനൽകിയിട്ടില്ലേ?', [('A', 'wide', 'രാഹുലേ, പഴയ സ്റ്റാഫ് അല്ലേ, ലെറ്റർ ഒക്കെ എന്തിനാ എന്നായിരുന്നു എന്റെ വിചാരം.'), ('V', 'V', 'നേഹ, പുതിയ ലേബർ കോഡ് വന്നാൽ എല്ലാവർക്കും എഴുതി നൽകണം എന്ന് അറിയാമോ?'), ('A', 'A', 'റോൾ, ജോലി സമയം, പ്രൊബേഷൻ ഇതൊക്കെ അതിൽ കൃത്യമായി ഉണ്ടാകണം.'), ('V', 'wide', 'സിസ്റ്റം ശരിയാക്കിയാൽ ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'എല്ലാ സ്റ്റാഫിനും\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകാം', topics.CTAS['jobsafe'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകിയിട്ടുണ്ടോ? പുതിയ നിയമങ്ങൾ വരുമ്പോൾ ഇത് നിർബന്ധമാണ്. തർക്കങ്ങൾ ഒഴിവാക്കാൻ ഇന്ന് തന്നെ ഇത് ശരിയാക്കൂ.',
 cap_en='Are you issuing appointment letters to all employees? New labour codes make it essential to document roles and terms. Avoid future disputes by being systematic.',
 cap_mg='Ningalude business-ile staffinu appointment letter nalkiyittundo? Puthiya niyamangal varumbol ithu nirbandham aanu. Tharkkangal ozhivakkan innu thanne ithu shariyakkoo.')

duo('jsd021', 'fresher_offer', 'A', 'metro', 'ശമ്പളം കയ്യിൽ കിട്ടുമ്പോൾ\nഇത്രയേ ഉള്ളൂ?\nകാരണം ഇതാണ്', [('A', 'wide', 'കിരണേ, ഓഫർ ലെറ്ററിൽ കണ്ട തുകയല്ലല്ലോ അക്കൗണ്ടിൽ വന്നത്.'), ('V', 'V', 'അഞ്ജലീ, അലവൻസുകൾ ശമ്പളത്തിന്റെ പകുതിയിൽ കൂടിയാൽ അത് വേജസ് ആയി കൂട്ടും.'), ('A', 'A', 'അപ്പോൾ പിഎഫ് വിഹിതം കൂടും, കയ്യിൽ കിട്ടുന്ന തുക കുറയും.'), ('V', 'wide', 'ഓഫർ കിട്ടുമ്പോൾ തന്നെ സാലറി സ്പ്ലിറ്റ് ചോദിച്ചു മനസ്സിലാക്കണം.')],
 'സാലറി സ്പ്ലിറ്റ്\nനേരത്തെ ചോദിക്കാം', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='ഓഫർ ലെറ്ററിലെ തുകയും കയ്യിൽ കിട്ടുന്ന ശമ്പളവും തമ്മിൽ വ്യത്യാസമുണ്ടോ? അലവൻസുകൾ 50 ശതമാനത്തിൽ കൂടിയാൽ അത് വേജസിനെ ബാധിക്കും. ഓഫർ ചെക്ക് ചെയ്യൂ.',
 cap_en='Is your take-home pay different from the offer letter? If allowances exceed 50 percent, it impacts the wage calculation. Check your salary split early.',
 cap_mg='Offer letter-ile thukayum kayyil kittunna shambalavum thammil vyathyasamundo? Allowances 50 shathamanathil koodiyal ithu wages-ne badhikkum. Offer check cheyyoo.')

duo('jsd022', 'pf_missing', 'B', 'home', 'പിഎഫ് പിടിച്ചു.\nപക്ഷേ പാസ്ബുക്കിൽ\nപണം കാണാനില്ല!', [('A', 'wide', 'അരുണേ, ശമ്പളത്തിൽ നിന്ന് പണം കുറയ്ക്കുന്നുണ്ട്, പക്ഷേ യുഎഎൻ പോർട്ടലിൽ ഇല്ല.'), ('V', 'V', 'സ്നേഹേ, കമ്പനി പിടിച്ച പണം ഇപിഎഫ്ഒ ഓഫീസിൽ അടയ്ക്കാൻ വൈകിയിട്ടുണ്ടാകും.'), ('A', 'A', 'ഇങ്ങനെ വന്നാൽ കമ്പനിക്ക് പലിശയും പിഴയും അടയ്ക്കേണ്ടി വരും.'), ('V', 'wide', 'ആദ്യം എച്ച്ആറിനോട് ചോദിക്കൂ, അല്ലെങ്കിൽ പരാതി നൽകാം.')],
 'പിഎഫ് പാസ്ബുക്ക്\nഇടയ്ക്ക് പരിശോധിക്കാം', topics.CTAS['jobsafe'][1], theme='crm',
 cap_ml='ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിച്ചിട്ടും പാസ്ബുക്കിൽ കാണുന്നില്ലേ? ഇത് കൃത്യസമയത്ത് അടയ്ക്കാത്തത് കൊണ്ടാകാം. ഉടനെ എച്ച്ആറിനെ വിവരം അറിയിക്കൂ.',
 cap_en='PF deducted but not showing in your passbook? This happens if the deposit is delayed. Inform your HR or check the grievance portal immediately.',
 cap_mg='Salary-il ninnu PF pidichittum passbook-il kaanunnille? Ithu krithya samayathu adaykkathathu kondakam. Udane HR-ne vivaram ariyikkoo.')

duo('jsd023', 'bond_clause', 'A', 'library', 'ബോണ്ട് തുക\nമുഴുവൻ നൽകണോ?\nനിയമം പറയുന്നത്', [('A', 'wide', 'അനൂപേ, ജോലി വിടുമ്പോൾ ഒരു ലക്ഷം രൂപ ബോണ്ട് നൽകണം എന്നാണ് പറയുന്നത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, കമ്പനി നിങ്ങൾക്ക് നൽകിയ ട്രെയിനിംഗ് ചിലവ് മാത്രമേ ചോദിക്കാൻ കഴിയൂ.'), ('A', 'A', 'ഒരു പെനാൽറ്റി പോലെ വലിയ തുക ഈടാക്കാൻ നിയമപരമായി കഴിയില്ല.'), ('V', 'wide', 'യഥാർത്ഥ ചിലവ് എത്രയാണെന്ന് രേഖാമൂലം ചോദിക്കണം.')],
 'ട്രെയിനിംഗ് ചിലവ്\nമാത്രമേ നൽകേണ്ടൂ', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ട് എന്ന പേരിൽ വലിയ തുക നൽകേണ്ടി വരുമോ? യഥാർത്ഥ ട്രെയിനിംഗ് ചിലവ് മാത്രമേ കമ്പനിക്ക് ആവശ്യപ്പെടാൻ കഴിയൂ. നിയമം അറിഞ്ഞിരിക്കൂ.',
 cap_en='Do you have to pay a huge training bond? Legally, only the actual training cost can be recovered, not a heavy penalty. Know your rights.',
 cap_mg='Training bond enna peril valiya thuka nalkendi varumo? Yathartha training chilavu mathrame company-kku aavashyappadan kazhiyoo. Niyamam arinjirikkoo.')

duo('jsd024', 'job_seeker', 'A', 'beach', 'ജോലി വിട്ടു.\nപക്ഷേ ശമ്പളം\nതരാൻ വൈകുന്നു?', [('A', 'wide', 'നിഖിലേ, രാജി വെച്ചിട്ട് ഒരാഴ്ചയായി, സെറ്റിൽമെന്റ് ഒന്നും ആയില്ല.'), ('V', 'V', 'ദിവ്യേ, കോഡ് ഓൺ വേജസ് പ്രകാരം രണ്ട് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ നൽകണം.'), ('A', 'A', 'അവസാന ദിവസത്തെ ചെക്ക് ലിസ്റ്റ് എച്ച്ആർ പൂർത്തിയാക്കിയോ?'), ('V', 'wide', 'രണ്ട് ദിവസത്തിനുള്ളിൽ പണം നൽകണമെന്നത് നിയമമാണ്.')],
 'രണ്ട് ദിവസത്തിനുള്ളിൽ\nസെറ്റിൽമെന്റ് നൽകണം', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ജോലി വിട്ടാൽ ശമ്പളം എന്ന് കിട്ടും? കോഡ് ഓൺ വേജസ് പ്രകാരം രണ്ട് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ സെറ്റിൽമെന്റ് നൽകണം. ഇത് വൈകുന്നുണ്ടോ?',
 cap_en='Resigned but waiting for your final pay? Under the Code on Wages, the settlement must be paid within two working days of exit. Is yours delayed?',
 cap_mg='Joli vittal shambalam ennu kittum? Code on Wages prakaram randu pravruthi divasathinnullil settlement nalkanam. Ithu vaikunnundo?')

duo('jsd025', 'fresher_offer', 'A', 'classroom', 'ഈ വീഡിയോ\nജോലി തേടുന്ന\nകൂട്ടുകാരന് അയക്കൂ', [('A', 'wide', 'ആദർശേ, ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് ഓഫീസിൽ വെക്കണം എന്ന് പറയുന്നു.'), ('V', 'V', 'നിമ്മീ, രേഖാമൂലമുള്ള രസീത് ഇല്ലാതെ ഒറിജിനലുകൾ ഒരിടത്തും നൽകരുത്.'), ('A', 'A', 'കമ്പനി വിവരങ്ങൾ വെരിഫൈ ചെയ്യാൻ കഴിയുന്നില്ലെങ്കിൽ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'ജോലിക്ക് മുൻപ് പണം ചോദിക്കുന്നത് വലിയൊരു റെഡ് ഫ്ലാഗ് ആണ്.')],
 'ഇത് പുതിയ ജോലി\nനോക്കുന്നവർക്ക് അയക്കൂ', topics.CTAS['jobsafe'][0], theme='new',
 cap_ml='ജോലിക്ക് കയറുന്നതിന് മുൻപ് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഒറിജിനൽ സർട്ടിഫിക്കറ്റുകൾ നൽകുമ്പോൾ ജാഗ്രത വേണം. ഈ വീഡിയോ പുതിയ ജോലി നോക്കുന്നവർക്ക് അയക്കൂ.',
 cap_en='Watch out for these red flags before joining a new job. Never hand over originals without a receipt. Send this to someone looking for a job.',
 cap_mg='Jolikku kayarunnathinu munpu ee karyangal shraddhikkoo. Original certificates nalkumbol jagratha venam. Ee video puthiya joli nokkunnavarkku ayikkoo.')

duo('jst026', 'employer_fix', 'A', 'rooftop', '3 കാര്യം:\nസ്റ്റാഫ് മാനേജ്\u200cമെന്റ്\nസിസ്റ്റമാറ്റിക് ആക്കാം', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് വളരുമ്പോൾ എച്ച്ആർ കാര്യങ്ങൾ കുഴപ്പമാകുന്നു.'), ('V', 'V', 'ആര്യേ, എല്ലാവർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്ററും പേഴ്സണൽ ഫയലും ഉണ്ടാക്കുക.'), ('A', 'A', 'പിഎഫ്, ശമ്പളം എന്നിവയ്ക്ക് ഒരു ഫിക്സഡ് ഡേറ്റ് കലണ്ടറിൽ വെക്കുക.'), ('V', 'wide', 'കൃത്യമായ സിസ്റ്റം ഉണ്ടെങ്കിൽ വിശ്വാസവും വളർച്ചയും കൂടും.')],
 'എച്ച്ആർ പ്രോസസ്\nസിസ്റ്റമാറ്റിക് ആക്കാം', topics.CTAS['jobsafe'][1], theme='tip',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിലെ എച്ച്ആർ പ്രോസസ് എങ്ങനെ മെച്ചപ്പെടുത്താം? ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ സിസ്റ്റം ശരിയാക്കാം. പിഎഫ് ചെക്ക് ചെയ്യാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='How can you make your HR process systematic? Follow these three steps to build trust and ensure compliance as you grow. Comment to check PF.',
 cap_mg='Ningalude business-ile HR process engane mechappadutham? Ee moonnu karyangal shraddhichal system shariyakkaam. PF check cheyyan comment cheyyoo.')


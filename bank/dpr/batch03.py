# dpr batch03.py (30 Nov, 04:17 slot): explainers (DSCR, CMA data, PMEGP), loan types, format, matching numbers, mistakes. Invented names and numbers.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTREPORT, CTA_DPR = topics.CTA_PROJECTREPORT, topics.CTA_DPR

duo('dpd201', 'term_loan', 'A', 'office', 'ബാങ്ക് മാനേജർ:\n"DSCR എത്ര?"\nഞാൻ: "എന്ത്?"', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് DSCR എത്രയാണെന്ന് ചോദിച്ചു. അതെന്താ?'), ('V', 'V', 'നേഹേ, ഡെറ്റ് സർവീസ് കവറേജ് റേഷ്യോ. ലോൺ തിരിച്ചടയ്ക്കാൻ ബിസിനസിന് ശേഷിയുണ്ടോ എന്ന അളവ്.'), ('A', 'A', 'കണക്ക് എങ്ങനെ?'), ('V', 'V', 'തിരിച്ചടവിന് കിട്ടുന്ന വരുമാനത്തെ ആ വർഷത്തെ മാസത്തവണകളും പലിശയും കൊണ്ട് ഹരിക്കും.'), ('A', 'wide', 'അപ്പോൾ ഒന്നിൽ താഴെയായാൽ തവണ അടയ്ക്കാൻ കാശ് തികയില്ല.'), ('V', 'wide', 'വരുമാനം തവണയെ മൂടണം.')],
 'വരുമാനം\nതവണയെ മൂടണം', CTA_DPR,
 cap_ml='DSCR എന്നാൽ ഡെറ്റ് സർവീസ് കവറേജ് റേഷ്യോ: ബിസിനസിന്റെ വരുമാനം കൊണ്ട് ലോൺ തവണകൾ അടയ്ക്കാനാകുമോ എന്ന അളവ്. ബാങ്കുകൾ പ്രോജക്ട് റിപ്പോർട്ടിൽ ഇത് നോക്കാറുണ്ട്. നിങ്ങൾ ഇത് കണക്കാക്കിയിട്ടുണ്ടോ?',
 cap_en='DSCR means debt service coverage ratio: whether the business earns enough to pay its loan instalments and interest. Banks often look at it in a project report. Have you worked yours out?',
 cap_mg='DSCR ennaal debt service coverage ratio: businessinte varumaanam kondu loan thavanakal adaykkaan aakumo enna alavu. Banks project reportil ithu nokkaarundu. Ningal ithu kanakkaakkiyittundo?')

duo('dpd202', 'working_capital', 'B', 'classroom', 'ക്യാഷ് ക്രെഡിറ്റ്\nചോദിച്ചപ്പോൾ\nബാങ്ക്: "CMA ഡാറ്റ?"', [('A', 'wide', 'ആദർശേ, കടയിലെ സ്റ്റോക്കിന് ക്യാഷ് ക്രെഡിറ്റ് ചോദിച്ചു. ബാങ്ക് CMA ഡാറ്റ ചോദിക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, ക്രെഡിറ്റ് മോണിറ്ററിംഗ് അറേഞ്ച്മെന്റ്. ദൈനംദിന ആവശ്യത്തിനുള്ള പണം എത്ര വേണമെന്ന് കാണിക്കുന്ന കണക്കുകൾ.'), ('A', 'A', 'അതിൽ എന്തൊക്കെ?'), ('V', 'V', 'സ്റ്റോക്ക്, കിട്ടാനുള്ള പണം, കൊടുക്കാനുള്ള പണം, കഴിഞ്ഞ വർഷങ്ങളും വരും വർഷങ്ങളും.'), ('A', 'wide', 'സാധാരണ ഒരു ചാർട്ടേഡ് അക്കൗണ്ടന്റാണ് തയ്യാറാക്കുന്നത്.'), ('V', 'wide', 'സ്റ്റോക്ക് ലോണിന് സ്റ്റോക്കിന്റെ കണക്ക്.')],
 'സ്റ്റോക്ക് ലോണിന്\nസ്റ്റോക്കിന്റെ കണക്ക്', CTA_PROJECTREPORT,
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റലിനോ വലിയ ലോണിനോ ബാങ്ക് CMA ഡാറ്റ (ക്രെഡിറ്റ് മോണിറ്ററിംഗ് അറേഞ്ച്മെന്റ്) ചോദിക്കാം. സ്റ്റോക്ക്, കിട്ടാനുള്ളതും കൊടുക്കാനുള്ളതുമായ പണം എന്നിവയുടെ കണക്കാണ് ഇത്, സാധാരണ ഒരു CA തയ്യാറാക്കും. നിങ്ങളോട് ചോദിച്ചോ?',
 cap_en='For working capital or larger loans, banks may ask for CMA data (credit monitoring arrangement): figures on stock, money to receive and money to pay, past and projected. It is usually prepared or certified by a chartered accountant. Were you asked for it?',
 cap_mg='Working capitalino valiya loanino bank CMA data chodikkaam. Stock, kittaanulla panam, kodukkaanulla panam ennivayude kanakkaanu ithu, saadhaarana oru CA thayyaaraakkum. Ningalodu chodicho?')

duo('dpd203', 'pmegp_dpr', 'A', 'home', 'PMEGP അപേക്ഷ:\nഫോം ഓക്കെ.\nറിപ്പോർട്ട് എവിടെ?', [('A', 'wide', 'അരുണേ, PMEGP അപേക്ഷ ഫോം പൂരിപ്പിച്ചു. പ്രോജക്ട് റിപ്പോർട്ടും വേണമെന്ന്.'), ('V', 'V', 'സ്നേഹേ, PMEGP പുതിയ ചെറുകിട യൂണിറ്റുകൾക്കുള്ള കേന്ദ്ര സർക്കാർ സ്കീമാണ്. അതിൽ റിപ്പോർട്ട് നിർബന്ധം.'), ('A', 'A', 'ഫോമിൽ എഴുതിയതല്ലേ?'), ('V', 'V', 'ഫോം ചുരുക്കമാണ്. ചെലവ്, മെഷീൻ, വിൽപ്പന, തിരിച്ചടവ് എല്ലാം റിപ്പോർട്ടിൽ വിശദമായി വേണം.'), ('A', 'wide', 'അപ്പോൾ ഫോമിലെയും റിപ്പോർട്ടിലെയും അക്കങ്ങൾ ഒന്നാകണം.'), ('V', 'wide', 'ഫോം ചോദ്യം, റിപ്പോർട്ട് ഉത്തരം.')],
 'ഫോം ചോദ്യം,\nറിപ്പോർട്ട് ഉത്തരം', CTA_DPR,
 cap_ml='PMEGP (പ്രൈം മിനിസ്റ്റേഴ്സ് എംപ്ലോയ്മെന്റ് ജനറേഷൻ പ്രോഗ്രാം) പുതിയ ചെറുകിട യൂണിറ്റുകൾക്കുള്ള കേന്ദ്ര സ്കീമാണ്; അപേക്ഷയ്ക്ക് പ്രോജക്ട് റിപ്പോർട്ട് വേണം. ഫോമിലെയും റിപ്പോർട്ടിലെയും അക്കങ്ങൾ ഒത്തുപോകണം. നിങ്ങൾ അപേക്ഷിക്കുന്നുണ്ടോ?',
 cap_en='PMEGP (Prime Minister’s Employment Generation Programme) is a central scheme mainly for new small units, and the application needs a project report. The figures in the form and the report must match. Are you applying?',
 cap_mg='PMEGP puthiya cherukida unitukalkkulla kendra schemeaanu; apekshaykku project report venam. Formileyum reportileyum akkangal otthupokanam. Ningal apekshikkunnundo?')

duo('dpd204', 'term_loan', 'B', 'gym', 'മെഷീനും\nസ്റ്റോക്കും\nഒരേ ലോണിൽ?', [('A', 'wide', 'ജസ്റ്റിനേ, മെഷീൻ വാങ്ങാനും സ്റ്റോക്കിനും ഒരു ലോൺ മതിയോ?'), ('V', 'V', 'റിയേ, സാധാരണ രണ്ടാണ്. മെഷീൻ പോലുള്ളതിന് ടേം ലോൺ, വർഷങ്ങൾ കൊണ്ട് തിരിച്ചടവ്.'), ('A', 'A', 'സ്റ്റോക്കിനോ?'), ('V', 'V', 'ദൈനംദിന ആവശ്യത്തിന് വർക്കിംഗ് ക്യാപിറ്റൽ. റിപ്പോർട്ടിൽ രണ്ടും വേറെ വേറെ കാണിക്കണം.'), ('A', 'wide', 'ഒന്നിച്ചിട്ടാൽ ബാങ്കിന് കണക്ക് പിടികിട്ടില്ല.'), ('V', 'wide', 'ആവശ്യം വേറെ, ലോൺ വേറെ.')],
 'ആവശ്യം വേറെ,\nലോൺ വേറെ', CTA_PROJECTREPORT,
 cap_ml='മെഷീൻ പോലുള്ള ആസ്തിക്ക് ടേം ലോൺ, സ്റ്റോക്കിനും ദൈനംദിന ചെലവിനും വർക്കിംഗ് ക്യാപിറ്റൽ. പ്രോജക്ട് റിപ്പോർട്ടിൽ രണ്ടും വേറെ കാണിച്ചാൽ ബാങ്കിന് എളുപ്പം. നിങ്ങൾക്ക് ഏതാണ് വേണ്ടത്?',
 cap_en='A term loan is for assets like machines, repaid over years; working capital is for stock and day-to-day needs. Showing both separately in the project report makes it clear for the bank. Which do you need?',
 cap_mg='Machine polulla aasthikku term loan, stockinum dainamdina chelavinum working capital. Project reportil randum vere kaanichaal bankinu eluppam. Ningalkku ethaanu vendathu?')

duo('dpd205', 'term_loan', 'A', 'hospital', 'നെറ്റിൽ നിന്ന്\nഡൗൺലോഡ് ചെയ്ത\nറിപ്പോർട്ട് ഫോർമാറ്റ്', [('A', 'wide', 'ജോസഫേ, നെറ്റിൽ കിട്ടിയ ഒരു ഫോർമാറ്റിൽ റിപ്പോർട്ട് തയ്യാറാക്കി. ബാങ്ക് തിരിച്ചയച്ചു.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ലോണിനും ഒരൊറ്റ ഫോർമാറ്റ് ഇല്ല.'), ('A', 'A', 'പിന്നെ ഏത്?'), ('V', 'V', 'ആദ്യം ബാങ്കിന്റെയോ സ്കീമിന്റെയോ ചെക്ക്‌ലിസ്റ്റ് വാങ്ങുക. അതിന്റെ ക്രമത്തിൽ എഴുതുക.'), ('A', 'wide', 'ആദ്യം ചോദിച്ചിരുന്നെങ്കിൽ രണ്ടാഴ്ച ലാഭിക്കാമായിരുന്നു.'), ('V', 'wide', 'ആദ്യം ചെക്ക്‌ലിസ്റ്റ്, പിന്നെ റിപ്പോർട്ട്.')],
 'ആദ്യം ചെക്ക്‌ലിസ്റ്റ്,\nപിന്നെ റിപ്പോർട്ട്', CTA_DPR,
 cap_ml='എല്ലാ ലോണിനും ഒരൊറ്റ പ്രോജക്ട് റിപ്പോർട്ട് ഫോർമാറ്റ് ഇല്ല; ബാങ്കിന്റെയോ സ്കീമിന്റെയോ ചെക്ക്‌ലിസ്റ്റും ടെംപ്ലേറ്റുമാണ് ആദ്യം. അത് വാങ്ങിയിട്ട് എഴുതിത്തുടങ്ങുക. നിങ്ങൾ ചെക്ക്‌ലിസ്റ്റ് ചോദിച്ചോ?',
 cap_en='There is no single project report format for every loan; the lender’s or scheme’s checklist and template come first. Get it before you start writing. Did you ask for the checklist?',
 cap_mg='Ella loaninum orotta project report format illa; bankinteyo schemeinteyo checklistum templateumaanu aadyam. Athu vaangiyittu ezhuthitthudanguka. Ningal checklist chodicho?')

duo('dpd206', 'expansion', 'B', 'rooftop', 'മെഷീൻ ദിവസം\n200 പാക്കറ്റ്.\nറിപ്പോർട്ടിൽ 500', [('A', 'wide', 'ശ്യാമേ, മെഷീൻ ദിവസം ഇരുനൂറ് പാക്കറ്റേ ഉണ്ടാക്കൂ. പക്ഷേ റിപ്പോർട്ടിൽ അഞ്ഞൂറിന്റെ വിൽപ്പന.'), ('V', 'V', 'ആര്യേ, ബാങ്ക് ആദ്യം പിടിക്കുന്നത് ഇതാണ്. ശേഷിയും വിൽപ്പനയും ഒത്തുപോകണം.'), ('A', 'A', 'വേറെ എവിടെ?'), ('V', 'V', 'ജോലിക്കാരുടെ എണ്ണവും ശമ്പളച്ചെലവും, അസംസ്കൃത വസ്തുവും ഉൽപ്പാദനവും, എല്ലാം ഒരേ കണക്ക്.'), ('A', 'wide', 'അപ്പോൾ ഓരോ അക്കവും മറ്റൊന്നിനെ താങ്ങണം.'), ('V', 'wide', 'മെഷീൻ കള്ളം പറയില്ല.')],
 'മെഷീൻ\nകള്ളം പറയില്ല', CTA_PROJECTREPORT,
 cap_ml='മെഷീന്റെ ശേഷിക്കപ്പുറമുള്ള വിൽപ്പന പ്രോജക്ട് റിപ്പോർട്ടിൽ എഴുതിയാൽ ബാങ്ക് ചോദ്യം ചോദിക്കും. ഉൽപ്പാദനം, ജോലിക്കാർ, അസംസ്കൃത വസ്തു, വിൽപ്പന എല്ലാം ഒത്തുപോകണം. നിങ്ങളുടെ അക്കങ്ങൾ ഒത്തുപോകുന്നുണ്ടോ?',
 cap_en='Sales above what your machine can produce is the first thing a bank questions in a project report. Production, staff, raw material and sales must all match. Do your numbers line up?',
 cap_mg='Machineinte sheshikkappuramulla vilppana project reportil ezhuthiyaal bank chodyam chodikkum. Ulppaadanam, jolikkaar, raw material, vilppana ellaam otthupokanam. Ningalude akkangal otthupokunnundo?')

duo('dpd207', 'mudra_dpr', 'A', 'beach', 'ലോൺ മുഴുവൻ\nബാങ്ക് തരും\nഎന്ന് കരുതി', [('A', 'wide', 'നിഖിലേ, പ്രോജക്ട് ചെലവ് മുഴുവൻ ലോണായി എഴുതി. എന്റെ പണം ഒന്നും കാണിച്ചില്ല.'), ('V', 'V', 'ദിവ്യേ, റിപ്പോർട്ടിൽ ഫണ്ടിംഗ് എന്ന ഭാഗമുണ്ട്. സ്വന്തം വിഹിതവും ലോണും വേറെ കാണിക്കണം.'), ('A', 'A', 'എന്റെ വിഹിതം ചെറുതാണ്.'), ('V', 'V', 'ചെറുതായാലും എഴുതണം. ആ പണം എവിടെ നിന്ന് എന്നും. ബാങ്കും സ്കീമും അത് നോക്കും.'), ('A', 'wide', 'സ്വന്തം പണം ഇട്ടാൽ ഞാൻ ഗൗരവത്തിലാണെന്ന് അവർക്ക് മനസ്സിലാകും.'), ('V', 'wide', 'ആദ്യത്തെ പണം നിങ്ങളുടേത്.')],
 'ആദ്യത്തെ പണം\nനിങ്ങളുടേത്', CTA_DPR,
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ടിലെ ഫണ്ടിംഗ് ഭാഗത്ത് സ്വന്തം വിഹിതവും ലോണും വേറെ കാണിക്കണം, സ്വന്തം പണം എവിടെ നിന്നെന്നും. ചെലവ് മുഴുവൻ ലോണായി എഴുതുന്നത് സാധാരണ തെറ്റാണ്. നിങ്ങളുടെ വിഹിതം എഴുതിയോ?',
 cap_en='The means-of-finance part of a project report should show your own contribution and the loan separately, and where your share comes from. Writing the whole cost as a loan is a common mistake. Did you show your share?',
 cap_mg='Project reportile funding bhaagatthu swantham vihithavum loanum vere kaanikkanam, swantham panam evide ninnennum. Chelavu muzhuvan loanaayi ezhuthunnathu saadhaarana thettaanu. Ningalude vihitham ezhuthiyo?')

duo('dpd208', 'working_capital', 'B', 'metro', 'മെഷീൻ വന്നു.\nകട തുറന്നു.\nസ്റ്റോക്കിന് കാശില്ല', [('A', 'wide', 'കിരണേ, മെഷീനും ഷോപ്പ് സെറ്റപ്പിനും ലോൺ കിട്ടി. ഇപ്പോൾ സ്റ്റോക്കിന് കാശില്ല.'), ('V', 'V', 'അഞ്ജലീ, പ്രോജക്ട് ചെലവിൽ വർക്കിംഗ് ക്യാപിറ്റൽ എഴുതിയിരുന്നോ?'), ('A', 'A', 'അത് മറന്നു.'), ('V', 'V', 'പ്രോജക്ട് ചെലവ് മൂന്ന് ഭാഗം: മെഷീൻ, സെറ്റപ്പ്, തുടക്കത്തിലെ മാസങ്ങളിലെ ദൈനംദിന ചെലവ്.'), ('A', 'wide', 'അടുത്ത റിപ്പോർട്ടിൽ ആ മൂന്നാമത്തേത് ആദ്യം എഴുതും.'), ('V', 'wide', 'മെഷീൻ ഓടാനും പണം വേണം.')],
 'മെഷീൻ ഓടാനും\nപണം വേണം', CTA_PROJECTREPORT,
 cap_ml='പ്രോജക്ട് ചെലവിൽ മെഷീനും സെറ്റപ്പും മാത്രം എഴുതി വർക്കിംഗ് ക്യാപിറ്റൽ മറന്നാൽ തുടക്കത്തിൽ തന്നെ കാശ് തീരും. സ്റ്റോക്കിനും ദൈനംദിന ചെലവിനുമുള്ള പണവും റിപ്പോർട്ടിൽ വേണം. നിങ്ങൾ ഇത് ഉൾപ്പെടുത്തിയോ?',
 cap_en='Listing only machines and setup in the project cost and forgetting working capital means cash runs out right at the start. The money for stock and daily running costs belongs in the report too. Did you include it?',
 cap_mg='Project chelavil machineum setupum maathram ezhuthi working capital marannaal thudakkatthil thanne kaashu theerum. Stockinum dainamdina chelavinum ulla panavum reportil venam. Ningal ithu ulppedutthiyo?')

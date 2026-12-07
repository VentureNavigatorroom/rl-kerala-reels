# sk: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md087', 'kerala_registered', 'A', 'office', 'ഗ്രാന്റ് കിട്ടിയിട്ടും\nബാക്കി പണം\nവരാത്തത് എന്തുകൊണ്ട്?', [('A', 'wide', 'രാഹുലേ, ആദ്യ ഗഡു കിട്ടി, പക്ഷെ ബാക്കി പണം വരാൻ താമസിക്കുന്നു.'), ('V', 'V', 'നേഹ, ഇന്ററിം റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും പോർട്ടലിൽ കൊടുത്തോ?'), ('A', 'A', 'അത് കൊടുത്തില്ലെങ്കിൽ അടുത്ത ഘട്ടത്തിലെ പണം റിലീസ് ആകില്ല.'), ('V', 'wide', 'ഓരോ ഘട്ടം കഴിയുമ്പോഴും കൃത്യമായ റിപ്പോർട്ട് നൽകാൻ മറക്കരുത്.')],
 'റിപ്പോർട്ട് നൽകൂ\nഫണ്ട് വാങ്ങൂ', topics.CTAS['sk'][1], theme='faq',
 cap_ml='KSUM ഗ്രാന്റുകൾ ഗഡുക്കളായാണ് ലഭിക്കുക. അടുത്ത ഘട്ടത്തിലെ പണം ലഭിക്കാൻ ഇന്ററിം റിപ്പോർട്ടും സർട്ടിഫിക്കറ്റും നിർബന്ധമാണ്. നിങ്ങളുടെ റിപ്പോർട്ടുകൾ കൃത്യമാണോ?',
 cap_en='Grants are paid in tranches. You must submit interim reports and utilisation certificates to get the remaining funds. Are your reports up to date?',
 cap_mg='Grants thavanakalayi anu kittuka. Adutha gadu kittan interim reportum certificate-um nirbandhamanu. Ningalude reports krithyamano?')

duo('md088', 'women_founder', 'A', 'library', 'ഗ്രാന്റ് കിട്ടിയാൽ\nഅതുകൊണ്ട് ശമ്പളം\nകൊടുക്കാൻ പറ്റുമോ?', [('A', 'wide', 'അനൂപേ, ഗ്രാന്റ് കിട്ടി, ഇനി ഇത് വെച്ച് എനിക്ക് ശമ്പളം എടുക്കാമല്ലോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, KSUM ഗ്രാന്റ് ഉപയോഗിച്ച് ഫൗണ്ടർമാർക്ക് ശമ്പളം നൽകാൻ പാടില്ല.'), ('A', 'A', 'ഓഫീസ് വാടക കൊടുക്കാനും ഈ തുക ഉപയോഗിക്കാൻ അനുവാദമില്ല.'), ('V', 'wide', 'ബിസിനസ് വളർത്താനുള്ള കാര്യങ്ങൾക്ക് മാത്രമേ ഈ പണം ഉപയോഗിക്കാവൂ.')],
 'പണം ഉപയോഗിക്കുമ്പോൾ\nശ്രദ്ധിക്കുക', topics.CTAS['sk'][1], theme='new',
 cap_ml='ഗ്രാന്റ് തുക ഫൗണ്ടർമാരുടെ ശമ്പളത്തിനോ ഓഫീസ് വാടകയ്ക്കോ ഉപയോഗിക്കാൻ പാടില്ല. ഓരോ പദ്ധതിക്കും അനുവദനീയമായ കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം. നിയമങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Grant money cannot be used for founder salaries or office rent. Use the funds strictly for the approved business activities. Do you know the usage rules?',
 cap_mg='Grant thuka founder-marude shambalathino rentino upayogikkaruthu. Business valarthan mathram upayogikkuka. Ee karyangal sredhikarundo?')

duo('md089', 'campus', 'A', 'classroom', 'സീഡ് ഫണ്ട് എന്നത്\nതിരിച്ചു നൽകേണ്ട\nഗ്രാന്റ് ആണോ?', [('A', 'wide', 'ആദർശേ, സീഡ് ഫണ്ട് കിട്ടിയാൽ അത് ലാഭമാകുമ്പോൾ കൊടുത്താൽ പോരേ?'), ('V', 'V', 'നിമ്മീ, KSUM സീഡ് ഫണ്ട് ഒരു ഗ്രാന്റ് അല്ല, അതൊരു ലോൺ ആണ്.'), ('A', 'A', 'ഒരു നിശ്ചിത കാലയളവിന് ശേഷം അത് തിരിച്ചടക്കേണ്ടി വരും.'), ('V', 'wide', 'ഗ്രാന്റും ലോണും തമ്മിലുള്ള വ്യത്യാസം അറിഞ്ഞു വേണം അപേക്ഷിക്കാൻ.')],
 'ലോണും ഗ്രാന്റും\nമാറിപ്പോകരുത്', topics.CTAS['sk'][0], theme='faq',
 cap_ml='KSUM സീഡ് ഫണ്ട് എന്നത് തിരിച്ചടയ്ക്കേണ്ട ഒരു ലോൺ ആണ്. ഗ്രാന്റുകൾ പോലെ ഇത് സൗജന്യമല്ല. അപേക്ഷിക്കുന്നതിന് മുൻപ് വ്യവസ്ഥകൾ വായിക്കാറുണ്ടോ?',
 cap_en='KSUM Seed Fund is a soft loan, not a grant. It must be repaid according to the terms. Do you check the scheme type before applying?',
 cap_mg='KSUM Seed fund thirichadaykkenda loan anu, grant alla. Apply cheyyum munbe vyavasthakal vayikkaarundo?')

duo('mt090', 'kerala_registered', 'A', 'rooftop', '3 കാര്യം:\nഗ്രാന്റിന് മുൻപ്\nഇതൊക്കെ ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ കമ്പനിക്ക് ഗ്രാന്റിന് അപേക്ഷിക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആര്യേ, കേരളത്തിൽ രജിസ്റ്റർ ചെയ്ത ഒരു പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP ആയിരിക്കണം.'), ('A', 'A', 'DPIIT അംഗീകാരവും MCA പോർട്ടലിൽ ആക്ടീവ് സ്റ്റാറ്റസും നിർബന്ധമാണ്.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഉണ്ടെങ്കിൽ നിങ്ങൾക്ക് ധൈര്യമായി മുന്നോട്ട് പോകാം.')],
 'യോഗ്യത നോക്കൂ\nഎളുപ്പത്തിൽ തുടങ്ങാം', topics.CTAS['sk'][1], theme='tip',
 cap_ml='KSUM ഗ്രാന്റുകൾക്ക് അപേക്ഷിക്കുന്നതിന് മുൻപ് നിങ്ങളുടെ കമ്പനി പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP ആണെന്നും DPIIT അംഗീകാരം ഉണ്ടെന്നും ഉറപ്പാക്കുക. നിങ്ങളുടെ രജിസ്ട്രേഷൻ റെഡിയാണോ?',
 cap_en='Before applying for KSUM grants, ensure your company is a Pvt Ltd or LLP with DPIIT recognition and Active MCA status. Is your registration ready?',
 cap_mg='KSUM grantinu apply cheyyum munbe company registration-um DPIIT recognition-um undo ennu urappakkuka. Ningalude registration ready aano?')


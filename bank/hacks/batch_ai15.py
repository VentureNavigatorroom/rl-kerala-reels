# hacks: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd052', 'idea_stage', 'B', 'office', 'എൻക്വയറി മറുപടി വൈകിയാൽ\nകസ്റ്റമർ പോകുമോ?', [('A', 'wide', 'രാഹുലേ, എൻക്വയറിക്ക് മറുപടി അയക്കാൻ വൈകുന്നത് വലിയ നഷ്ടമാണ്.'), ('V', 'V', 'നേഹ, എത്ര സമയത്തിനുള്ളിൽ മെസ്സേജ് അയക്കണം?'), ('A', 'A', 'ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകിയാൽ കസ്റ്റമർ ആകാനുള്ള സാധ്യത 7 മടങ്ങാണ്.'), ('V', 'wide', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം വ്യക്തമാക്കുന്ന രീതിയാണിത്.')],
 'വേഗത്തിൽ മറുപടി\nകൂടുതൽ കസ്റ്റമർ', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ബിസിനസ് എൻക്വയറികൾക്ക് പെട്ടെന്ന് മറുപടി നൽകുന്നത് സെയിൽസ് കൂട്ടാൻ സഹായിക്കും. ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനമനുസരിച്ച് ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകുന്നത് കസ്റ്റമർ ലഭിക്കാനുള്ള സാധ്യത വർദ്ധിപ്പിക്കുന്നു. കൂടുതൽ ടിപ്പുകൾക്ക് HACK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Responding fast to customer leads boosts conversion rates significantly. A Harvard Business Review study shows responding within an hour increases lead qualification by nearly 7 times. Comment HACK for details.',
 cap_mg='Business enquirykalppu pettennu marupadi nalkunnath sales koottan sahaayikkum. Harvard Business Review padhanaprakaaram oru manikkoorinullil marupadi nalkunnath customer labhikkaulla saadhyatha vardhippikkunnu. Kooduthal tippukalkku HACK ennu comment cheyyu.')

duo('hkd053', 'freelancer', 'B', 'home', 'ഫ്രീലാൻസ് പേയ്മെന്റ്\nവൈകിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസ് പേയ്മെന്റ് കരാർ എഴുതി സൂക്ഷിക്കുന്നത് നല്ലതാണ്.'), ('V', 'V', 'സ്നേഹേ, പേയ്മെന്റ് കിട്ടാൻ വൈകിയാൽ നിയമപരമായ സംരക്ഷണം ഉണ്ടോ?'), ('A', 'A', 'MSMED നിയമം 15-ാം വകുപ്പ് പ്രകാരം 45 ദിവസത്തിനുള്ളിൽ പണം നൽകണം.'), ('V', 'wide', 'പേയ്മെന്റ് കാര്യങ്ങൾ രേഖാമൂലം വ്യക്തമാക്കുക.')],
 'ഇത് ബിസിനസ് ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='ഫ്രീലാൻസർമാർക്കും ചെറുകിട സംരംഭകർക്കും പേയ്മെന്റ് വ്യവസ്ഥകൾ രേഖാമൂലം ഉണ്ടാകുന്നത് സുരക്ഷിതമാണ്. MSMED നിയമം അനുസരിച്ച് നിശ്ചിത സമയത്തിനുള്ളിൽ പേയ്മെന്റ് ലഭിക്കാൻ അവകാശമുണ്ട്. പേയ്മെന്റ് കുടിശ്ശിക നേരിടുന്ന കൂട്ടുകാർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Having written payment terms is crucial for freelancers and micro businesses. Under Section 15 of the MSMED Act, buyers must pay within the agreed period or 45 days. Share this with a founder friend who needs to know this.',
 cap_mg='Freelancermaarkkum cherukida samrambhakarum payment vyavasthakal rekhaamoolam undaakunnath surakshithamaanu. MSMED niyamam anusarithu nishchitha samayathinullil payment labhikkaan avakaashamundu. Payment kudisshika neridunna koottukaarkku ithu share cheyyu.')

duo('hkd054', 'women_founder', 'B', 'rooftop', 'ഉൽപ്പന്നം ഉണ്ടാക്കും മുൻപ്\nകസ്റ്റമറോട് സംസാരിക്കണോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ പ്രൊഡക്ട് വിപണിയിൽ ഇറക്കും മുൻപ് ആളുകളോട് ചോദിക്കണം.'), ('V', 'V', 'ആര്യേ, അത് എന്തിനാണ് നിർബന്ധമാക്കുന്നത്?'), ('A', 'A', 'സിബി ഇൻസൈറ്റ്സ് പഠനമനുസരിച്ച് 42 ശതമാനം സ്റ്റാർട്ടപ്പുകളും പരാജയപ്പെടുന്നത് ആവശ്യക്കാരില്ലാത്തതുകൊണ്ടാണ്.'), ('V', 'wide', 'മാർക്കറ്റ് ആവശ്യം മുൻകൂട്ടി അറിയുക.')],
 'വിപണി പഠിച്ച്\nനിർമ്മാണം തുടങ്ങൂ', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ഒരു പുതിയ ഉൽപ്പന്നമോ സേവനമോ നിർമ്മിക്കുന്നതിന് മുൻപ് കസ്റ്റമറുടെ ആവശ്യം മനസ്സിലാക്കേണ്ടതുണ്ട്. ആവശ്യക്കാരില്ലാത്തതാണ് ഭൂരിഭാഗം സ്റ്റാർട്ടപ്പുകളുടെയും പരാജയത്തിന് കാരണം എന്ന് സിബി ഇൻസൈറ്റ്സ് പഠനം പറയുന്നു. കൂടുതൽ വിവരങ്ങൾക്ക് HACK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Talk to potential customers before building a product or stocking inventory. CB Insights research shows that 42 percent of startup failures are due to no market need. Comment HACK for more tips.',
 cap_mg='Oru puthiya ulppannamo sevanamo nirmmikkunnathinu munpu customerde aavashyam manassilaakkendathundu. Aavashyakaarillaathathaannu bhooribhaagam startupkaludeyum paraajayathinnu kaaranam ennu CB Insights padhanam parayunnu. Kooduthal vivarangaalkku HACK ennu comment cheyyu.')

duo('hkd056', 'student_founder', 'B', 'library', 'കസ്റ്റമറെ നിലനിർത്തിയാൽ\nലാഭം കൂടുമോ?', [('A', 'wide', 'അനൂപേ, പഴയ കസ്റ്റമറെ നിലനിർത്തുന്നത് ബിസിനസ് ലാഭം കൂട്ടും.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് ലാഭത്തെ എങ്ങനെ ബാധിക്കും?'), ('A', 'A', 'കസ്റ്റമർ റെറ്റൻഷൻ 5 ശതമാനം കൂട്ടിയാൽ ലാഭം 25 മുതൽ 95 ശതമാനം വരെ കൂടും.'), ('V', 'wide', 'ബെയ്ൻ ആൻഡ് കമ്പനി പഠനമാണ് ഇത് പറയുന്നത്.')],
 'പഴയ കസ്റ്റമർ\nവലിയ ലാഭം', topics.CTAS['hacks'][1], theme='new',
 cap_ml='പുതിയ കസ്റ്റമറെ കണ്ടെത്തുന്നതിനേക്കാൾ നിലവിലുള്ള കസ്റ്റമർമാരെ സംരക്ഷിക്കുന്നത് ലാഭം വർദ്ധിപ്പിക്കും. ബെയ്ൻ ആൻഡ് കമ്പനി നടത്തിയ പഠനത്തിൽ കസ്റ്റമർ റെറ്റൻഷൻ ചെറിയ രീതിയിൽ കൂട്ടിയാലും വലിയ ലാഭം ഉണ്ടാകുമെന്ന് കണ്ടെത്തിയിട്ടുണ്ട്. കൂടുതൽ അറിയാൻ HACK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Focusing on customer retention can significantly increase overall business profits. Bain & Company research indicates a 5 percent increase in retention can boost profits by 25 to 95 percent. Comment HACK for more guidance.',
 cap_mg='Puthiya customerte kandethunnathinekkaal nilavillulla customermaare samrakshikkunnath laabham vardhippikkum. Bain & Company nadathiya padhanathil customer retention cheriya reethiyil koottiyaalum valiya laabham undaakumennu kandethiyittundu. Kooduthal ariyan HACK ennu comment cheyyu.')

duo('hkd057', 'returnee', 'B', 'beach', 'പ്രത്യേകം ബിസിനസ് അക്കൗണ്ട്\nതുടങ്ങേണ്ടതുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, പ്രത്യേകം ബിസിനസ് ബാങ്ക് അക്കൗണ്ട് തുടങ്ങേണ്ട ആവശ്യകത എന്താണ്?'), ('V', 'V', 'ദിവ്യേ, പേഴ്സണൽ അക്കൗണ്ട് ഉപയോഗിച്ചാൽ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'ബാങ്ക് റെക്കോർഡുകൾ കൃത്യമാകാനും ടാക്സ് കണക്കുകൾക്കും പ്രത്യേകം അക്കൗണ്ട് വേണം.'), ('V', 'wide', 'ബിസിനസ് പണവും സ്വന്തം പണവും വേർതിരിച്ചു സൂക്ഷിക്കുക.')],
 'ബിസിനസിന് വേണം\nപ്രത്യേകം അക്കൗണ്ട്', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='സ്വന്തം വ്യക്തിഗത അക്കൗണ്ടിൽ ബിസിനസ് ഇടപാടുകൾ നടത്തുന്നത് ടാക്സ് സമയത്തും ലോൺ അപേക്ഷകളിലും ബുദ്ധിമുട്ടുണ്ടാക്കും. ബിസിനസിനായി പ്രത്യേകം ബാങ്ക് അക്കൗണ്ട് ആരംഭിക്കുന്നത് കൃത്യമായ കണക്കുകൾ സൂക്ഷിക്കാൻ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് TIPS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keeping business funds separate from personal money ensures clean record-keeping for taxes and bank loans. financial experts strongly recommend maintaining a dedicated business bank account. Comment TIPS for more practical guidance.',
 cap_mg='Swantham vyakthigatha accountil business idapaadukal nadathunnath tax samayathum loan apekshakalilum buddhimmuttundaakkum. Businessinaayi prathyekam bank account aarambhikkunnath krithyamaaya kanakukal sookshikkaan sahaayikkum. Kooduthal vivarangaalkku TIPS ennu comment cheyyu.')

duo('hkt058', 'idea_stage', 'B', 'gym', 'ബിസിനസ് ടിപ്പ്:\nഎൻക്വയറി മറുപടി വേഗത്തിലാക്കാം', [('A', 'wide', 'ജസ്റ്റിനേ, ബിസിനസ് തുടങ്ങുമ്പോൾ എൻക്വയറികൾക്ക് വേഗത്തിൽ മറുപടി നൽകണം.'), ('V', 'V', 'റിയാ, ഒരു ഉദാഹരണം പറയാമോ?'), ('A', 'A', 'കൊച്ചിയിലെ ഒരു ഹോം ബേക്കർ ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകിയാൽ സെയിൽ സാധ്യത ഏഴ് മടങ്ങാണ്.'), ('V', 'wide', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം ചൂണ്ടിക്കാണിക്കുന്ന ടിപ്പാണിത്.')],
 'വേഗത്തിൽ മറുപടി\nഉയർന്ന സെയിൽസ്', topics.CTAS['hacks'][1], theme='tip',
 cap_ml='ബിസിനസ് തുടക്കക്കാർക്കായി ഒരു പ്രധാന ടിപ്പ്. കസ്റ്റമർ മെസ്സേജുകൾക്ക് വേഗത്തിൽ മറുപടി നൽകുന്നത് സെയിൽസ് നേടാനുള്ള സാധ്യത വലിയ തോതിൽ വർദ്ധിപ്പിക്കുമെന്ന് ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം സൂചിപ്പിക്കുന്നു. കൂടുതൽ സംരംഭക ടിപ്പുകൾക്കായി HACK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='A practical tip for new business owners: respond to customer enquiries fast. Harvard Business Review study shows responding within an hour makes leads nearly 7 times more likely to qualify. Comment HACK for more founder tips.',
 cap_mg='Business thudakkaarkkaayi oru pradhaana tip. Customer messagukalkku vegathil marupadi nalkunnath sales nedanaulla saadhyatha valiya thothil vardhippikkumennu Harvard Business Review padhanam soochippikkunnu. Kooduthal samrambhaka tippukalkkaayi HACK ennu comment cheyyu.')


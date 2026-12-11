# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd024', 'free_labour_trap', 'B', 'office', 'ആറു മാസം കഴിഞ്ഞു;\nഇന്റേൺ ഇപ്പോഴും\nഫ്രീ ലേബർ!', [('A', 'wide', 'രാഹുലേ, രാവിലെ മുതൽ രാത്രി വരെ ഫുൾടൈം ജോലി.'), ('V', 'V', 'നേഹ, ഇങ്ങനെയാണോ ഇന്റേൺഷിപ്പ്?'), ('A', 'A', 'ഇത് ജോലിയായി മാറും, ശമ്പളം നൽകണം.'), ('V', 'wide', 'ഫ്രീ ലേബർ ആയി ചൂഷണം ചെയ്യരുത്.')],
 'ഫുൾടൈം ജോലിക്ക്\nശമ്പളം വേണം', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ആറു മാസമായി ഫുൾടൈം ജോലി ചെയ്യുന്ന ഇന്റേൺ ഉണ്ടോ നിങ്ങളുടെ ഓഫീസിൽ? ഇത് ശരിയാണോ എന്ന് നോക്കൂ.',
 cap_en='Is an intern doing full-time work for six months? Check if this is right.',
 cap_mg='Aaru masamayi full-time joli cheyyunna intern undo ningalude officel? Ithu sariyano ennu nookku.')

duo('ixd025', 'apprentice_trade', 'B', 'library', 'അപ്രന്റിസിന് ശമ്പളം നൽകാൻ\nസർക്കാർ സഹായം!', [('A', 'wide', 'അനൂപേ, അപ്രന്റിസ് നിയമനം നടത്തുമ്പോൾ സംശയമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പോർട്ടലിൽ കരാർ ഒപ്പിടേണ്ടതുണ്ടോ?'), ('A', 'A', 'സർക്കാർ ഇരുപത്തിയഞ്ച് ശതതം വരെ തുക നൽകും.'), ('V', 'wide', 'വ്യവസ്ഥകൾ പാലിച്ച് തുക അക്കൗണ്ടിൽ എത്തും.')],
 'പോർട്ടൽ വഴി\nകരാർ ഒപ്പിടുക', topics.CTAS['intern'][1], theme='new',
 cap_ml='അപ്രന്റിസ് നിയമനത്തിന് സർക്കാർ സഹായം എങ്ങനെ ലഭിക്കുമെന്ന് അറിയാമോ? ഈ വിവരങ്ങൾ മനസ്സിലാക്കൂ.',
 cap_en='Know how government support works for apprentices. Understand these details.',
 cap_mg='Apprentice niyamanathinu sarkar sahayam engane labikkumennu ariyamo? Ee vivarangal manassilakku.')

duo('ixd026', 'college_letter', 'A', 'classroom', 'സർട്ടിഫിക്കറ്റ് വേണമെങ്കിൽ\nഈ രേഖകൾ വേണം!', [('A', 'wide', 'ആദർശേ, കോളേജിൽ സമർപ്പിക്കാൻ കത്ത് ആവശ്യമുണ്ട്.'), ('V', 'V', 'നിമ്മീ, വെറുതെ സർട്ടിഫിക്കറ്റ് കൊടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ചെയ്ത ജോലിയുടെ വിവരങ്ങൾ കത്തിൽ വേണം.'), ('V', 'wide', 'മെന്ററുടെ ഒപ്പോടുകൂടി കത്ത് നൽകുക.')],
 'ജോലി ചെയ്യാതെ\nസർട്ടിഫിക്കറ്റ് ഇല്ല', topics.CTAS['intern'][0], theme='new',
 cap_ml='കോളേജിൽ നൽകാൻ ഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റ് വേണം. എന്തൊക്കെ പരിശോധിക്കണം എന്ന് നോക്കൂ.',
 cap_en='Need an internship certificate for college? See what needs to be checked.',
 cap_mg='Kolejil nalkan internship certificate venam. Endokke parisohikkanam ennu nookku.')

duo('ixt028', 'apprentice_trade', 'A', 'office', '3 കാര്യം:\nഅപ്രന്റിസിനെ എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'രാഹുലേ, അപ്രന്റിസ് നിയമനത്തിന് പ്രത്യേക നിയമങ്ങളുണ്ട്.'), ('V', 'V', 'നേഹ, വാക്കാലുള്ള കരാർ നടക്കുമോ?'), ('A', 'A', 'പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്ത് കരാർ ഒപ്പിടണം.'), ('V', 'wide', 'നിശ്ചിത തുക സ്റ്റൈപെൻഡ് നൽകേണ്ടതുണ്ട്.')],
 'നിയമപ്രകാരം\nകരാർ ഉണ്ടാക്കുക', topics.CTAS['intern'][1], theme='tip',
 cap_ml='അപ്രന്റിസിനെ നിയമിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെ എന്ന് നോക്കൂ.',
 cap_en='Check out the key points to keep in mind when hiring an apprentice.',
 cap_mg='Apprentice-ne niyamikkumbol shraddhikkenda pradhana karyangal endokke ennu nookku.')

toon('ixx09', 'college_letter', 'B', {'A': 'ലക്ഷ്മി', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'സർട്ടിഫിക്കറ്റ് ചോദിച്ചു.\nജോലി ചെയ്ത കാര്യം\nഎവിടെ എഴുതും?', [('A', 'അമ്മൂമ്മേ, സർട്ടിഫിക്കറ്റിൽ ജോലി ചെയ്ത വിവരങ്ങൾ ഇല്ല.'), ('B', 'അനഘേ, കത്തിൽ ദൈർഘ്യം, സമയക്രമം, പഠന പദ്ധതി എന്നിവ വേണം.'), ('A', 'ഇതെല്ലാം കോളേജിൽ സമർപ്പിക്കേണ്ടതാണ്.'), ('B', 'തീർച്ചയായും, കത്തിൽ മെന്ററുടെ പേരും ഒപ്പും ഉണ്ടായിരിക്കണം.')],
 {'title': 'കോളേജ് കത്ത്', 'rows': [('വിവരങ്ങൾ', 'കൃത്യമായിരിക്കണം'), ('സമയം', 'രേഖപ്പെടുത്തണം'), ('മെന്റർ', 'ഒപ്പ് വെക്കണം')], 'total': ('സർട്ടിഫിക്കറ്റ്', 'നൽകുക')},
 ['ഇന്റേൺഷിപ്പ് കത്തിൽ കാലാവധിയും സമയവും വ്യക്തമാക്കുക.', 'മെന്ററുടെ മേൽനോട്ടവും പഠന പദ്ധതിയും ഉൾപ്പെടുത്തുക.'],
 'കോളേജിലെ ആവശ്യങ്ങൾക്ക്\nകൃത്യമായ രേഖകൾ നൽകുക.', topics.CTAS['intern'][0], mentor='B', series='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ', ep=9, next='അപ്രന്റിസിന്റെ ഒരു വർഷം', scene='office', theme='faq',
 cap_ml='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ, എപ്പിസോഡ് 9:\nകോളേജിൽ നൽകേണ്ട ഇന്റേൺഷിപ്പ് കത്തിൽ എന്തൊക്കെ വിവരങ്ങൾ ഉണ്ടാകണം എന്ന് അമ്മൂമ്മ പറഞ്ഞു തരുന്നു.\nനിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇന്റേൺസ് ഉണ്ടോ?\nഅടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാൻ പാടില്ലല്ലോ, അതിനാൽ ഇപ്പോൾ തന്നെ ഫോളോ ചെയ്യൂ.',
 cap_en="Lakshmiyude Internukal, episode 9:\nAmmumma explains what details should be included in the college internship letter.\nDo you have interns in your business?\nFollow now so you don't miss the next episode.",
 cap_mg='Lakshmiyude Internukal, episode 9:\nCollege-il kodukenda internship letter-il entokke விவரങ്ങൾ undakanam ennu Ammumma paranju thannu.\nNingalude stapanathil interns undo?\nFollw cheyyoo.')


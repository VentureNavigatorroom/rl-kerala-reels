# pay: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pyd017', 'first_hire', 'B', 'office', 'പുതിയ സ്റ്റാഫിനെ എടുത്തോ?\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണ്', [('A', 'wide', 'രാഹുലേ, പുതിയ ആളെ എടുത്തു പക്ഷെ എഴുതി ഒപ്പിട്ട പേപ്പർ ഒന്നും കൊടുത്തില്ല.'), ('V', 'V', 'നേഹ, അത് പറ്റില്ല പുതിയ നിയമം അനുസരിച്ച് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണ്.'), ('A', 'A', 'അത് വേണോ വെറുതെ എന്തിനാ ഇങ്ങനെയുള്ള കടലാസ് പണികൾ?'), ('V', 'wide', 'ലേബർ കോഡ് അനുസരിച്ച് ഓരോ സ്റ്റാഫിനും നിയമന ഉത്തരവ് നൽകിയിരിക്കണം.')],
 'നിയമനങ്ങൾ കൃത്യമായി\nരേഖപ്പെടുത്താം', topics.CTAS['pay'][1], theme='new',
 cap_ml='പുതിയ ലേബർ കോഡുകൾ അനുസരിച്ച് എല്ലാ സ്ഥാപനങ്ങളും സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം. ഇത് നിയമപരമായ ബാധ്യതയാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് പാലിക്കുന്നുണ്ടോ?',
 cap_en='As per the new Labour Codes, issued appointment letters are mandatory for all employees. This is a legal requirement for every business. Are you following this in your firm?',
 cap_mg='Puthiya Labour Code anusarichu ella sthaphanangalum staffinu appointment letter nalkanam. Ithu niyamaparamaya badhyathayanu. Ningalude sthaphanathil ithu palikkunnundo?')

duo('pyd020', 'salary_split', 'A', 'classroom', 'അലവൻസ് കുറെ കൊടുത്താൽ\nപി എഫ് കുറയ്ക്കാമോ?', [('A', 'wide', 'ആദർശേ, ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടി കൊടുത്താൽ PF വിഹിതം കുറയ്ക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, ഇനി അത് നടക്കില്ല അലവൻസ് പകുതിയിൽ കൂടിയാൽ അത് ശമ്പളമായി കൂട്ടും.'), ('A', 'A', 'അതായത് അൻപത് ശതമാനത്തിന് മുകളിൽ വരുന്ന തുക കൂട്ടി കണക്കാക്കും അല്ലേ?'), ('V', 'wide', 'അതെ അലവൻസുകൾ ശമ്പളത്തിന്റെ പകുതിയിൽ കൂടിയാൽ അത് വേതനമായി തന്നെ മാറും.')],
 'അലവൻസ് ട്രിക്കുകൾ\nഇനി നടക്കില്ല', topics.CTAS['pay'][1], theme='crm',
 cap_ml='പുതിയ നിയമം അനുസരിച്ച് അലവൻസുകൾ ശമ്പളത്തിന്റെ അൻപത് ശതമാനത്തിന് മുകളിൽ പോയാൽ അത് വേതനത്തിന്റെ ഭാഗമായി കണക്കാക്കും. ഇത് PF, ESIC കണക്കുകളെ ബാധിക്കും. നിങ്ങളുടെ സാലറി സ്ട്രക്ചർ മാറ്റിയിരുന്നോ?',
 cap_en='As per new rules, if allowances exceed 50% of total pay, the excess is added back to wages. This impacts PF and ESIC calculations. Have you restructured your salary components?',
 cap_mg='Puthiya niyamam anusarichu allowances shambalathinte 50 shathamanathinu mukalil poyal athu vethanathinte bhagamayi kanakakkum. Ithu PF, ESIC kanakukale badhikkum. Ningalude salary structure mattiyirunno?')

duo('pyd022', 'ten_staff', 'B', 'home', 'ലേബർ ഓഫീസിൽ നിന്ന് കത്തോ?\nപരിഭ്രമിക്കേണ്ട', [('A', 'wide', 'അരുണേ, ലേബർ ഓഫീസിൽ നിന്ന് ഇൻസ്പെക്ഷന് നോട്ടീസ് വന്നു എന്ത് ചെയ്യണം?'), ('V', 'V', 'സ്നേഹേ, പേടിക്കേണ്ട കാര്യവുമില്ല ഒരു ലേബർ ലോ പ്രൊഫഷണലിനെ കാണൂ.'), ('A', 'A', 'രേഖകൾ ഒക്കെ കൃത്യമാണോ എന്ന് അവർക്ക് പരിശോധിക്കാമല്ലോ അല്ലേ?'), ('V', 'wide', 'അതെ കൃത്യമായ മറുപടി നൽകാൻ നിയമ വിദഗ്ധരുടെ സഹായം തേടുന്നത് നല്ലതാണ്.')],
 'ലേബർ നോട്ടീസുകൾക്ക്\nവിദഗ്ധ സഹായം', topics.CTAS['pay'][0], theme='crm',
 cap_ml='ലേബർ ഓഫീസിൽ നിന്നുള്ള കത്തുകൾക്കോ പരിശോധനകൾക്കോ മറുപടി നൽകുമ്പോൾ ഒരു ലേബർ ലോ പ്രൊഫഷണലിന്റെ സഹായം തേടുക. ഇത് പിഴകൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങൾക്ക് ഇത്തരം നോട്ടീസ് ലഭിച്ചിട്ടുണ്ടോ?',
 cap_en='When dealing with labour office letters or inspections, consult a labour law professional. This helps in avoiding penalties. Have you received any such notices?',
 cap_mg='Labour officil ninnulla kathukalkko parishodhanakalkko marupadi nalkumpol oru labour law professional-te sahayam theduka. Ithu pizhakal ozhivakkan sahayikkum. Ningalkku itharam notice labhichittundo?')

duo('pyt023', 'salary_split', 'B', 'library', '3 കാര്യം:\nESIC അടയ്ക്കുന്നവർക്ക്', [('A', 'wide', 'അനൂപേ, ESIC തുക കൃത്യസമയത്ത് അടയ്ക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, മാസം കഴിഞ്ഞ് പതിനഞ്ച് ദിവസത്തിനുള്ളിൽ തുക അടച്ചിരിക്കണം.'), ('A', 'A', 'ഏപ്രിൽ മുതൽ സെപ്റ്റംബർ വരെയാണ് ആദ്യത്തെ ആറു മാസ കാലയളവ്.'), ('V', 'wide', 'അടുത്തത് ഒക്ടോബർ മുതൽ മാർച്ച് വരെയും ഇത് കൃത്യമായി പാലിക്കണം.')],
 'ESIC കൃത്യമായി\nസമയത്ത് അടയ്ക്കാം', topics.CTAS['pay'][0], theme='tip',
 cap_ml='ESIC വിഹിതം ഓരോ മാസവും കഴിഞ്ഞ് പതിനഞ്ച് ദിവസത്തിനുള്ളിൽ അടയ്ക്കണം. രണ്ട് ആറു മാസ കാലയളവുകളിലായാണ് ഇതിന്റെ കണക്കുകൾ വരുന്നത്. നിങ്ങളുടെ സ്ഥാപനം കൃത്യസമയത്ത് ഇത് അടയ്ക്കുന്നുണ്ടോ?',
 cap_en='ESIC contributions must be deposited within 15 days of the month end. There are two 6-month contribution periods to track. Does your firm pay this on time?',
 cap_mg='ESIC vihitham oro masavum kazhinju pathinanju divasathinullil adaykkanam. Randu aaru masa kalayalavukalilayanu ithinte kanakukal varunnathu. Ningalude sthaphanam krithyasamayathu ithu adaykkunnundo?')

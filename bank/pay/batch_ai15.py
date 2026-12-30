# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd075', 'salary_split', 'B', 'office', 'ബേസിക് ശമ്പളം\nഅമ്പത് ശതമാനം വേണമെന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫിന്റെ ശമ്പളത്തിൽ ബേസിക് ശമ്പളം 50 ശതമാനം വേണം എന്ന് പറയുന്നത് ശരിയാണോ?'), ('V', 'V', 'നേഹ, അലവൻസുകൾ കൂട്ടി നൽകിയാൽ പിഎഫ് തുക കുറയ്ക്കാൻ കഴിയില്ലേ?'), ('A', 'A', 'പുതിയ ലേബർ കോഡ് അനുസരിച്ച് അലവൻസ് 50 ശതമാനത്തിൽ കൂടിയാൽ ബാക്കി തുക വേതനത്തിൽ കൂട്ടും.'), ('V', 'wide', 'അതുകൊണ്ട് ശമ്പള ഘടന നിയമപ്രകാരം കൃത്യമായി ക്രമീകരിക്കണം.')],
 'ശമ്പള ഘടനയിലെ തെറ്റുകൾ\nപിന്നീട് വലിയ ബാധ്യതയാകും', topics.CTAS['pay'][1], theme='crm',
 cap_ml='ജീവനക്കാരുടെ ശമ്പള ഘടന നിശ്ചയിക്കുമ്പോൾ അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ കൂടരുത്. ലേബർ കോഡ് നിയമങ്ങൾ പാലിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക. നിങ്ങളുടെ ശമ്പള ഘടന മാറ്റേണ്ടതുണ്ടോ?',
 cap_en='Are your allowances structured correctly under the Labour Codes? Allowances exceeding fifty percent of total pay get added back to wages. Is your salary structure fully compliant?',
 cap_mg='Jeevanakkaarude shambala ghadana nishchayikkumbol allowances 50 percentil koodaruth. Labour code niyamangal paalikkunnundenn urappaakkuka. Ningalude shambala ghadana maattendathundo?')

duo('pyd076', 'ten_staff', 'A', 'office', 'ESIC വിഹിതം മാസത്തിൽ\nഎന്ന് അടയ്ക്കണം?', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരുടെ ESIC തുക സ്ഥാപനം എപ്പോഴാണ് അടയ്ക്കേണ്ടത്?'), ('V', 'V', 'നേഹ, ശമ്പളം കൊടുത്തു കഴിഞ്ഞാൽ എപ്പോൾ വേണമെങ്കിലും അടച്ചാൽ പോരേ?'), ('A', 'A', 'ഓരോ മാസവും കഴിഞ്ഞു വരുന്ന 15 ദിവസത്തിനകം തുക അടയ്ക്കണം.'), ('V', 'wide', 'തീയതി തെറ്റിയാൽ പിഴയും പലിശയും അടയ്ക്കേണ്ടി വരും.')],
 'ESIC അടയ്ക്കാൻ പതിനഞ്ചാം\nതീയതി വരെ സമയം', topics.CTAS['pay'][0], theme='new',
 cap_ml='ഇഎസ്ഐ ആനുകൂല്യമുള്ള സ്ഥാപനങ്ങൾ അടവ് തീയതികൾ പാലിക്കേണ്ടതുണ്ട്. ഓരോ മാസത്തെയും വിഹിതം അടുത്ത മാസം 15-നകം അടയ്ക്കണം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ അടവുകൾ കൃത്യമാണോ?',
 cap_en='Do you know the exact deadline for depositing ESIC contributions? It must be deposited within fifteen days of the end of each month. Are you making your compliance payments on time?',
 cap_mg='ESI aanukoolyamulla sthaapanangal adavu theeyathikal paalikkendathund. Oro maasatheyum vihitham adutha maasam 15-nakam adaykkanam. Ningalude sthaapanathil adavukal krithyamaano?')

duo('pyd077', 'ten_staff', 'B', 'office', 'ജീവനക്കാരുടെ ESIC\nപങ്കാളിത്ത വിഹിതം എത്രയാണ്?', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരുടെ ESIC പദ്ധതിയിൽ മുതലാളിയും തൊഴിലാളിയും എത്ര തുക വീതം നൽകണം?'), ('V', 'V', 'നേഹ, എല്ലാവരുടെയും ശമ്പളത്തിൽ നിന്ന് ഒരേ ശതമാനമാണോ പിടിക്കുന്നത്?'), ('A', 'A', 'തൊഴിലാളി 0.75 ശതമാനവും തൊഴിലുടമ 3.25 ശതമാനവും വിഹിതം നൽകണം.'), ('V', 'wide', 'ദിവസക്കൂലി 176 രൂപയിൽ താഴെയുള്ളവർ സ്വന്തം വിഹിതം നൽകേണ്ടതില്ല.')],
 'കുറഞ്ഞ കൂലിയുള്ളവർക്ക്\nതൊഴിലാളി വിഹിതം വേണ്ട', topics.CTAS['pay'][0], theme='crm',
 cap_ml='ഇഎസ്ഐ പദ്ധതിയിൽ ജീവനക്കാരന്റെയും തൊഴിലുടമയുടെയും വിഹിതം വ്യത്യസ്തമാണ്. കുറഞ്ഞ ദിവസക്കൂലിയുള്ള തൊഴിലാളികൾക്ക് ആനുകൂല്യമുണ്ട്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇഎസ്ഐ പിടിക്കുന്നുണ്ടോ?',
 cap_en='Understanding ESIC contribution shares is crucial for employer compliance. Employees pay 0.75 percent while employers pay 3.25 percent. Do you manage payroll deductions correctly?',
 cap_mg='ESI padhathiyil jeevanakkaaranreyum thozhiludamayudeyum vihitham vyathyasthamaanu. Kuranja divasakooliyulla thozhilaalikalppu aanukoolyamund. Ningalude sthaapanathil ESI pidikkunnundo?')

duo('pyt080', 'first_hire', 'A', 'office', '3 കാര്യം: പേറോൾ\nതുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, സ്ഥാപനത്തിൽ ആദ്യമായി പേറോൾ ക്രമീകരിക്കുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'നേഹ, ശമ്പളം കൊടുത്തു തീർക്കുന്നതിന് പുറമേ മറ്റു നിയമവശങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'നിയമന കത്ത് നൽകുക, ശമ്പള രജിസ്റ്റർ സൂക്ഷിക്കുക, ഇഎസ്ഐ പരിധി നോക്കുക.'), ('V', 'wide', 'ഇവ കൃത്യമായി പാലിച്ചാൽ ഭാവിയിലെ ലേബർ പരിശോധനകൾ പേടിക്കണ്ട.')],
 'നിയമപരമായ രേഖകൾ\nതുടക്കത്തിലേ ഉറപ്പാക്കൂ', topics.CTAS['pay'][1], theme='tip',
 cap_ml='പേറോൾ സിസ്റ്റം കൃത്യമാക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. അപ്പോയിന്റ്മെന്റ് ലെറ്ററും വേജ് രജിസ്റ്ററും നിർബന്ധമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Set up your company payroll with essential legal documents from day one. Proper registers and appointment letters save you from future disputes. What questions do you have on this? Comment below.',
 cap_mg='Payroll system krithyamaakkaan ee kaaryangal shraddhikkuka. Appointment letterum wage registerum nirbandhamaanu. Ningalkk ithil enth samshayamaanu? Comment cheyyoo, nalla chodhyangalkk njangal reel cheyyum.')


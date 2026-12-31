# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd105', 'ten_staff', 'A', 'gym', 'ശമ്പളത്തിലെ അലവൻസ് മാറ്റുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ജസ്റ്റിനേ, ശമ്പളത്തിൽ അലവൻസുകൾ ഉൾപ്പെടുത്തുമ്പോൾ പരിധികൾ ഉണ്ട്.'), ('V', 'V', 'റിയാ, ചില തുകകൾ വീണ്ടും വേതനത്തോടൊപ്പം ചേർക്കേണ്ടി വരാം.'), ('A', 'A', 'ഇത് പരിശോധനകളിൽ വളരെ പ്രധാനപ്പെട്ട ഒരു കാര്യമാണ്.'), ('V', 'wide', 'നിയമപരമായ വ്യവസ്ഥകൾ പാലിച്ചു മാത്രം കണക്കുകൾ തയ്യാറാക്കുക.')],
 'ശരിയായ കണക്ക്\nതർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['pay'][0], theme='faq',
 cap_ml='ശമ്പളത്തിലെ അലവൻസ് കണക്കാക്കുന്ന രീതി. ഇതുപോലുള്ള സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='How to calculate allowances in salary. Comment your doubts.',
 cap_mg='Sambalathile allowance kanakkunna reethi. Comment cheyyoo.')

desk('pyk006', 'ten_staff', 'A', 'ESIC അടയ്ക്കാൻ ഏത് തീയതി വരെ?', [('W', 'wide', 'ജീവനക്കാരുടെ ESIC അടയ്ക്കാൻ മാസം ഏത് തീയതി വരെ സമയമുണ്ട്?'), ('K', 'react:mouth', 'മാസം കഴിഞ്ഞ് 15 ദിവസത്തിനകം. പക്ഷേ പത്ത് പേരുണ്ടെങ്കിൽ മാത്രം.'), ('W', 'close', 'പത്ത് പേര് കഴിഞ്ഞാൽ ഞാൻ ഉടൻ ESIC ചേർക്കണോ?'), ('K', 'panel:office', 'ശരത് പത്താമത്തെ ആളെ എടുത്തപ്പോൾ തന്നെ ESIC ചേർത്തു.'), ('K', 'panel:bank', 'അവൻ മാസാവസാനം കഴിഞ്ഞ് 15 ദിവസത്തിനകം അടച്ചു, കണക്ക് വെച്ചു.'), ('W', 'think:calendar', 'ഞാൻ ഓരോ മാസവും തീയതി കുറിച്ച് വെക്കണം, മറക്കരുത്.'), ('K', 'panel:scale', 'ജീവനക്കാരൻ 0.75 ശതമാനം, തൊഴിലുടമ 3.25 ശതമാനം.'), ('K', 'panel:clock', 'രണ്ട് കാലയളവ്: ഏപ്രിൽ-സെപ്റ്റംബർ, ഒക്ടോബർ-മാർച്ച്.'), ('W', 'gag:shake', 'അയ്യോ, ഞാൻ ഇതുവരെ തീയതി കണക്കാക്കിയിട്ടില്ല!'), ('K', 'react:laugh', 'ഇന്ന് തന്നെ കലണ്ടറിൽ കുറിച്ച് വെക്കൂ, കണക്ക് ശരിയാക്കൂ.'), ('W', 'close', 'ശരി, ഇന്ന് തന്നെ തീയതി കുറിച്ച് വെക്കാം, കണക്കും.')],
 'തീയതി കുറിച്ചാൽ\nകുഴപ്പം ഇല്ല', topics.CTAS['pay'][0], example='ശരത്', theme='new', opener='calendar',
 cap_ml='പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാരുള്ള സ്ഥാപനത്തിന് ESIC ബാധകമാണ്. മാസം കഴിഞ്ഞ് 15 ദിവസത്തിനകം അടയ്ക്കണം; ജീവനക്കാരൻ 0.75 ശതമാനം, തൊഴിലുടമ 3.25 ശതമാനം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ESIC ഉണ്ടോ?',
 cap_en="ESIC applies to establishments with 10 or more employees. Deposit within 15 days of the month's end; employee share 0.75%, employer share 3.25%. Does your establishment have ESIC?",
 cap_mg='പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ള സ്ഥാപനത്തിന് ESIC ബാധകം. മാസാവസാനം കഴിഞ്ഞ് 15 ദിവസത്തിനകം അടയ്ക്കണം; 0.75% ജീവനക്കാരൻ, 3.25% തൊഴിലുടമ. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ESIC ഉണ്ടോ?')


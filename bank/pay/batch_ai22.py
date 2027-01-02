# pay: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('pyd106', 'ten_staff', 'A', 'office', '10 പേരായപ്പോൾ\nഇഎസ്ഐ വന്നോ?', [('A', 'wide', 'രാഹുലേ, പത്താമത്തെ സ്റ്റാഫിനെ എടുത്തു, പക്ഷെ ഇഎസ്ഐ രജിസ്റ്റർ ചെയ്യാൻ വിട്ടുപോയി.'), ('V', 'V', 'നേഹ, അത് വലിയ കുഴപ്പമാകുമോ? ഇപ്പോൾ തന്നെ പത്തുപേരില്ലേ?'), ('A', 'A', 'പത്തോ അതിലധികമോ ജീവനക്കാരുള്ള സ്ഥാപനങ്ങൾക്ക് ESIC നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'പത്ത് ജീവനക്കാരായാൽ\nESIC മറക്കരുത്', topics.CTAS['pay'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സ്ഥാപനത്തിൽ പത്തോ അതിലധികമോ ജീവനക്കാരുണ്ടോ? ESIC രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. ഇത് കൃത്യമായി ചെയ്തിട്ടുണ്ടോ എന്ന് പരിശോധിക്കൂ.',
 cap_en='Do you have 10 or more employees? ESIC registration is mandatory for your establishment. Are you compliant with the rules?',
 cap_mg='Ningale sthapanathil pathu perundenkil ESIC nirbandham aanu. Ithu krithyamayi cheythittundo? Enthu samshayamundenkilum chodhikkoo.')

duo('pyd108', 'salary_split', 'B', 'library', 'ശമ്പളത്തിൽ അലവൻസ്\nകൂടുതലാണോ?', [('A', 'wide', 'അനൂപേ, ശമ്പളത്തിൽ അലവൻസ് കൂട്ടി കാണിച്ചാൽ പിഎഫ് കുറയ്ക്കാമെന്ന് കരുതി.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് നടക്കില്ല, അലവൻസിന് ഇപ്പോൾ കൃത്യമായ പരിധിയുണ്ട്.'), ('A', 'A', 'അലവൻസ് ശമ്പളത്തിന്റെ അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് വേതനമായി കൂട്ടും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'അലവൻസ് അമ്പത് ശതമാനം\nപരിധി ശ്രദ്ധിക്കൂ', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ശമ്പള ഘടന ശരിയാണോ? അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് നിങ്ങളുടെ പിഎഫ് കണക്കിനെ ബാധിക്കും. ശമ്പള ഘടന കൃത്യമാക്കാൻ സഹായിക്കാം.',
 cap_en='Is your salary structure correct? If allowances exceed 50% of the total pay, they are added back to wages for compliance. Need help with payroll?',
 cap_mg='Salary structure shariyanonno? Allowance 50% kooduthal aanel athu wages aayi koottum. Payroll shariyakkan sahayikkam.')

duo('pyd110', 'first_hire', 'B', 'beach', 'നിയമന കത്ത്\nനൽകാറുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, ആളെ എടുത്തു, ജോലി തുടങ്ങി. അപ്പോയിന്റ്മെന്റ് ലെറ്റർ ഒക്കെ നിർബന്ധമാണോ?'), ('V', 'V', 'ദിവ്യേ, അതെ, പുതിയ ലേബർ കോഡുകൾ പ്രകാരം അത് വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'ഓരോ ജീവനക്കാരനും രേഖാമൂലമുള്ള നിയമന കത്ത് നൽകേണ്ടത് നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nനിർബന്ധമായും നൽകൂ', topics.CTAS['pay'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ജീവനക്കാർക്ക് നിയമന കത്ത് നൽകിയിട്ടുണ്ടോ? പുതിയ ലേബർ നിയമങ്ങൾ പ്രകാരം ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ ബിസിനസ് സുരക്ഷിതമാക്കാൻ ഇത് ശ്രദ്ധിക്കൂ.',
 cap_en='Do you issue appointment letters to all employees? Under the new Labour Codes, it is mandatory to provide written letters. Is your business compliant?',
 cap_mg='Staffinu appointment letter kodukkunnundo? Puthiya Labour Code prakaram ithu nirbandham aanu. Ithu ningal nerittittundo? Send this to a friend starting a shop.')

duo('pyt112', 'ten_staff', 'A', 'gym', '3 കാര്യം:\nഇഎസ്ഐ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ജസ്റ്റിനേ, മാസം തോറും ഇഎസ്ഐ അടയ്ക്കാൻ വൈകുന്നു, എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'റിയാ, തീയതിയും ശമ്പള പരിധിയും കൃത്യമായി അറിഞ്ഞിരിക്കണം.'), ('A', 'A', 'ഓരോ മാസത്തെയും തുക അടുത്ത മാസം പതിനഞ്ചിനുള്ളിൽ അടച്ചിരിക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഇഎസ്ഐ തീയതികൾ\nതെറ്റിക്കാതെ നോക്കൂ', topics.CTAS['pay'][0], theme='tip',
 cap_ml='ഇഎസ്ഐ വിഹിതം കൃത്യസമയത്ത് അടയ്ക്കാറുണ്ടോ? പതിനഞ്ചാം തീയതിക്ക് മുൻപ് ഇത് ചെയ്തില്ലെങ്കിൽ പിഴ വരാൻ സാധ്യതയുണ്ട്. ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='Are you paying ESIC contributions on time? Missing the 15th of the month deadline can lead to penalties. Keep these 3 things in mind.',
 cap_mg='ESIC adaykkan vaikiyaal pizha varum. Masam 15-nu munpu thanne adaykkan sradhikkoo. Ithu ningal nerittittundo? Call us for help.')

screen('pys002', 'first_hire', 'A', 'ഇന്റേണുകൾക്ക് ശമ്പളം\nകൊടുക്കണോ?', [({'t': 'sheet', 'title': 'Intern List', 'cols': ['Name', 'Role', 'Stipend'], 'rows': [['Rahul', 'Dev', '0'], ['Anu', 'Design', '0'], ['Meera', 'Sales', '0']], 'mark': 0, 'empty': [[0, 2], [1, 2], [2, 2]]}, 'ഇന്റേണുകൾക്ക് സ്റ്റൈപൻഡ് കൊടുക്കാറുണ്ടോ?'), ({'t': 'docs', 'title': 'Internship Policy', 'items': ['Agreement.pdf', 'Stipend_Terms.pdf'], 'who': ['Founder', 'Intern'], 'q': 'Are stipends mandatory?'}, 'സ്റ്റൈപൻഡ് കൊടുക്കാത്തത് നിയമപരമായി ശരിയാണോ?'), ({'t': 'chat', 'name': 'Intern', 'msgs': [[0, 'Sir, is there any monthly stipend?'], [1, 'We are an early stage startup.'], [0, 'Understood, but checking rules.']]}, 'ഇന്റേൺഷിപ്പ് നിയമങ്ങൾ വ്യക്തമായി അറിയാമോ?'), ({'t': 'title', 'text': 'ഇത് നിങ്ങൾ\nനേരിട്ടിട്ടുണ്ടോ?'}, 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?'), ({'t': 'title', 'text': 'ഇതിന് ഞങ്ങളുടെ\nകയ്യിൽ പരിഹാരമുണ്ട്'}, 'ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്')],
 'വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ', topics.CTAS['pay'][1], theme='crm',
 cap_ml='ഇന്റേണുകൾക്ക് സ്റ്റൈപൻഡ് കൊടുക്കാറുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ, അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Do you pay a stipend to interns? We have a solution for this. Call or WhatsApp us.',
 cap_mg='Interns-nu stipend kodukkaaru undo? Ithinu njangalude kayyil pariharamund. Vilikkoo, allenkil WhatsApp cheyoo.')


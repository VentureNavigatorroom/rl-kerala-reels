# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

toon('hxx10', 'shop_staff', 'B', {'A': 'നിഖിൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആര്യ'}, 'പത്താമത്തെ സ്റ്റാഫ്.\nESIC ഉം POSH കമ്മിറ്റിയും?', [('A', 'പത്ത് ജീവനക്കാരായി, അപ്പൂപ്പാ. ESIC ഉം POSH കമ്മിറ്റിയും വേണോ?'), ('B', 'പത്തോ അതിൽ കൂടുതലോ ആൾ ഉണ്ടെങ്കിൽ ESIC വേണം — ജീവനക്കാരുടെ ഇൻഷുറൻസ്.'), ('A', 'പിന്നെ POSH കമ്മിറ്റി എന്തിനാ?'), ('B', 'POSH — ഓഫീസിലെ ലൈംഗിക പീഡന പരാതി കേൾക്കാൻ ഒരു ഇന്റേണൽ കമ്മിറ്റി.')],
 {'title': 'പത്ത് ജീവനക്കാർ ആയാൽ', 'rows': [('എണ്ണം', 'പത്തോ അതിൽ കൂടുതലോ'), ('ഇൻഷുറൻസ്', 'ESIC വേണം'), ('പരാതി', 'POSH ഇന്റേണൽ കമ്മിറ്റി')], 'total': ('ഓർക്കണം', 'രണ്ടും ഒരുമിച്ച് വേണം')},
 ['പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉണ്ടെങ്കിൽ ESIC വേണം.', 'അതേ കണക്കിൽ POSH ഇന്റേണൽ കമ്മിറ്റിയും വേണം.'],
 'പത്ത് ജീവനക്കാരിൽ ESIC ഉം\nPOSH കമ്മിറ്റിയും ഉണ്ടാകണം.', topics.CTAS['hire'][0], mentor='B', series='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്', ep=10, next='ഇരുപതാമത്തെ ആൾ ജോയിൻ ചെയ്താൽ?', scene='office', theme='new',
 cap_ml='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്, എപ്പിസോഡ് 10: നിഖിലിന്റെ പത്താമത്തെ ജീവനക്കാരൻ ജോയിൻ ചെയ്തു. പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉണ്ടെങ്കിൽ ESIC ഇൻഷുറൻസും POSH ഇന്റേണൽ കമ്മിറ്റിയും വേണം എന്നാണ് അപ്പൂപ്പൻ പറയുന്നത്. നിങ്ങളുടെ കടയിൽ എത്ര ജീവനക്കാർ ഉണ്ട്? അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്തോളൂ.',
 cap_en="Nikhil's First Staff, episode 10: Nikhil's tenth employee joins. Appoopan explains that once there are ten or more employees, ESIC insurance and a POSH internal committee are needed. How many people work in your shop or office? Follow so you don't miss the next episode.",
 cap_mg="Nikhil's First Staff, episode 10: Nikhil-nte pathaamathe staff join cheythu. Patho athil kooduthalo jeevanakkar aanenkil ESIC insurance-um POSH internal committee-um venam ennanu Appoopan parayunnathu. Ningalude kadayil ethra staff undu? Next episode miss aakathirikkan follow cheyyu.")

desk('hxk001', 'first_employee', 'A', 'സ്റ്റാഫിന് നിയമന ഉത്തരവ്\nനൽകിയില്ലെങ്കിൽ പിഴയോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ സ്റ്റാഫിന് നിയമന ഉത്തരവ് നൽകിയില്ലെങ്കിൽ എനിക്ക് പിഴ കിട്ടുമോ?'), ('K', 'react:shock', 'പിഴയല്ല കാര്യം. ലേബർ കോഡ് പ്രകാരം ഓരോ ജീവനക്കാരനും നിയമന ഉത്തരവ് വേണം.'), ('W', 'close', 'അവൾക്ക് ജോലി പരിചയം ഉണ്ടല്ലോ, പിന്നെ എന്തിനാ ലെറ്റർ?'), ('K', 'panel:docs', 'അമല ജോലി തുടങ്ങും മുൻപ് അവളുടെ ജോലി വിവരണം, സമയം, ശമ്പളം എഴുതിയ നിയമന ഉത്തരവ് വാങ്ങി.'), ('K', 'panel:tick', 'ലേബർ കോഡ് പ്രകാരം എല്ലാ ജീവനക്കാർക്കും നിയമന ഉത്തരവ് നിർബന്ധമാണ്.'), ('W', 'think:office', 'ഇത് കമ്പനിക്കും സ്റ്റാഫിനും സുരക്ഷിതമല്ലേ എന്ന് തോന്നും.'), ('K', 'panel:docs', 'ജോലി എഴുതുമ്പോൾ ചുമതല, നൈപുണ്യം, സമയം, സ്ഥലം, ശമ്പളം, റിപ്പോർട്ടിംഗ് വ്യക്തമാക്കണം.'), ('K', 'panel:shield', 'വേതനത്തിന്റെ 50 ശതമാനത്തിൽ കൂടുതൽ അലവൻസ് വേതനത്തോടൊപ്പം ചേർക്കണം.'), ('W', 'gag:papers', 'അയ്യോ, ഇത്രയും കാര്യങ്ങൾ ഞാൻ എങ്ങനെ ഓർക്കും!'), ('K', 'react:laugh', 'സാരമില്ല, നിയമങ്ങൾ പാലിച്ചാൽ ബിസിനസ് സുഗമമായി മുന്നോട്ട് കൊണ്ടുപോകാം.')],
 'നിയമന ഉത്തരവ് നൽകൂ\nബിസിനസ് സുരക്ഷിതം', topics.CTAS['hire'][1], example='അമല', theme='faq', opener='notice',
 cap_ml='പുതിയ ജീവനക്കാർക്ക് നിയമന ഉത്തരവ് നൽകണം. വേതനത്തിന്റെ 50 ശതമാനത്തിൽ കൂടുതൽ അലവൻസ് വേതനത്തോടൊപ്പം ചേർക്കണം. നിങ്ങളുടെ ബിസിനസിൽ ഇത് പാലിക്കുന്നുണ്ടോ?',
 cap_en='Every employee needs an appointment letter under the Labour Codes. Allowances above 50% of pay are added back to wages. Is your business following this?',
 cap_mg='പുതിയ ജീവനക്കാർക്ക് നിയമന ഉത്തരവ് നൽകണം. വേതനത്തിന്റെ 50 ശതമാനത്തിൽ കൂടുതൽ അലവൻസ് വേതനത്തോടൊപ്പം ചേർക്കണം. നിങ്ങളുടെ ബിസിനസിൽ ഇത് പാലിക്കുന്നുണ്ടോ?')


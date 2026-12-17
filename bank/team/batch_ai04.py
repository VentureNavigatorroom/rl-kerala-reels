# team: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd040', 'posh_ten', 'B', 'office', 'പത്ത് ജീവനക്കാരുണ്ടോ?\nPOSH കമ്മിറ്റി വേണം', [('A', 'wide', 'രാഹുലേ, പത്ത് ജീവനക്കാരുള്ള സ്ഥാപനത്തിലെ POSH കമ്മിറ്റി നിർബന്ധമാണോ?'), ('V', 'V', 'നേഹ, പാർട്ട് ടൈം ജീവനക്കാരെയും ഇതിൽ എണ്ണുമോ?'), ('A', 'A', 'എണ്ണും. മുതിർന്ന സ്ത്രീ അധ്യക്ഷയായി കമ്മിറ്റി ഉണ്ടാക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ വലിയ പിഴ വരാൻ സാധ്യതയുണ്ട്.')],
 'നിയമം പാലിക്കുക\nസ്ഥാപനം സുരക്ഷിതമാക്കുക', topics.CTAS['team'][0], theme='faq',
 cap_ml='പത്തോ അതിലധികമോ ജീവനക്കാരുള്ള സ്ഥാപനങ്ങളിൽ POSH ഇൻ്റേണൽ കമ്മിറ്റി നിർബന്ധമാണ്. പാർട്ട് ടൈം ജീവനക്കാരെയും ഇതിൽ കണക്കാക്കും. സ്ഥാപനത്തിലെ നിയമങ്ങൾ കൃത്യമായി പാലിക്കുന്നുണ്ടോ?',
 cap_en='Internal Committee under POSH Act is mandatory for workplaces with 10 or more employees. Part-time staff and interns are counted. Are you compliant?',
 cap_mg='Patho athiladhikamo jeevanakkarulla sthapanangalil POSH committee nirbandhamanu. Niyamangal krithyamayi palikkunundo?')

duo('wxd041', 'resignation', 'A', 'library', 'ഒരു വർഷം ജോലി ചെയ്താൽ\nഗ്രാറ്റുവിറ്റി കിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, ജീവനക്കാരുടെ ഗ്രാറ്റുവിറ്റി ലഭിക്കാൻ എത്ര വർഷത്തെ സേവനം വേണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, അഞ്ച് വർഷം തികയണ്ടേ ഇതിന്?'), ('A', 'A', 'സ്ഥിരം ജീവനക്കാർക്ക് അഞ്ച് വർഷവും ഫിക്സഡ് ടേമിന് ഒരു വർഷവുമാണ്.'), ('V', 'wide', 'നിയമങ്ങൾ മുൻകൂട്ടി മനസ്സിലാക്കി ബിസിനസ്സ് ചെയ്യൂ.')],
 'ഗ്രാറ്റുവിറ്റി നിയമങ്ങൾ\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['team'][1], theme='new',
 cap_ml='സ്ഥിരം ജീവനക്കാർക്ക് അഞ്ച് വർഷത്തെ സേവനത്തിന് ശേഷമാണ് ഗ്രാറ്റുവിറ്റി ലഭിക്കുന്നത്. എന്നാൽ ഫിക്സഡ് ടേം ജീവനക്കാർക്ക് ഒരു വർഷത്തെ സേവനം മതിയാകും. ടീം അംഗങ്ങളുടെ ഗ്രാറ്റുവിറ്റി നിബന്ധനകൾ അറിയാമോ?',
 cap_en='Gratuity applies after 5 years of continuous service for permanent employees, but only 1 year for fixed-term contract staff. Know your HR obligations.',
 cap_mg='Sthiram jeevanakkarkku 5 varshavum fixed term staffinathine 1 varshavum service venam gratuity labhikkan. Ee niyamanibandhanakal ariyamano?')

duo('wxd042', 'warning_process', 'B', 'rooftop', 'സ്റ്റാഫിനെ പിരിച്ചുവിടും മുൻപ്\nഇത് ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'ശ്യാമേ, ജീവനക്കാരെ പിരിച്ചുവിടുന്ന പ്രോസസ്സ് പെട്ടെന്ന് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ആര്യേ, നോട്ടീസ് കൊടുത്താൽ ഉടൻ മാറ്റാൻ കഴിയില്ലേ?'), ('A', 'A', 'കാര്യം വ്യക്തമാക്കുകയും കാരണം പറയാൻ അവസരം നൽകുകയും വേണം.'), ('V', 'wide', 'മുന്നറിയിപ്പുകൾ എഴുതി സൂക്ഷിക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'കാരണം കേൾക്കൂ\nനിയമപരമായി മാത്രം പ്രവർത്തിക്കൂ', topics.CTAS['team'][1], theme='crm',
 cap_ml='ഒരു ജീവനക്കാരനെ പിരിച്ചുവിടുന്നതിന് മുൻപ് കൃത്യമായ നോട്ടീസും മറുപടി പറയാനുള്ള അവസരവും നൽകണം. മുന്നറിയിപ്പുകൾ രേഖാമൂലം നൽകുന്നത് സ്ഥാപനത്തിന് സുരക്ഷിതത്വമേകും. സ്ഥാപനത്തിൽ കൃത്യമായ എച്ച്ആർ പ്രോസസ്സ് ഉണ്ടോ?',
 cap_en='Termination requires due process: document warnings and allow the employee a fair chance to explain. Is your HR termination process legally sound?',
 cap_mg='Jeevanakkare pirichuvidum munpu warning ezhuthi nalkukayum karanam parayan avasaram nalkukayum venam. Ningalude process krithyamano?')

duo('wxd043', 'final_settlement', 'B', 'gym', 'സ്റ്റാഫ് ജോലി വിടുമ്പോൾ\nഇത് വാങ്ങാൻ മറക്കല്ലേ', [('A', 'wide', 'ജസ്റ്റിനേ, ജീവനക്കാർ ജോലി വിടുമ്പോഴുള്ള എക്സിറ്റ് ചെക്ക്ലിസ്റ്റ് എന്തൊക്കെയാണ്?'), ('V', 'V', 'റിയാ, അവസാന ദിവസം എന്തൊക്കെയാണ് തിരികെ വാങ്ങേണ്ടത്?'), ('A', 'A', 'ലാപ്ടോപ്പ്, ഡാറ്റ, അക്കൗണ്ട് ആക്സസ് എന്നിവ തിരികെ വാങ്ങണം.'), ('V', 'wide', 'അവസാന ദിവസം തന്നെ ഇവ കൃത്യമായി സ്വന്തമാക്കണം.')],
 'പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['team'][1], theme='faq',
 cap_ml='ജീവനക്കാർ ജോലി വിടുമ്പോൾ സ്ഥാപനത്തിന്റെ ഡാറ്റ, ലാപ്ടോപ്പ്, സിസ്റ്റം ആക്സസുകൾ എന്നിവ അവസാന ദിവസം തന്നെ തിരികെ വാങ്ങണം. ബിസിനസ്സ് നടത്തുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Ensure asset recovery and access revocation on the employee's last working day as part of your exit checklist. Send this to a friend running a business.",
 cap_mg='Jeevanakkar jolividumbol laptop, data, accessukal krithyamayi thirike vanganam. Business nadathunna koottukaranu ithu ayachu kodukkoo.')

duo('wxd044', 'resignation', 'B', 'metro', 'റിലീവിംഗ് ലെറ്ററും എക്സ്പീരിയൻസും\nഒന്നു തന്നെയാണോ?', [('A', 'wide', 'കിരണേ, ജീവനക്കാർക്കുള്ള റിലീവിംഗ് ലെറ്ററും എക്സ്പീരിയൻസ് ലെറ്ററും ഒന്നാണോ?'), ('V', 'V', 'അഞ്ജലീ, രണ്ടും രണ്ടായി നൽകേണ്ട കാര്യമുണ്ടോ?'), ('A', 'A', 'റിലീവിംഗ് ജോലി വിട്ടതിനും എക്സ്പീരിയൻസ് പരിചയ സമ്പത്തിനുമുള്ളതാണ്.'), ('V', 'wide', 'സ്ഥാപനത്തിൽ നിന്ന് രണ്ടും കൃത്യമായി നൽകണം.')],
 'സർട്ടിഫിക്കറ്റുകൾ കൃത്യമായി\nജീവനക്കാർക്ക് നൽകൂ', topics.CTAS['team'][0], theme='faq',
 cap_ml='റിലീവിംഗ് ലെറ്ററും എക്സ്പീരിയൻസ് ലെറ്ററും രണ്ടാണ്. ജീവനക്കാരൻ ജോലിയിൽ നിന്ന് വിടുതൽ നേടി എന്ന് വ്യക്തമാക്കുന്നതാണ് റിലീവിംഗ് ലെറ്റർ. എക്സിറ്റ് രേഖകൾ കൃത്യമായി നൽകാറുണ്ടോ?',
 cap_en='Relieving letter confirms official release from employment, while an experience letter states period and role. Do you issue both properly?',
 cap_mg='Relieving letterum experience letterum randaanu. Exit krithyamayi cheyyan ningalude sthapanathil ee rekhakal nalkarundo?')

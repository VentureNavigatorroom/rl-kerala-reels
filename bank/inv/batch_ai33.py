# inv: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd182', 'family_money', 'B', 'home', 'കുടുംബത്തിൽ നിന്ന് പണം എടുത്തോ? \nശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും', [('A', 'wide', 'അരുണേ, അളിയൻ തന്ന പത്തു ലക്ഷം ബിസിനസ്സിൽ ഇട്ടു. പേപ്പർ ഒന്നും വേണ്ടല്ലോ?'), ('V', 'V', 'സ്നേഹേ, ഫ്രണ്ട്സ് ആണെങ്കിലും ഫാമിലി ആണെങ്കിലും ഇൻവെസ്റ്റ്മെന്റ് കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('A', 'A', 'ഷെയറുകൾ നൽകി എഗ്രിമെന്റ് എഴുതി ROC പോർട്ടലിൽ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ബന്ധം പോകാൻ പണം മതി. എല്ലാം നിയമപരമായി തന്നെ ചെയ്യൂ.')],
 'ബന്ധങ്ങൾ നിലനിൽക്കാൻ \nരേഖകൾ നിർബന്ധം', topics.CTAS['inv'][0], theme='crm',
 cap_ml='കുടുംബത്തിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ നിക്ഷേപം വാങ്ങുമ്പോൾ പാലിക്കേണ്ട നിയമങ്ങൾ. എല്ലാം കൃത്യമായി ഡോക്യുമെന്റ് ചെയ്യണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Rules for taking investment from friends and family. Everything must be documented legally. What doubts do you have about this? Comment below and we will make a reel for the best questions.',
 cap_mg='Kudumbathil ninno suhruthukkalil ninno nikshepam vangumpol palikkenda niyamangal. Ellam krithyamayi document cheyyanam. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

duo('vd183', 'founder_raising', 'A', 'office', 'LLP-യിൽ ഇൻവെസ്റ്ററെ \nകൊണ്ടുവരാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ LLP ബിസിനസ്സിലേക്ക് ഒരു ഇൻവെസ്റ്ററെ കിട്ടി. ഇക്വിറ്റി കൊടുക്കാമോ?'), ('V', 'V', 'നേഹ, ഇല്ല. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് മാത്രമേ ഇക്വിറ്റി ഷെയറുകൾ നൽകാൻ കഴിയൂ.'), ('A', 'A', 'അപ്പോൾ ഇൻവെസ്റ്റ്മെന്റ് കിട്ടണമെങ്കിൽ LLP കമ്പനിയാക്കി മാറ്റണോ?'), ('V', 'wide', 'അതെ. ഇക്വിറ്റി ഫണ്ടിംഗ് വേണമെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് തന്നെ വേണം.')],
 'ഇക്വിറ്റി വേണമെങ്കിൽ \nപ്രൈവറ്റ് ലിമിറ്റഡ് മതി', topics.CTAS['inv'][0], theme='faq',
 cap_ml='ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തന്നെ വേണം. LLP അല്ലെങ്കിൽ പാർട്ണർഷിപ്പ് ബിസിനസ്സുകൾക്ക് ഷെയറുകൾ നൽകാൻ കഴിയില്ല. നിങ്ങളുടെ ബിസിനസ് ഏത് രീതിയിലാണ് രജിസ്റ്റർ ചെയ്തിരിക്കുന്നത്?',
 cap_en='Only private limited companies can accept equity investment. LLP or partnerships cannot issue shares. How is your business registered?',
 cap_mg='Equity nikshepam sweekarikkan private limited company thanne venam. LLP allel partnership businessukalkku shares nalkaan kazhiyilla. Ningalude business ethu reethiyilaanu register cheythirikkunnath?')

duo('vd184', 'nri_investor', 'A', 'beach', 'ഗൾഫിലെ സുഹൃത്ത് പണം തന്നു. \nRBI റിപ്പോർട്ട് ചെയ്തോ?', [('A', 'wide', 'നിഖിലേ, ദുബായിലുള്ള സുഹൃത്ത് വഴി ബിസിനസ്സിൽ ഫണ്ട് വന്നു. ഇനി എന്ത് ചെയ്യണം?'), ('V', 'V', 'ദിവ്യേ, പണം വന്നാൽ 30 ദിവസത്തിനുള്ളിൽ RBI പോർട്ടലിൽ FC-GPR റിപ്പോർട്ട് ചെയ്യണം.'), ('A', 'A', 'എല്ലാ എൻ ആർ ഐ നിക്ഷേപത്തിനും ഇത് വേണോ?'), ('V', 'wide', 'തിരിച്ചു കൊണ്ടുപോകാവുന്ന രീതിയിലുള്ള നിക്ഷേപമാണെങ്കിൽ ഇത് നിർബന്ധമാണ്.')],
 'വിദേശ നിക്ഷേപം \nRBI-യെ അറിയിക്കണം', topics.CTAS['inv'][1], theme='new',
 cap_ml='വിദേശത്തുള്ളവർ ബിസിനസ്സിൽ നിക്ഷേപിക്കുമ്പോൾ പാലിക്കേണ്ട കാര്യങ്ങൾ. 30 ദിവസത്തിനുള്ളിൽ റിപ്പോർട്ട് ചെയ്തില്ലെങ്കിൽ പിഴ വരാം. ഇത് നിങ്ങളുടെ ആ പ്രവാസിയായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important steps when an NRI invests in your business. Failure to report within 30 days can lead to penalties. Send this to your NRI friend.',
 cap_mg='Videshathullavar businessil nikshepikumpol palikkenda karyangal. 30 divasathinnullil report cheythillenkil pizha varam. Ithu ningalude aa pravasiyaaya suhruthinnu ayachu kodukkoo.')

duo('vd185', 'founder_raising', 'B', 'metro', 'പണം കിട്ടി. പക്ഷേ \nഉപയോഗിക്കാൻ പറ്റില്ല?', [('A', 'wide', 'കിരണേ, ഇൻവെസ്റ്റർ പണം ബാങ്കിൽ ഇട്ടു. അത് വെച്ച് സ്റ്റോക്ക് എടുക്കട്ടെ?'), ('V', 'V', 'അഞ്ജലീ, പാടില്ല. ഷെയറുകൾ നൽകി PAS-3 ഫോം ഫയൽ ചെയ്യുന്നത് വരെ കാക്കണം.'), ('A', 'A', 'എത്ര ദിവസം എടുക്കും ഇത് പൂർത്തിയാക്കാൻ?'), ('V', 'wide', 'പണം കിട്ടി 60 ദിവസത്തിനുള്ളിൽ ഷെയർ നൽകണം. അല്ലെങ്കിൽ പണം തിരികെ നൽകണം.')],
 'PAS-3 ഫയൽ ചെയ്യാതെ \nപണം എടുക്കരുത്', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്റ്മെന്റ് തുക ബാങ്കിൽ വന്നാൽ ഉടൻ ഉപയോഗിക്കാൻ കഴിയില്ല. ഷെയർ അലോട്ട്മെന്റ് പൂർത്തിയാക്കി ROC രേഖകൾ ഫയൽ ചെയ്യണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='You cannot use the investment money as soon as it hits the bank. Share allotment and ROC filing must be completed first. Want to know more?',
 cap_mg='Investment thuka bankil vannaal udan upayogikkaan kazhiyilla. Share allotment poorthiyaki ROC rekhakal file cheyyanam. Ithinekkurichu kooduthal ariyanam?')

duo('vd186', 'angel', 'A', 'rooftop', 'ഏഞ്ചൽ ടാക്സ് പേടി വേണ്ട. \nനിയമം മാറി', [('A', 'wide', 'ശ്യാമേ, പുതിയ ഇൻവെസ്റ്റർ വരുമ്പോൾ ഏഞ്ചൽ ടാക്സ് വരുമെന്ന് പേടിയുണ്ട്.'), ('V', 'V', 'ആര്യേ, ഇനി പേടിക്കേണ്ട. 2024-25 സാമ്പത്തിക വർഷം മുതൽ ഇത് പൂർണ്ണമായും ഒഴിവാക്കി.'), ('A', 'A', 'എല്ലാ തരം ഇൻവെസ്റ്റർമാർക്കും ഇത് ബാധകമാണോ?'), ('V', 'wide', 'അതെ. എല്ലാ ഇൻവെസ്റ്റർമാർക്കും ഇപ്പോൾ ഈ നികുതിയിൽ നിന്ന് ഇളവുണ്ട്.')],
 'ഏഞ്ചൽ ടാക്സ് ഇനി \nആർക്കും ബാധകമല്ല', topics.CTAS['inv'][0], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പുകൾക്ക് വലിയ ആശ്വാസമാണ് ഏഞ്ചൽ ടാക്സ് ഒഴിവാക്കിയത്. നിക്ഷേപം സ്വീകരിക്കുന്നത് ഇപ്പോൾ കൂടുതൽ എളുപ്പമാണ്. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്ത് തോന്നുന്നു?',
 cap_en='The abolition of angel tax is a huge relief for startups. Accepting investment is now much easier. What do you think about this?',
 cap_mg='Startuppukalkku valiya aashwasamaanu angel tax ozhivakkiyath. Nikshepam sweekarikkunnath ippol kooduthal eluppamaanu. Ithinekkurichu ningalkku enthu thonnunnu?')

toon('vx15', 'founder_raising', 'B', {'A': 'അരുൺ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ശരണ്യ'}, 'പണം അലോട്മെന്റ് ചെയ്യുന്നതും\nPAS-3 ഫയൽ ചെയ്യുന്നതും', [('A', 'അപ്പൂപ്പേ, പണം കിട്ടി അറുപത് ദിവസത്തിനകം അലോട്മെന്റ് ചെയ്യണം എന്ന് പറഞ്ഞല്ലോ.'), ('B', 'അനഘേ, പണം കിട്ടി അറുപത് ദിവസത്തിനകം അലോട്മെന്റ് ചെയ്യണം അല്ലെങ്കിൽ അടുത്ത പതിനഞ്ച് ദിവസത്തിനകം പണം തിരികെ നൽകണം.'), ('A', 'തിരികെ നൽകിയില്ലെങ്കിൽ എന്താണ് സംഭവിക്കുക?'), ('B', 'പന്ത്രണ്ട് ശതമാനം പലിശ നൽകേണ്ടി വരും. കൂടാതെ അലോട്മെന്റ് കഴിഞ്ഞു പതിനഞ്ച് ദിവസത്തിനകം PAS-3 ഫയൽ ചെയ്യുകയും വേണം.')],
 {'title': 'അലോട്മെന്റും ഫയലിംഗും', 'rows': [('അലോട്മെന്റ്', 'അറുപത് ദിവസത്തിനകം'), ('തിരികെ നൽകൽ', 'അടുത്ത പതിനഞ്ച് ദിവസത്തിനകം'), ('PAS-3', 'പതിനഞ്ച് ദിവസത്തിനകം')], 'total': ('പലിശ', 'പന്ത്രണ്ട് ശതമാനം')},
 ['പണം കിട്ടി അറുപത് ദിവസത്തിനകം അലോട്മെന്റ് നടത്തുക.', 'അലോട്മെന്റ് കഴിഞ്ഞു പതിനഞ്ച് ദിവസത്തിനകം PAS-3 ഫയൽ ചെയ്യുക.'],
 'അലോട്മെന്റ് നിയമങ്ങൾ കൃത്യമായി\nപാലിക്കുക. ഇല്ലെങ്കിൽ പിഴയും\nപലിശയും വരും.', topics.CTAS['inv'][1], mentor='B', series='അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്', ep=15, next='ടേം ഷീറ്റും ഉടമ്പടികളും അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ', scene='home', theme='faq',
 cap_ml='അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്, എപ്പിസോഡ് 15: പണം കിട്ടിയാൽ അലോട്മെന്റ് സമയബന്ധിതമായി ചെയ്യണം. PAS-3 ഫയൽ ചെയ്യാനും മറക്കരുത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Arun's First Funding, episode 15: Timely allotment and filing PAS-3 are crucial after receiving funds. What are your doubts on this? Comment below, and we will make a reel on good questions. Follow so you don't miss the next episode.",
 cap_mg='Aruninte Aaya Funding, episode 15: Panam kittiyal allotment thettikkaruthu. PAS-3 file cheyyuka. Ningalkku ithil enthu sanshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum. Adutha episode nashtappedadirikkan follow cheyyu.')

toon('vx16', 'founder_raising', 'B', {'A': 'അരുൺ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ശരണ്യ'}, 'ടേം ഷീറ്റും ഉടമ്പടികളും\nഅറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'അപ്പൂപ്പേ, ടേം ഷീറ്റ് ഒപ്പിട്ടാൽ ഉടനെ എല്ലാ കാര്യങ്ങളും ബാധകമാകുമോ?'), ('B', 'അനഘേ, ടേം ഷീറ്റ് പൊതുവെ നോൺ ബൈൻഡിംഗ് ആണ്. എന്നാൽ കോൺഫിഡൻഷ്യാലിറ്റി, എക്സ്ക്ലൂസിവിറ്റി പോലുള്ള ചില കാര്യങ്ങൾ ബാധകമാകും.'), ('A', 'അടുത്തതായി എന്തൊക്കെ രേഖകളാണ് ഒപ്പിടേണ്ടത്?'), ('B', 'ടേം ഷീറ്റിന് ശേഷം ഷെയർ സബ്സ്ക്രിപ്ഷൻ അഗ്രിമെന്റും ഷെയർഹോൾഡേഴ്സ് അഗ്രിമെന്റും ആണ് തയ്യാറാക്കേണ്ടത്.')],
 {'title': 'ടേം ഷീറ്റും ഉടമ്പടികളും', 'rows': [('ടേം ഷീറ്റ്', 'നോൺ ബൈൻഡിംഗ്'), ('ഒന്നാം രേഖ', 'SSA ഉടമ്പടി'), ('രണ്ടാം രേഖ', 'SHA ഉടമ്പടി')], 'total': ('പ്രധാന വ്യവസ്ഥ', 'രഹസ്യസ്വഭാവം')},
 ['ടേം ഷീറ്റിലെ കോൺഫിഡൻഷ്യാലിറ്റി വ്യവസ്ഥകൾ പാലിക്കുക.', 'SSA, SHA ഉടമ്പടികൾ കൃത്യമായി തയ്യാറാക്കുക.'],
 'ടേം ഷീറ്റിന് ശേഷം ഉടമ്പടികൾ\nഉറപ്പാക്കുക. നിയമപരമായ നടപടികൾ\nപാലിക്കുക.', topics.CTAS['inv'][0], mentor='B', series='അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്', ep=16, next='ഷെയർഹോൾഡേഴ്സ് അഗ്രിമെന്റും AoA മാറ്റങ്ങളും', scene='home', theme='faq',
 cap_ml='അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്, എപ്പിസോഡ് 16: ടേം ഷീറ്റ് ഒപ്പിടുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങളും തുടർന്ന് ഒപ്പിടേണ്ട ഉടമ്പടികളും എന്തൊക്കെയാണ്? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Arun's First Funding, episode 16: Know the binding terms in a term sheet and the subsequent agreements. What are your doubts on this? Comment below, and we will make a reel on good questions. Follow so you don't miss the next episode.",
 cap_mg='Aruninte Aaya Funding, episode 16: Term sheetum adutha agreementsumariyuka. Ningalkku ithil enthu sanshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum. Adutha episode nashtappedadirikkan follow cheyyu.')


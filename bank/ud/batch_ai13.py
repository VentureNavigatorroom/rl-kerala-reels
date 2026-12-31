# ud: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd105', 'supplier_unpaid', 'B', 'rooftop', 'ഉദ്യമുള്ള സാധനങ്ങൾ\nവാങ്ങിയ ബയർ പണം തന്നില്ലേ?', [('A', 'wide', 'ശ്യാമേ, സാധനം നൽകിയ ബയർ പണം തരാതെ വൈകിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, നിങ്ങൾക്ക് ഉദ്യം എംഎസ്എംഇ രജിസ്ട്രേഷൻ ഉണ്ടോ?'), ('A', 'A', 'ഉണ്ടെങ്കിൽ 45 ദിവസത്തിനകം ബയർ പണം തരണം.'), ('V', 'wide', 'വൈകിയാൽ പലിശ സഹിതം എംഎസ്എംഇ സംവിധാന വഴി ഈടാക്കാം.')],
 'വൈകുന്ന പണത്തിന്\nഉദ്യം സംരക്ഷണം', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനുള്ള ഉൽപ്പാദകർക്ക് ബയർമാർ 45 ദിവസത്തിനകം പണം നൽകണം. വൈകിയാൽ സംവിധാൻ പോർട്ടൽ വഴി പരാതി നൽകാം. ഈ വിവരത്തെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Buyers must pay micro and small units within 45 days. You can file complaints on MSME Samadhaan. Do you know about this rule?',
 cap_mg='Buyers 45 divasathinakam panam nalkanam. Samadhaan portal vazhi parathi nalkam. Ee vivaram ariyamo?')

duo('yd106', 'trader_ud', 'B', 'home', 'കച്ചവടക്കാർക്ക് ഉദ്യം\n45 ദിവസത്തെ പരിരക്ഷ തരുമോ?', [('A', 'wide', 'അരുണേ, റീട്ടെയിൽ കച്ചവടക്കാരുടെ ഉദ്യം രജിസ്ട്രേഷൻ എല്ലാത്തിനും സഹായിക്കുമോ?'), ('V', 'V', 'സ്നേഹേ, ഇല്ല, മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ് ഇത് ലഭിക്കുക.'), ('A', 'A', '45 ദിവസത്തെ പണം തിരികെ കിട്ടുന്ന നിയമം ഇവർക്ക് കിട്ടില്ല.'), ('V', 'wide', 'ഓരോ വിഭാഗത്തിന്റെ നിയമങ്ങൾ കൃത്യമായി മനസിലാക്കുക.')],
 'വ്യാപാരികൾക്ക് ലഭിക്കുക\nവായ്പാ മുൻഗണന മാത്രം', topics.CTAS['ud'][0], theme='new',
 cap_ml='വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ ലഭിക്കുമെങ്കിലും മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ് അർഹത. 45 ദിവസത്തെ പേയ്മെന്റ് നിയമം ഇവർക്ക് ബാധകമല്ല. നിങ്ങളുടെ സംശയങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Retail and wholesale traders get Udyam benefits only for priority sector lending. They do not get the 45-day payment protection. What are your thoughts?',
 cap_mg='Traders-nu Udyam priority sector lending-nu mathrame kittoo. 45-day protection kitilla. Ningalude abhiprayam enthanu?')

duo('yd107', 'service_unit', 'B', 'library', 'ഉദ്യം രജിസ്ട്രേഷൻ\nഎല്ലാ വർഷവും പുതുക്കണമോ?', [('A', 'wide', 'അനൂപേ, സർവീസ് സ്ഥാപനത്തിന്റെ ഉദ്യം രജിസ്ട്രേഷൻ പുതുക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ആവശ്യമില്ല.'), ('A', 'A', 'പക്ഷേ വിവരങ്ങളിൽ മാറ്റമുണ്ടെങ്കിൽ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഒരിക്കൽ എടുത്താൽ ആധാർ വഴി അത് എന്നും നിലനിൽക്കും.')],
 'ഉദ്യം രജിസ്ട്രേഷന്\nപുതുക്കൽ ആവശ്യമില്ല', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഒരു തവണ എടുത്താൽ മതിയെന്നും അത് പുതുക്കേണ്ടതില്ലെന്നും ഓർക്കുക. എന്നാൽ വിവരങ്ങളിൽ മാറ്റം വന്നാൽ ഓൺലൈനായി മാറ്റിനൽകാം. നിങ്ങളുടെ രജിസ്ട്രേഷൻ കൃത്യമാണോ?',
 cap_en='Udyam registration requires no renewal. Keep your business details updated on the portal. Have you updated your Udyam details?',
 cap_mg='Udyam registration renewal avashyamilla. Details portal-il update cheyyaam. Ningalude details accurate aano?')

duo('yd108', 'manufacturer', 'B', 'gym', 'പിഎംഇജിപി ലോൺ അപേക്ഷ\nഇപ്പോൾ സാധിക്കുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ഉദ്യം വച്ച് പിഎംഇജിപി സ്കീമിൽ ഇപ്പോൾ അപേക്ഷിക്കാമോ?'), ('V', 'V', 'റിയാ, ഇപ്പോൾ പുതിയ അപേക്ഷകൾ പോർട്ടലിൽ താൽക്കാലികമായി നിർത്തിയിരിക്കുന്നു.'), ('A', 'A', 'പകരം പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി മുദ്ര വായ്പകൾ നോക്കാം.'), ('V', 'wide', 'പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ കാത്തിരിക്കാം.')],
 'പിഎംഇജിപി നിർത്തിവച്ചു\nമുദ്ര വായ്പ നോക്കാം', topics.CTAS['ud'][1], theme='new',
 cap_ml='PMEGP അപേക്ഷകൾ ഇപ്പോൾ പോർട്ടലിൽ താൽക്കാലികമായി ലഭ്യമല്ല. തൽക്കാലം ബാങ്കുകളുമായി സംസാരിച്ച് മുദ്ര വായ്പകൾ ശ്രമിക്കാവുന്നതാണ്. നിങ്ങൾ വായ്പയ്ക്ക് തയ്യാറെടുക്കുകയാണോ?',
 cap_en='Fresh PMEGP applications are temporarily unavailable. Prepare your project report and explore Mudra loans meanwhile. Are you planning for a business loan?',
 cap_mg='PMEGP fresh applications ippol nirthivechirikkukayanu. Project report undakki Mudra loans nokkoo. Ningal loan-nu nokkunnundo?')

duo('yd109', 'trader_ud', 'A', 'beach', 'നിങ്ങളുടെ കടയ്ക്ക്\nഉദ്യം രജിസ്ട്രേഷൻ എടുത്തോ?', [('A', 'wide', 'നിഖിലേ, പുതിയതായി കട തുടങ്ങിയ സുഹൃത്തിന് ഉദ്യം വേണോ?'), ('V', 'V', 'ദിവ്യേ, അതെ, വ്യാപാരികൾക്കും ഇപ്പോൾ ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാം.'), ('A', 'A', 'ബാങ്ക് വായ്പകളിൽ മുൻഗണന ലഭിക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'wide', 'ബിസിനസ്സ് തുടങ്ങുന്നവർക്ക് ഇത് വളരെ ഉപകാരപ്പെടും.')],
 'കട തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കുന്നതിലൂടെ ബാങ്ക് വായ്പകളിൽ മുൻഗണന ലഭിക്കും. ബിസിനസ്സ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു നൽകൂ.',
 cap_en='Traders can register on Udyam for priority sector lending benefits. Send this video to a friend who is starting a new shop.',
 cap_mg='Traders-nu Udyam vazhi priority sector lending benifit kittum. Kada thudangunna friend-nu ee video ayachu nalkoo!')

duo('yt110', 'loan_seeker', 'A', 'metro', '3 കാര്യം:\nഉദ്യം തരംതിരിക്കൽ മാനദണ്ഡങ്ങൾ', [('A', 'wide', 'കിരണേ, ഉദ്യമിൽ ബിസിനസ്സ് തരംതിരിക്കുന്നത് എങ്ങനെയെന്ന് അറിയാമോ?'), ('V', 'V', 'അഞ്ജലീ, നിക്ഷേപവും വിറ്റുവരവും ഒരുമിച്ച് കണക്കാക്കിയാണ് ഇത് നിർണ്ണയിക്കുന്നത്.'), ('A', 'A', 'മൈക്രോ യൂണിറ്റിന് നിക്ഷേപം 2.5 കോടിയും വിറ്റുവരവ് 10 കോടിയുമാണ് പരിധി.'), ('V', 'wide', 'ഏതെങ്കിലും ഒരു പരിധി കടന്നാൽ അടുത്ത വിഭാഗത്തിലേക്ക് മാറും.')],
 'തരംതിരിക്കൽ അറിയാം\nകൃത്യമായി രജിസ്റ്റർ ചെയ്യാം', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനിലെ തരംതിരിക്കൽ മാനദണ്ഡങ്ങൾ അറിയുക. നിക്ഷേപവും വിറ്റുവരവും ഇതിൽ പ്രധാനമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Learn the revised investment and turnover limits for MSME classification under Udyam. What questions do you have about this? Comment below and we will make a reel on good questions.',
 cap_mg='Udyam classification limits ariyuu. Investment, turnover enniva pradhanamanu. Ningalkku ithil enthu samshayamuullath? Comment cheyyu!')

desk('yk007', 'service_unit', 'A', 'പണം തരാത്ത ബയർമാർക്ക്\nഎന്ത് ചെയ്യണം?', [('W', 'wide', 'ബിൽ തുക തരാതെ ബയർ ഫോൺ എടുക്കുന്നില്ല, ഇനി പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ പരിഹാരം നിനക്കുണ്ട്.'), ('W', 'close', 'മാസങ്ങൾ കഴിഞ്ഞിട്ടും പണം തരാത്തവർക്ക് എതിരെ എവിടെ പരാതിപ്പെടും?'), ('K', 'panel:office', 'മാളവിക എംഎസ്എംഇ സമാധാൻ പോർട്ടലിൽ കൃത്യമായി പരാതി നൽകി.'), ('K', 'panel:shield', 'ഉദ്യം ഉള്ളവർക്ക് നിയമപരമായ സംരക്ഷണം എളുപ്പത്തിൽ ലഭിക്കും.'), ('W', 'think:bank', 'പണം വൈകി തരുമ്പോൾ അധിക തുക ഈടാക്കാൻ പറ്റുമോ?'), ('K', 'panel:clock', 'പരമാവധി നാപ്പത്തിയഞ്ച് ദിവസത്തിനകം പണം നൽകണമെന്നാണ് നിയമം.'), ('K', 'panel:warning', 'അതിന് ശേഷം ആർബിഐ ബാങ്ക് നിരക്കിന്റെ മൂന്നിരട്ടി പലിശ നൽകണം.'), ('W', 'gag:papers', 'ഈ നിയമം കമ്പനികൾ വലിയ ഗൗരവമായി എടുക്കുമെന്ന് ഉറപ്പാണ്.'), ('K', 'react:laugh', 'കൃത്യമായ രേഖകൾ ഉണ്ടെങ്കിൽ കുടിശ്ശികകൾ എളുപ്പത്തിൽ തീർക്കാം.'), ('W', 'close', 'ഉദ്യം എടുത്തത് നന്നായി എന്ന് ഇപ്പോൾ എനിക്ക് മനസ്സിലായി.')],
 'ഉദ്യം രജിസ്ട്രേഷൻ\nനിയമപരമായ പരിരക്ഷ', topics.CTAS['ud'][1], example='മാളവിക', theme='faq', opener='notice',
 cap_ml='സേവന യൂണിറ്റുകൾക്ക് പണം വൈകിയാൽ ഉദ്യം രജിസ്ട്രേഷൻ വഴി നടപടി എടുക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Service units can take action for delayed payments using Udyam registration benefits.',
 cap_mg='വൈകിയുള്ള പേയ്മെന്റുകൾക്ക് പരിഹാരമെന്ത്? കമന്റ് ചെയ്യൂ.')


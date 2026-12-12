# inv: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd125', 'founder_raising', 'A', 'office', 'പാർട്ണർഷിപ്പ് ബിസിനസ്സിൽ \nഇൻവെസ്റ്റർ വരാത്തത് \nഎന്തുകൊണ്ട്?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ ഓഹരി വേണമെന്ന് പറയുന്നു, പക്ഷേ എന്റെ ബിസിനസ് പാർട്ണർഷിപ്പ് ആണ്.'), ('V', 'V', 'നേഹ, അതിൽ എന്താ കുഴപ്പം? ലാഭത്തിന്റെ വിഹിതം കൊടുത്താൽ പോരേ?'), ('A', 'A', 'ഇല്ല, ഷെയറുകൾ നൽകാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തന്നെ വേണം.'), ('V', 'wide', 'ഇൻവെസ്റ്റ്മെന്റ് വേണമെങ്കിൽ ബിസിനസ് കമ്പനിയായി മാറ്റുകയാണ് വഴി.')],
 'ഇൻവെസ്റ്റർ വരണമെങ്കിൽ \nകമ്പനി തന്നെ വേണം', topics.CTAS['inv'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പാർട്ണർഷിപ്പ് ആണോ? ഇൻവെസ്റ്റർമാർ ഓഹരി ചോദിക്കുമ്പോൾ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി അല്ലാതെ മറ്റ് ഓപ്ഷനുകൾ ഇല്ല. ഇൻവെസ്റ്റ്മെന്റ് പ്ലാൻ ഉണ്ടെങ്കിൽ ആദ്യം കമ്പനി രജിസ്റ്റർ ചെയ്യൂ. നിങ്ങളുടെ ബിസിനസ് ടൈപ്പ് ഏതാണ്?',
 cap_en='Why investors avoid partnerships? Only a Private Limited Company can issue shares to an investor. If you plan to raise funds, company registration is a must. What is your current business structure?',
 cap_mg='Business partnership aano? Investor equity chodhikkumbol Private Limited Company mathrame shares nalkan kazhiyoo. Investment plan undengil adhyam company register cheyyoo. Ningalude business type eethaanu?')

duo('vd126', 'angel', 'B', 'metro', 'ഏഞ്ചൽ ടാക്സ് \nഇനി പേടിക്കണ്ട', [('A', 'wide', 'കിരണേ, സ്റ്റാർട്ടപ്പിൽ ഇൻവെസ്റ്റ്മെന്റ് വന്നാൽ വലിയ ടാക്സ് കൊടുക്കേണ്ടി വരുമോ?'), ('V', 'V', 'അഞ്ജലീ, മുൻപ് ഉണ്ടായിരുന്നു, പക്ഷേ ഇപ്പോൾ നിയമം മാറിയിട്ടുണ്ട്.'), ('A', 'A', '2024-25 സാമ്പത്തിക വർഷം മുതൽ ഏഞ്ചൽ ടാക്സ് പൂർണ്ണമായും ഒഴിവാക്കി.'), ('V', 'wide', 'ഇൻവെസ്റ്റർമാർക്കും ഫൗണ്ടർമാർക്കും ഇനി ഇത് വലിയ ആശ്വാസമാണ്.')],
 'ഏഞ്ചൽ ടാക്സ് \nഇപ്പോൾ ഇല്ല', topics.CTAS['inv'][1], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഇൻവെസ്റ്റ്മെന്റുകൾക്ക് ഇനി ഏഞ്ചൽ ടാക്സ് ബാധകമല്ല. 2024-25 സാമ്പത്തിക വർഷം മുതൽ എല്ലാ ഇൻവെസ്റ്റർമാർക്കും ഇത് ഒഴിവാക്കി. കൂടുതൽ ഫണ്ട് കണ്ടെത്താൻ ഇത് സഹായിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Angel tax is abolished! From FY 2024-25, startup investments are free from this tax burden. This is a huge relief for both founders and investors. Want to know more about startup rules?',
 cap_mg='Startup investmentukalkku ini Angel Tax bhadhakamalla. 2024-25 financial year muthal ellavarkkum ithu ozhivakki. Kooduthal fund kandethan ithu sahayikkum. Ithinekkurichu kooduthal ariyanamo?')

duo('vd127', 'family_money', 'B', 'home', 'വീട്ടുകാരുടെ പണം \nവെറുതെ വാങ്ങല്ലേ', [('A', 'wide', 'അരുണേ, അച്ഛൻ ബിസിനസ്സിലേക്ക് തന്ന പണം അക്കൗണ്ടിലുണ്ട്, ഇത് എങ്ങനെ ഉപയോഗിക്കാം?'), ('V', 'V', 'സ്നേഹേ, ഇതൊരു ഇൻവെസ്റ്റ്മെന്റ് ആയി കണ്ട് പേപ്പറുകൾ ശരിയാക്കിയോ?'), ('A', 'A', 'ഇൻവെസ്റ്റർ സുഹൃത്തോ ബന്ധുവോ ആയാലും ഷെയർ അഗ്രീമെന്റും ഫയലിംഗും വേണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമാണെങ്കിൽ ഭാവിയിൽ ബിസിനസ് വളരുമ്പോൾ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'ബന്ധുക്കളുടെ നിക്ഷേപത്തിനും \nരേഖകൾ വേണം', topics.CTAS['inv'][0], theme='faq',
 cap_ml='സുഹൃത്തുക്കളോ ബന്ധുക്കളോ പണം തരുമ്പോൾ അതൊരു ബിസിനസ് ഇൻവെസ്റ്റ്മെന്റ് ആയി തന്നെ കണക്കാക്കണം. ഷെയറുകൾ നൽകുന്നതും അഗ്രീമെന്റുകൾ ചെയ്യുന്നതും നിർബന്ധമാണ്. നിങ്ങളുടെ ബിസിനസ്സിൽ ഫാമിലി ഫണ്ടിംഗ് ഉണ്ടോ?',
 cap_en='Money from friends and family is still an investment. You need proper agreements and filings just like any other investor. Do you have family funding in your business?',
 cap_mg='Suhruthukalo bandhukkalo panam tharumbol athu investment aayi thanne kanakkanam. Agreementukalum filingsum nirbandhamanu. Ningalude businessil family funding undo?')

desk('vk004', 'founder_raising', 'A', 'ഇൻവെസ്റ്റർ പണം തന്നു. \nഇന്ന് തന്നെ ചെലവാക്കാമോ?', [('W', 'wide', 'സത്യം പറ, ഇൻവെസ്റ്റർ തന്ന ഈ പണം എനിക്ക് ഇന്ന് തന്നെ എടുത്ത് ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('K', 'react:shock', 'ഇല്ല. കമ്പനി PAS-3 ഫോം ഫയൽ ചെയ്തോ എന്ന് നോക്ക്.'), ('W', 'close', 'അതെന്താ? പണം അക്കൗണ്ടിൽ വന്നാൽ അത് കമ്പനിയുടേത് അല്ലേ?'), ('K', 'panel:bank', 'മെൽവിൻ പണം വാങ്ങിയത് ഒരു സെപ്പറേറ്റ് അക്കൗണ്ടിലാണ്.'), ('K', 'panel:office', 'പണം കിട്ടി 60 ദിവസത്തിനുള്ളിൽ അവൻ ഷെയറുകൾ അലോട്ട് ചെയ്തു.'), ('W', 'think:docs', 'അപ്പോൾ ഷെയർ കൊടുത്തു കഴിഞ്ഞാൽ ഉടനെ പണം എടുക്കാം അല്ലേ?'), ('K', 'panel:tick', 'ഷെയർ കൊടുത്ത് 15 ദിവസത്തിനുള്ളിൽ PAS-3 ഫയൽ ചെയ്യണം.'), ('K', 'panel:cross', 'അത് ഫയൽ ചെയ്യുന്നത് വരെ പണം തൊടാൻ അനുവാദമില്ല.'), ('W', 'gag:shake', 'വലിയ പണി കിട്ടാതിരുന്നത് ഭാഗ്യം. ഞാൻ നോക്കാം!'), ('K', 'wide', 'അതാണ് ബുദ്ധി. നിയമം പാലിച്ചാൽ സമാധാനമായി മുന്നോട്ട് പോകാം.'), ('W', 'close', 'ശരിയാ, വെറുതെ റിസ്ക് എടുക്കുന്നില്ല.')],
 'PAS-3 ഫയൽ ചെയ്തിട്ട് മാത്രം \nപണം ഉപയോഗിക്കുക', topics.CTAS['inv'][0], example='മെൽവിൻ', theme='new', opener='bank',
 cap_ml='ഇൻവെസ്റ്റർ പണം നൽകിയാൽ അത് ഉടനെ ഉപയോഗിക്കാൻ കഴിയില്ല. ഷെയറുകൾ അലോട്ട് ചെയ്ത് 15 ദിവസത്തിനുള്ളിൽ PAS-3 ഫയൽ ചെയ്യണം. നിയമപരമായ ഈ നടപടി പൂർത്തിയാക്കാതെ പണം ചെലവാക്കുന്നത് തെറ്റാണ്. നിങ്ങൾ ഇൻവെസ്റ്റ്\u200cമെന്റ് സ്വീകരിച്ചോ?',
 cap_en='You cannot use investment money as soon as it hits the account. You must allot shares within 60 days and file Form PAS-3 within 15 days of allotment. The money can only be used after filing. Did you complete your PAS-3 filing?',
 cap_mg='Invester panam thannal udane upayogikkan kazhiyumo? PAS-3 file cheythillel pani kittum. Ningal investment vangiyo?')

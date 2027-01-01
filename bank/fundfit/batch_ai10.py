# fundfit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd080', 'profitable_shop', 'B', 'rooftop', 'ഈടില്ലാതെ 10 കോടി വരെ ലോൺ?', [('A', 'wide', 'ശ്യാമേ, ഈടോ ഗ്യാരന്ററോ ഇല്ലാതെ ബിസിനസ് ലോൺ ലഭിക്കാൻ എന്തെങ്കിലും വഴിയുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ബാങ്കുകൾ സാധാരണ വലിയ ഈട് ചോദിക്കാറില്ലേ, ഇത്ര വലിയ തുക കിട്ടുമോ?'), ('A', 'A', 'CGTMSE പദ്ധതി വഴി യോഗ്യരായ സ്ഥാപനങ്ങൾക്ക് പത്തു കോടി വരെ ഈടില്ലാതെ ലോൺ ലഭിക്കാം.'), ('V', 'wide', 'പക്ഷേ ലോൺ നൽകണമോ എന്ന് തീരുമാനിക്കുന്നത് അതത് ബാങ്കുകളാണ്.')],
 'ഈടില്ലാത്ത ലോണിന് CGTMSE\nബാങ്കിന്റെ അംഗീകാരം പ്രധാനം', topics.CTAS['fundfit'][1], theme='new',
 cap_ml='MSME സ്ഥാപനങ്ങൾക്കായി CGTMSE വഴി സെക്യൂരിറ്റി ഇല്ലാതെ ലോണുകൾ ലഭ്യമാണ്. ബാങ്കിന്റെ മാനദണ്ഡങ്ങൾ പാലിച്ചാൽ മാത്രമാണ് ലോൺ ലഭിക്കുക. നിങ്ങളുടെ ബാങ്കുമായി ഇതിനെക്കുറിച്ച് സംസാരിച്ചിട്ടുണ്ടോ?',
 cap_en='CGTMSE scheme helps small businesses access collateral-free loans up to specified limits. However, the final approval rests with the bank. Have you applied for CGTMSE loans?',
 cap_mg='Eedu illathe business loan edukkaan CGTMSE scheme sahayikkum. Pakshe bank approval nirbandhamaanu. Ningal CGTMSE-ye kurichu kettitto?')

duo('ffd082', 'direct_import', 'B', 'beach', 'നേരിട്ട് ഇംപോർട്ട് ചെയ്യുമ്പോൾ\nകസ്റ്റംസ് തടയുമോ?', [('A', 'wide', 'നിഖിലേ, ചൈനയിൽ നിന്ന് നേരിട്ട് സാധനങ്ങൾ ഇംപോർട്ട് ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ദിവ്യേ, സപ്ലയർക്ക് പണം അയച്ചാൽ മാത്രം പോരേ, കസ്റ്റംസിൽ തടയുമോ?'), ('A', 'A', 'ഐ.ഇ.സി രജിസ്ട്രേഷനും ഉൽപ്പന്നത്തിന്റെ കസ്റ്റംസ് നിയമങ്ങളും കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'നിയമപരമായ രേഖകൾ ഇല്ലെങ്കിൽ സാധനങ്ങൾ കസ്റ്റംസിൽ കുടുങ്ങിപ്പോകും.')],
 'ഇംപോർട്ടിന് മുൻപ് IEC എടുക്കൂ\nകസ്റ്റംസ് നിയമങ്ങൾ കൃത്യമായി\nപഠിക്കൂ', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='വിദേശത്ത് നിന്ന് സാധനങ്ങൾ നേരിട്ട് ഇംപോർട്ട് ചെയ്യുമ്പോൾ IEC അടക്കമുള്ള രേഖകൾ നിർബന്ധമാണ്. കസ്റ്റംസ് നിയമങ്ങൾ പാലിച്ചില്ലെങ്കിൽ വലിയ നഷ്ടം വരും. ഇംപോർട്ടിംഗ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en="Importing goods directly requires a valid IEC and proper customs documentation. Don't risk your shipments getting stuck. Send this to a friend planning to import stock!",
 cap_mg='Direct import thodangum munpu IEC-yum customs rules-um urappuvaakkanam. Import cheyyaan agrahikkunna ninkalude koottukaarkku ithu ayachu kodukkoo!')

duo('ffd083', 'profitable_shop', 'A', 'home', 'ഇൻവെസ്റ്റർ വേണോ അതോ ലോൺ മതിയോ?', [('A', 'wide', 'അരുണേ, നല്ല ലാഭമുള്ള കടയ്ക്ക് ഫണ്ട് കണ്ടെത്താൻ ഇൻവെസ്റ്റർ വേണോ ലോൺ വേണോ?'), ('V', 'V', 'സ്നേഹേ, ഇൻവെസ്റ്ററാകുമ്പോൾ തിരിച്ചടവ് പേടി വേണ്ടല്ലോ, അതല്ലേ കൂടുതൽ നല്ലത്?'), ('A', 'A', 'ലോൺ പലിശ നൽകിയാൽ തീരും, പക്ഷേ ഇൻവെസ്റ്റർക്ക് ഭാവിയിലെ ലാഭവിഹിതവും നൽകണം.'), ('V', 'wide', 'വളർച്ച കുറഞ്ഞ സ്ഥിര വരുമാനമുള്ള കടകൾക്ക് ലോണാണ് കൂടുതൽ ലാഭകരം.')],
 'സ്ഥിര വരുമാനമുള്ള ബിസിനസിന്\nലോൺ ഇൻവെസ്റ്റർക്ക് ലാഭവിഹിതം\nകൊടുക്കേണ്ടിവരും', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='തുടർച്ചയായി ലാഭം തരുന്ന സ്ഥാപനങ്ങൾക്ക് ഇൻവെസ്റ്ററെക്കാൾ ബാങ്ക് ലോണുകളാണ് സാമ്പത്തികമായി ലാഭകരം. ഇൻവെസ്റ്റർക്ക് എന്നും ലാഭവിഹിതം കൊടുക്കേണ്ടി വരും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="For steady profit-making businesses, loans can be cheaper than giving up equity for lifetime profit sharing. What doubts do you have on this? Comment below and we'll make a reel!",
 cap_mg='Stira laabhamulla business-inu equity kodukkunnathinekkal loan edukkunnathaanu laabham. Ningalkku ithil enthu samshayamuundu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum!')

duo('fft084', 'partnership_raise', 'B', 'gym', '3 കാര്യം: ബിസിനസ് ഫണ്ട് കണ്ടെത്തും\nമുൻപ്', [('A', 'wide', 'ജസ്റ്റിനേ, ബിസിനസ്സിലേക്ക് പണം കണ്ടെത്തുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'റിയാ, വലിയ തുക കിട്ടുകയാണെങ്കിൽ ബാങ്കോ ഇൻവെസ്റ്ററോ എന്നത് പ്രധാനം തന്നെയല്ലേ?'), ('A', 'A', 'മൂന്ന് കാര്യങ്ങൾ: വളർച്ചാ സാധ്യത, നിയന്ത്രണം നഷ്ടപ്പെടൽ, പലിശയും ലാഭവിഹിതവും തമ്മിലുള്ള വ്യത്യാസം.'), ('V', 'wide', 'ആവശ്യത്തിന് അനുയോജ്യമായ ഫണ്ടിംഗ് രീതി മാത്രം തിരഞ്ഞെടുക്കുക.')],
 'നിങ്ങളുടെ ബിസിനസിന്\nഅനുയോജ്യമായ ഫണ്ടിംഗ് മാർഗ്ഗം\nമാത്രം തിരഞ്ഞെടുക്കൂ', topics.CTAS['fundfit'][1], theme='tip',
 cap_ml='ബിസിനസ്സിലേക്ക് ഫണ്ട് ഉയർത്തുന്നതിന് മുൻപ് ഈ 3 കാര്യങ്ങൾ കൃത്യമായി വിലയിരുത്തുക. തെറ്റായ ഫണ്ടിംഗ് രീതി ഭാവിയിൽ ബാധ്യതയാകും. ഫണ്ടിംഗ് രീതികളെക്കുറിച്ച് നിങ്ങളുടെ ചോദ്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Evaluate growth potential, control, and repayment obligations before choosing between equity and loans. Picking the wrong option can cost you heavily. What questions do you have?',
 cap_mg='Business fund edukkaam thudangum munpu ee 3 kaaryangal orkkukao. Ningalude business-inu eathaannu yojichathu? Ningalude chodyangal comment cheyyoo.')

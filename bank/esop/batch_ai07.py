# esop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd126', 'key_hire', 'B', 'office', 'ജോലിയിൽ ചേരുമ്പോൾ തന്നെ ഷെയർ കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, നല്ലൊരു എഞ്ചിനീയറെ എടുത്തു. ഓഫറിൽ ESOP കൊടുത്തു.'), ('V', 'V', 'നേഹ, ഇനി പുള്ളി നാളെത്തന്നെ ഷെയർ ഹോൾഡർ ആകുമോ?'), ('A', 'A', 'ഇല്ല, ഗ്രാന്റും വെസ്റ്റിംഗും കഴിഞ്ഞ് എക്സർസൈസ് ചെയ്താൽ മാത്രം.'), ('V', 'wide', 'ഓപ്ഷൻ എന്നത് ഷെയർ വാങ്ങാനുള്ള അവകാശം മാത്രമാണ്.')],
 'വ്യവസ്ഥകൾ കൃത്യമായി പഠിച്ച്\nഅവകാശം മനസ്സിലാക്കൂ', topics.CTAS['esop'][0], theme='crm',
 cap_ml='സ്ഥാപനങ്ങളിൽ ചേരുമ്പോൾ ESOP കിട്ടിയാൽ ഉടൻ ഷെയർ ഉടമയാകില്ല. നിശ്ചിത കാലാവധിയും വെസ്റ്റിംഗ് വ്യവസ്ഥകളും പൂർത്തിയാക്കി എക്സർസൈസ് ചെയ്യുമ്പോൾ മാത്രമാണ് ഷെയറുകൾ ലഭിക്കുന്നത്. സ്ഥാപനം നൽകുന്ന രേഖകൾ കൃത്യമായി വായിച്ചു മനസ്സിലാക്കുക. ഈ വിഷയം കൂടുതൽ അറിയണമെന്നുണ്ടോ?',
 cap_en='Getting an ESOP does not immediately make you a shareholder. Shares are acquired only after the vesting period when options are exercised. Always review your grant terms carefully. Want to know more about how ESOPs work?',
 cap_mg='Stapanam sthapichu ESOP koduthal udan share owner aavilla. Vesting kazhinju exercise cheythal mathrame share kittoo. Document vyakthamayi vayichu padikuka. Ee karyam kooduthal ariyanam visual aano?')

duo('esd127', 'first_hires', 'A', 'office', 'കമ്പനി ബോർഡ് തീരുമാനിച്ചാൽ ESOP ആകുമോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി ബോർഡ് മീറ്റിംഗിൽ ESOP പ്ലാൻ പാസാക്കി.'), ('V', 'V', 'നേഹ, എന്നാൽ ഇത് മാത്രം വെച്ച് ഓപ്ഷൻ കൊടുക്കാൻ കഴിയുമോ?'), ('A', 'A', 'ഇല്ല, ഷെയർഹോൾഡർമാരുടെ സ്പെഷ്യൽ റെസല്യൂഷൻ നിർബന്ധമാണ്.'), ('V', 'wide', 'നിയമപരമായ അനുമതിയില്ലാതെ നൽകിയാൽ അത് സാധുവാകില്ല.')],
 'നിയമപരമായ ഘട്ടങ്ങൾ പൂർത്തിയാക്കി\nപ്ലാനുകൾ തയ്യാറാക്കൂ', topics.CTAS['esop'][1], theme='faq',
 cap_ml='കമ്പനികളിൽ ESOP നടപ്പിലാക്കാൻ ബോർഡ് തീരുമാനം മാത്രം പോരാ. നിയമപ്രകാരം ഷെയർഹോൾഡർമാരുടെ പ്രത്യേക അനുമതി കൂടി ആവശ്യമാണ്. കൃത്യമായ പ്രൊസസ് പിന്തുടരുന്നത് പിന്നീട് ഉണ്ടാകുന്ന നിയമപ്രശ്നങ്ങൾ ഒഴിവാക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് കൃത്യമാണോ?',
 cap_en="A board decision alone is not enough for an ESOP. Section 62(1)(b) of the Companies Act requires shareholders' approval by special resolution. Ensure all legal steps are completed carefully. Are your startup documents in order?",
 cap_mg='Board decision mathram pora ESOP nadappilakkan. Shareholder approval niyamaprakaram nirbandhamanu. Sahayakamaaya documents tayyarakkoo. Ningalude businessil ithu sradhichitto?')

duo('esd131', 'esop_employee', 'A', 'office', 'ഏജൻസിക്ക് ESOP കൊടുക്കാൻ സാധിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, മാർക്കറ്റിംഗ് ചെയ്യുന്ന പുറത്തെ ഏജൻസിക്ക് ESOP വാഗ്ദാനം ചെയ്തു.'), ('V', 'V', 'നേഹ, പുറത്തുള്ള ആളുകൾക്ക് നൽകാൻ നിയമം അനുവദിക്കുന്നുണ്ടോ?'), ('A', 'A', 'ഇല്ല, ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമേ ഓപ്ഷൻ നൽകാനാകൂ.'), ('V', 'wide', 'വെൻഡർമാർക്ക് നൽകുന്നത് നിയമവിരുദ്ധമാണ്.')],
 'ബിസിനസ് പങ്കാളിയായ കൂട്ടുകാരന്\nഈ വിവരങ്ങൾ അയച്ചുകൊടുക്കൂ', topics.CTAS['esop'][1], theme='crm',
 cap_ml='കമ്പനിയിലെ ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമേ ESOP നൽകാൻ സാധിക്കൂ. പുറത്തുള്ള ഏജൻസികൾക്കോ സർവീസ് പ്രൊവൈഡർമാർക്കോ നൽകുന്നത് നിയമപരമല്ല. അനാവശ്യ വാഗ്ദാനങ്ങൾ നൽകി നിയമക്കുരുക്കിൽപ്പെടരുത്. പുതിയ സ്ഥാപനം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='ESOPs can only be granted to employees and directors, not external vendors or agencies. Offering options to third parties creates legal complications. Share this vital information with a friend starting a business.',
 cap_mg='Companyile employeesum directorsum allatha purathulla agencyku ESOP kodukkan pattilla. Ee niyamakaryam palarkkum ariyilla. Pudhiya business thudanguna kootukarannu ithu ayachukodukku.')

desk('esk006', 'esop_employee', 'A', 'ESOP കിട്ടിയാൽ ഉടൻ\nനികുതി അടക്കേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, എനിക്ക് ESOP കിട്ടി. ഇപ്പോൾ തന്നെ നികുതി അടക്കണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ ആ ഓപ്ഷൻ ഉപയോഗിച്ച് ഷെയർ വാങ്ങുമ്പോൾ നികുതി വരും.'), ('W', 'close', 'അതെങ്ങനെയാണ്? എനിക്ക് ലാഭം കിട്ടിയിട്ടില്ലല്ലോ!'), ('K', 'panel:office', 'ഗോവിന്ദൻ ഷെയർ വാങ്ങിയപ്പോൾ അതിന്റെ വിലയും എക്സർസൈസ് നിരക്കും തമ്മിലുള്ള വ്യത്യാസം നോക്കി.'), ('K', 'panel:docs', 'ആ വ്യത്യാസം ശമ്പളമായി കണക്കാക്കി നികുതി വരും. ഇതിനെ പെർക്വിസിറ്റ് എന്ന് പറയും.'), ('W', 'think:shield', 'ഇതിൽ നിന്ന് രക്ഷപ്പെടാൻ എന്തെങ്കിലും വഴിയുണ്ടോ?'), ('K', 'panel:certificate', 'ഐഎംബി സർട്ടിഫിക്കറ്റ് ഉള്ള സ്റ്റാർട്ടപ്പ് ആണെങ്കിൽ നികുതി പിന്നീട് അടച്ചാൽ മതി.'), ('K', 'panel:search', 'വെറും DPIIT അംഗീകാരം മാത്രം പോരാ. ഇൻകം ടാക്സ് ആക്ട് സെക്ഷൻ 140 ശ്രദ്ധിക്കണം.'), ('W', 'gag:shake', 'എന്റെ ദൈവമേ! ഓരോ ഘട്ടത്തിലും ഓരോ നികുതിയാണല്ലോ!'), ('K', 'react:laugh', 'പിന്നീട് ആ ഷെയർ വിൽക്കുമ്പോൾ ക്യാപിറ്റൽ ഗെയിൻസ് ടാക്സും വരും.')],
 'ESOP നികുതി നിയമങ്ങൾ\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['esop'][1], example='ഗോവിന്ദൻ', theme='new', opener='notice',
 cap_ml='ESOP എക്സർസൈസ് ചെയ്യുമ്പോൾ പെർക്വിസിറ്റ് ടാക്സ് വരും. ഐഎംബി സർട്ടിഫിക്കറ്റ് ഉള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് നികുതി ഇളവുകൾ ലഭിക്കും. നിങ്ങളുടെ കമ്പനിക്ക് ഈ സർട്ടിഫിക്കറ്റ് ഉണ്ടോ?',
 cap_en='Tax applies when you exercise ESOP options as a perquisite. Deferral is only for IMB certified startups under Section 140. Does your startup have this certificate?',
 cap_mg='ESOP നികുതിയെക്കുറിച്ച് നിങ്ങൾക്കറിയാമോ? ഐഎംബി സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ ഗുണകരമാണ്. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ ചോദിക്കൂ.')


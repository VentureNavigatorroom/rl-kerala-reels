# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yt118', 'service_unit', 'B', 'library', '3 കാര്യം: സർവീസ് യൂണിറ്റിന് ഉദ്യം\nഎടുകുമ്പോൾ', [('A', 'wide', 'അനൂപേ, സർവീസ് യൂണിറ്റുകൾക്ക് ഉദ്യം എടുക്കുമ്പോൾ തെറ്റുകൾ വരാം.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'നിക്ഷേപവും ടേൺഓവറും കൃത്യമായി നൽകാൻ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'തെറ്റായ വിവരങ്ങൾ പിന്നീട് മാറ്റങ്ങൾ വരുത്താൻ പ്രയാസമാണ്.')],
 'ശരിയായ വിവരങ്ങൾ നൽകുക\nനടപടികൾ എളുപ്പമാകും', topics.CTAS['ud'][1], theme='tip',
 cap_ml='സർവീസ് യൂണിറ്റുകൾ ഉദ്യം എടുക്കുമ്പോൾ നിക്ഷേപവും ടേൺഓവറും കൃത്യമായി നൽകണം.',
 cap_en='Service units must provide accurate investment and turnover details for Udyam.',
 cap_mg='Service units udyam edukumbol investmentum turnoverum sariyayi nalkanam.')

duo('yd120', 'loan_seeker', 'A', 'hospital', 'ബാങ്ക് ലോണിന് ഉദ്യം നമ്പർ\nചോദിക്കുന്നുണ്ടോ?', [('A', 'wide', 'ജോസഫേ, ബിസിനസ് ലോണിനായി ബാങ്കിൽ ചെന്നപ്പോൾ ഉദ്യം ചോദിച്ചു.'), ('V', 'V', 'ലക്ഷ്മീ, ലോൺ കിട്ടാൻ ഉദ്യം നിർബന്ധമാണോ?'), ('A', 'A', 'ചെറുകിട വായ്പകൾക്കും മുൻഗണനാ വായ്പകൾക്കും ഇത് ആവശ്യമാണ്.'), ('V', 'wide', 'രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് നടപടികൾ വേഗത്തിൽ നടക്കും.')],
 'ബാങ്ക് ലോണിനായി\nഉദ്യം കരുതിവെയ്ക്കൂ', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ബിസിനസ് വായ്പകൾക്ക് ബാങ്കുകൾ ഉദ്യം നമ്പർ ചോദിക്കാറുണ്ട്. ഇത് നടപടികൾ വേഗത്തിലാക്കാൻ സഹായിക്കും.',
 cap_en='Banks often ask for Udyam number for business loans to speed up the process.',
 cap_mg='Bank loansinu udyam number chothikkum.')

duo('yd121', 'supplier_unpaid', 'A', 'classroom', 'ഉദ്യം ഉണ്ടെങ്കിൽ പണം വൈകിയാൽ എന്ത്\nചെയ്യാം?', [('A', 'wide', 'ആദർശേ, ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് ബിൽ തുക വൈകിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നിമ്മീ, പണം വൈകിയാൽ പരാതിപ്പെടാൻ സംവിധാനമുണ്ടോ?'), ('A', 'A', 'പരാതികൾ എംഎസ്എംഇ സമാധാൻ പോർട്ടലിൽ നൽകാം.'), ('V', 'wide', 'നിശ്ചിത ദിവസത്തിനകം പണം നൽകിയില്ലെങ്കിൽ പലിശ ലഭിക്കും.')],
 'പണം വൈകിയാൽ\nപോർട്ടലിൽ പരാതി നൽകാം', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം ഉള്ള സ്ഥാപനങ്ങൾക്ക് പണം വൈകിയാൽ എംഎസ്എംഇ സമാധാൻ പോർട്ടൽ വഴി പരാതി നൽകാം.',
 cap_en='Units with Udyam can file complaints on MSME Samadhaan portal for delayed payments.',
 cap_mg='Udyam ulla sthapanangalkku panam vaikiyal samadhaan portalil parathi nalkam.')

duo('yd123', 'trader_ud', 'A', 'home', 'പുതിയ ഉദ്യം പരിധി അറിയാമോ?', [('A', 'wide', 'അരുണേ, മൈക്രോ സ്മാൾ സ്ഥാപനങ്ങളുടെ പുതിയ പരിധി എന്താണ്?'), ('V', 'V', 'സ്നേഹേ, നിക്ഷേപവും ടേൺഓവറും എത്രയായിരിക്കണം?'), ('A', 'A', 'മൈക്രോ സ്ഥാപനത്തിന് നിക്ഷേപം രണ്ടര കോടിയും ടേൺഓവർ പത്ത് കോടിയുമാണ്.'), ('V', 'wide', 'രണ്ട് പരിധികളും ഒരേസമയം പാലിക്കണം.')],
 'പരിധികൾ അറിയുക\nശരിയായ വിഭാഗം തിരഞ്ഞെടുക്കുക', topics.CTAS['ud'][0], theme='crm',
 cap_ml='മൈക്രോ സ്ഥാപനങ്ങൾക്ക് നിക്ഷേപം രണ്ടര കോടിയും ടേൺഓവർ പത്ത് കോടിയുമാണ് പുതിയ പരിധി.',
 cap_en='New limit for micro enterprises is up to 2.5 crore investment and 10 crore turnover.',
 cap_mg='Micro sthapanangalkku investment 2.5 croreum turnover 10 croreum aanu.')

desk('yk008', 'trader_ud', 'A', 'കടയ്ക്ക് ഉദ്യം എടുത്താൽ\n45 ദിവസത്തെ സംരക്ഷണം കിട്ടുമോ?', [('W', 'wide', 'ഉദ്യം രജിസ്ട്രേഷൻ വഴി ബിൽ തുക കൃത്യസമയത്ത് കിട്ടാൻ നിയമപരിരക്ഷയുണ്ടോ?'), ('K', 'react:mouth', 'ഇല്ല, റീട്ടെയിൽ വ്യാപാരികൾക്ക് ആ 45 ദിവസത്തെ നിയമപരിരക്ഷ കിട്ടില്ല.'), ('W', 'close', 'പിന്നെ എന്തിനാണ് വ്യാപാരികൾ ഈ ഉദ്യം സർട്ടിഫിക്കറ്റ് എടുക്കുന്നത്?'), ('K', 'panel:shop', 'ജെറിൻ തന്റെ കടയ്ക്കായി മുൻഗണനാ ലോണിനായി ഉദ്യം എടുത്തു.'), ('K', 'panel:bank', 'ബാങ്കുകളിൽ നിന്ന് എളുപ്പത്തിൽ വായ്പ ലഭിക്കാൻ ജെറിൻ ഇത് ഉപയോഗിച്ചു.'), ('W', 'think:phone', 'എന്നാലും പണം കിട്ടാൻ വൈകിയാൽ പരാതി നൽകാൻ സാധിക്കില്ലേ?'), ('K', 'panel:cross', 'കച്ചവടക്കാർക്ക് എം.എസ്.എം.ഇ സമാധാൻ പോർട്ടൽ വഴി പരിരക്ഷ കിട്ടില്ല.'), ('W', 'gag:shake', 'ഞാൻ വിചാരിച്ചത് എല്ലാ ബിസിനസിനും ഈ പലിശ നിയമം ബാധകമാണെന്നാണ്!'), ('K', 'react:laugh', 'നിങ്ങളുടെ ബിസിനസ്സ് രീതി ഏതാണെന്ന് കൃത്യമായി മനസ്സിലാക്കി ചെയ്യൂ.'), ('W', 'close', 'ഈ വ്യത്യാസം മനസ്സിലാക്കാൻ സഹായിച്ചതിന് ഒത്തിരി നന്ദി!')],
 'വ്യാപാരികൾക്ക് ലോൺ\nമുൻഗണന മാത്രം', topics.CTAS['ud'][1], example='ജെറിൻ', theme='new', opener='shop',
 cap_ml='റീട്ടെയിൽ ഹോൾസെയിൽ കച്ചവടക്കാർക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാമെങ്കിലും മുൻഗണനാ വായ്പകൾക്ക് മാത്രമേ അത് ഉപകരിക്കൂ. ബിൽ തുക വൈകുമ്പോഴുള്ള 45 ദിവസത്തെ സംരക്ഷണം വ്യാപാരികൾക്ക് ലഭിക്കില്ല. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Retail and wholesale traders can register on Udyam, but benefits are strictly limited to priority sector lending. The 45-day delayed payment protection does not apply to traders. Comment your questions below for our next reels.',
 cap_mg='Retail wholesale kachavadakkarkku Udyam edukam ennalum priority sector lending mathrame labhikkoo. Bill thuqa vaikunnathinte 45 days protection kachavadakkarkku labhikkilla. Ningalkku ithil endhu samshayam aanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')


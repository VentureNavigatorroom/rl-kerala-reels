# ud: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yt135', 'manufacturer', 'A', 'office', '3 കാര്യം:\nഉദ്യം രജിസ്ട്രേഷൻ\nമാറ്റങ്ങൾ!', [('A', 'wide', 'രാഹുലേ, ഉദ്യം രജിസ്ട്രേഷനിൽ മൈക്രോ സ്മോൾ തരംതിരിക്കൽ എങ്ങനെയെന്ന് അറിയാമോ?'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റ്മെന്റും ടേൺഓവറും നോക്കിയല്ലേ അത് തീരുമാനിക്കുന്നത്?'), ('A', 'A', 'അതേ, രണ്ട് പരിധികളും ഒരുപോലെ പാലിച്ചാലേ താഴത്തെ കാറ്റഗറിയിൽ നിൽക്കൂ.'), ('V', 'wide', 'ഏതെങ്കിലും ഒരെണ്ണം അതിര് കടന്നാൽ അടുത്ത കാറ്റഗറിയിലേക്ക് മാറും.')],
 'കാറ്റഗറി മാറുന്നത്\nശ്രദ്ധിച്ച് പരിശോധിക്കൂ', topics.CTAS['ud'][0], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനിലെ തരംതിരിക്കൽ നിയമങ്ങൾ മനസ്സിലാക്കാം. ഇൻവെസ്റ്റ്മെന്റും ടേൺഓവറും ഒരുപോലെ പ്രധാനമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് UDYAM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn the Udyam classification rules for MSMEs. Both investment and turnover limits matter. Comment UDYAM to learn more.',
 cap_mg='Udyam registration classification niyamangal manassilaakkaam. Investmentum turnoverum orupole pradhaanamaan. Kooduthal vivarangalkk UDYAM enn comment cheyyu.')

duo('yd136', 'trader_ud', 'A', 'home', 'കച്ചവടക്കാരുടെ ഉദ്യമിന്\n45 ദിവസത്തെ നിയമം\nഉണ്ടോ?', [('A', 'wide', 'അരുണേ, കച്ചവടക്കാർ ഉദ്യം എടുത്താൽ ബിൽ തുക 45 ദിവസത്തിനകം കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, ഇല്ല, കച്ചവടക്കാർക്ക് ആ പേയ്മെന്റ് സംരക്ഷണം ലഭിക്കില്ല.'), ('A', 'A', 'ഉദ്യം വഴി മുൻഗണനാ ലോൺ ആനുകൂല്യങ്ങൾ മാത്രമാണ് വ്യാപാരികൾക്ക് കിട്ടുക.'), ('V', 'wide', 'ഉൽപ്പാദനത്തിനും സർവീസിനും മാത്രമാണ് പേയ്മെന്റ് സംരക്ഷണ നിയമമുള്ളത്.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['ud'][1], theme='faq',
 cap_ml='വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ വഴി ലഭിക്കുന്ന ആനുകൂല്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? ലോൺ ആവശ്യങ്ങൾക്ക് ഇത് സഹായിക്കും. പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know what benefits traders get from Udyam registration? It mainly helps with priority loans. Send this to a friend starting a shop.',
 cap_mg='Vyaapaarikalkk Udyam registration vazhi labhikkunna aanukoolyangal enthokkeyaanenn ariyaamo? Loan aavashyangalkk ith sahaayikkum. Puthiya kada thudangunna koottukaaran ayachu kodukkoo.')

duo('yd137', 'supplier_unpaid', 'A', 'beach', 'ഉദ്യം പേയ്മെന്റ് വൈകിയാൽ\nബയർക്ക് എന്ത്\nസംഭവിക്കും?', [('A', 'wide', 'നിഖിലേ, ഉദ്യം ഉള്ള സ്ഥാപനത്തിന് പണം കൊടുക്കാൻ വൈകിയാൽ ബയർക്ക് എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ദിവ്യേ, സമയത്ത് നൽകിയില്ലെങ്കിൽ നികുതി ആനുകൂല്യം ബയർക്ക് നഷ്ടപ്പെടും.'), ('A', 'A', 'കൂടാതെ കൂട്ടപ്പലിശ നൽകേണ്ടിവരുമെന്ന് നിയമത്തിൽ വ്യക്തമായി പറയുന്നുണ്ട്.'), ('V', 'wide', 'ഇതിനായി MSME സമാധാൻ പോർട്ടലിൽ പരാതി നൽകാൻ സാധിക്കും.')],
 'നിങ്ങളുടെ സംശയങ്ങൾ\nകമന്റിൽ ചോദിക്കൂ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനുള്ള സ്ഥാപനങ്ങൾക്കുള്ള പേയ്മെന്റ് സംരക്ഷണ നിയമങ്ങൾ അറിയുക. വൈകുന്ന പേയ്മെന്റുകൾക്ക് വലിയ നഷ്ടമുണ്ടാകാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Understand payment protection rules for Udyam registered businesses. Late payments have strict consequences. Comment your questions below for our next reel.',
 cap_mg='Udyam registrationulla sthaapanangalkkulla payment samrakshana niyamangal ariyuka. Vaikunna paymentukalkk valiya nashtamundaagaam. Ninkalkk ithil enth samshayamaan? Comment cheyyu, nalla chodyangalkk njangal reel cheyyum.')

duo('yd139', 'manufacturer', 'B', 'metro', 'ഉദ്യം സ്ഥാപനങ്ങൾക്ക്\nപേയ്മെന്റ് നൽകേണ്ട\nപരമാവധി സമയം?', [('A', 'wide', 'കിരണേ, ഉദ്യമുള്ള മൈക്രോ സ്ഥാപനങ്ങൾക്ക് ബിൽ മാറ്റി നൽകാൻ എത്ര ദിവസമുണ്ട്?'), ('V', 'V', 'അഞ്ജലീ, കരാറില്ലെങ്കിൽ 15 ദിവസവും കരാറുണ്ടെങ്കിൽ പരമാവധി 45 ദിവസവുമാണ്.'), ('A', 'A', '45 ദിവസത്തിൽ കൂടുതൽ സമയം കരാറിൽ എഴുതിയാലും നിയമപരമായി നിലനിൽക്കില്ല.'), ('V', 'wide', 'ചെറുകിട ഉൽപ്പാദകരുടെ പണം കൃത്യസമയത്ത് ഉറപ്പാക്കാനാണ് ഈ നിയമം.')],
 'സമയപരിധി അറിഞ്ഞ്\nബിസിനസ് ചെയ്യൂ', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനുള്ള സ്ഥാപനങ്ങൾക്കുള്ള പേയ്മെന്റ് കാലാവധി എത്രയാണെന്ന് അറിയാമോ? 45 ദിവസത്തിൽ കൂടുതൽ കരാറുണ്ടാക്കാൻ കഴിയില്ല. കൂടുതൽ വിവരങ്ങൾക്ക് MSME എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know the maximum payment timeline for Udyam registered units? Agreements cannot exceed 45 days. Comment MSME to know more.',
 cap_mg='Udyam registrationulla sthaapanangalkkulla payment kaalaavadhi ethrayaanenn ariyaamo? 45 divasathil kooduthal karaarundaakkaan kazhiyilla. Kooduthal vivarangalkk MSME enn comment cheyyu.')

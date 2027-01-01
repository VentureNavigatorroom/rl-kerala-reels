# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd163', 'service_unit', 'B', 'library', 'സർവീസ് യൂണിറ്റിലെ പണം നൽകാൻ\nഎത്ര ദിവസമാണ് നിയമം?', [('A', 'wide', 'അനൂപേ, പതിനഞ്ച് ദിവസത്തിനകം പണം നൽകണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, പരമാവധി എത്ര ദിവസം വരെയാകാം?'), ('A', 'A', 'നാല്പത്തിയഞ്ച് ദിവസം വരെയാകാം.'), ('V', 'wide', 'വൈകിയാൽ വലിയ തുക പലിശ നൽകേണ്ടി വരും.')],
 'സമയപരിധി പാലിക്കുക\nവലിയ നഷ്ടം ഒഴിവാക്കാം', topics.CTAS['ud'][1], theme='new',
 cap_ml='സർവീസ് യൂണിറ്റുകൾക്ക് ബില്ല് തുക നൽകേണ്ട സമയപരിധി എത്രയാണെന്ന് അറിയാമോ? ഈ നിയമം അറിഞ്ഞിരിക്കുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is the legal time limit for payments to service units? Share this with your friends.',
 cap_mg='Service unitukalkku panam nalkേണ്ട time limit ethrayaanenn ariyaamo? Share this to a friend.')

duo('yt164', 'trader_ud', 'B', 'rooftop', '3 കാര്യം: വ്യാപാരികളുടെ ഉദ്യം\nരജിസ്ട്രേഷനെ കുറിച്ച് അറിയേണ്ടത്', [('A', 'wide', 'ശ്യാമേ, വ്യാപാരികൾക്കും ഉദ്യം എടുക്കാം.'), ('V', 'V', 'ആര്യേ, എന്നാൽ പേയ്മെന്റ് സംരക്ഷണം കിട്ടുമോ?'), ('A', 'A', 'ചില്ലറ, മൊത്ത വ്യാപാരികൾക്ക് കിട്ടില്ല.'), ('V', 'wide', 'മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ് ഇത്.')],
 'വ്യാപാരികളുടെ ഉദ്യം\nരജിസ്ട്രേഷൻ ശരിയായി\nമനസ്സിലാക്കുക', topics.CTAS['ud'][0], theme='tip',
 cap_ml='വ്യാപാരികൾ ഉദ്യം രജിസ്ട്രേഷൻ എടുത്താൽ എന്തൊക്കെയാണ് ഗുണങ്ങൾ എന്ന് അറിയാമോ? ഈ ടിപ്സ് ശ്രദ്ധിക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Important tips regarding Udyam registration for retail and wholesale traders. Check it out.',
 cap_mg='Vyapaarikalude Udyam registration kurichu ariyanulla 3 karyangal. Comment cheyyoo.')

duo('yd166', 'supplier_unpaid', 'A', 'metro', 'ബിൽ കൊടുത്തിട്ട് നാളുകളായി\nപണം വൈകിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'കിരണേ, സഹായം തേടി എവിടെ പോകണം?'), ('V', 'V', 'അഞ്ജലീ, എംഎസ്എംഇ സമാധാൻ പോർട്ടൽ ഉണ്ട്.'), ('A', 'A', 'പരാതി നൽകാൻ എവിടെയാണ് സൗകര്യം?'), ('V', 'wide', 'ഓൺലൈൻ പോർട്ടൽ വഴി പരാതി നൽകാം.')],
 'പരാതികൾ നൽകാൻ പോർട്ടൽ\nഉപയോഗപ്പെടുത്താം', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ബിൽ തുക വൈകിയാൽ എവിടെയാണ് പരാതി നൽകേണ്ടത് എന്ന് അറിയാമോ? എംഎസ്എംഇ സമാധാൻ പോർട്ടലിനെ കുറിച്ച് അറിയൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Where should you complain if your payments are delayed? Learn about the MSME Samadhaan portal.',
 cap_mg='Bill koduthittu panam kittiyillenkil evide parathi nalkanam? Comment cheyyoo.')

duo('yd167', 'manufacturer', 'B', 'home', 'ഉദ്യം രജിസ്ട്രേഷൻ വിവരങ്ങൾ\nഎങ്ങനെ പുതുക്കണം?', [('A', 'wide', 'അരുണേ, ഇതിന് പ്രത്യേക പുതുക്കൽ ഇല്ല.'), ('V', 'V', 'സ്നേഹേ, എന്നാൽ വിവരങ്ങൾ മാറ്റേണ്ടി വരുമോ?'), ('A', 'A', 'വിവരങ്ങൾ എപ്പോഴും കൃത്യമായി സൂക്ഷിക്കണം.'), ('V', 'wide', 'ഓൺലൈൻ വഴി വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്യാം.')],
 'ഉദ്യം വിവരങ്ങൾ എപ്പോഴും\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['ud'][1], theme='new',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ആവശ്യമുണ്ടോ? വിവരങ്ങൾ എങ്ങനെ അപ്ഡേറ്റ് ചെയ്യണം എന്ന് അറിയൂ. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you need to renew Udyam registration? How to keep your details updated. Share this with a friend.',
 cap_mg='Udyam registration renewal thevayundo? Details engane update cheyyam? Share this to a friend.')

desk('yk013', 'trader_ud', 'A', 'കച്ചവടക്കാരുടെ ഉദ്യം\n45 ദിവസത്തെ സംരക്ഷണം തരുമോ?', [('W', 'wide', 'കച്ചവടക്കാരുടെ ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ 45 ദിവസത്തിൽ പണം കിട്ടുമോ?'), ('K', 'react:shock', 'ഇല്ല. നിനക്ക് ആ 45 ദിവസത്തെ നിയമപരമായ സംരക്ഷണം ലഭിക്കില്ല.'), ('W', 'close', 'സത്യമാണോ? ഉദ്യം എടുത്ത എല്ലാവർക്കും ഈ ആനുകൂല്യം കിട്ടില്ലേ?'), ('K', 'panel:shop', 'വിദ്യ ഹോൾസെയിൽ കട നടത്തുന്നു. അവൾക്കും ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ട്.'), ('K', 'panel:bank', 'പക്ഷേ വ്യാപാരികൾക്ക് മുൻഗണനാ ലോണുകൾക്ക് മാത്രമാണ് ഈ ആനുകൂല്യം.'), ('W', 'think:rejected', 'അപ്പോൾ ആർക്കാണ് വൈകുന്ന പേയ്മെന്റിന് സംരക്ഷണം ലഭിക്കുന്നത്?'), ('K', 'panel:office', 'നിർമ്മാണ, സേവന മേഖലകൾക്ക് മാത്രമാണ് 45 ദിവസത്തെ സംരക്ഷണം.'), ('K', 'panel:notice', 'വ്യാപാരികൾക്ക് വൈകുന്ന തുകയ്ക്ക് മൂന്നിരട്ടി പലിശയോ സംരക്ഷണമോ ഇല്ല.'), ('W', 'gag:shake', 'അയ്യോ, ഇത് അറിയാതെ ഇത്രയും നാൾ കച്ചവടം നടത്തി പറ്റിക്കപ്പെട്ടല്ലോ!'), ('K', 'wide', 'വ്യാപാരികൾ ബാങ്ക് ലോണുകൾക്കായി മാത്രം ഉദ്യം ഉപയോഗിക്കുക.')],
 'വ്യാപാരികളുടെ ഉദ്യം\nലോണിന് മാത്രം', topics.CTAS['ud'][0], example='വിദ്യ', theme='faq', opener='shop',
 cap_ml='റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ മുൻഗണനാ ബാങ്ക് ലോണുകൾക്ക് മാത്രമേ ഉപയോഗിക്കാൻ കഴിയൂ. MSME നിയമപ്രകാരമുള്ള 45 ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം നിർമ്മാണ, സേവന മേഖലകൾക്ക് മാത്രമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Retail and wholesale traders get Udyam registration benefits solely for priority sector lending. They do not get the 45-day payment protection or interest on delayed payments. Comment your questions below.',
 cap_mg='Retail, wholesale traders Udyam registration eduthal priority sector lending labhikkum. Payment delayed 45 days protection ivarkku kittilla. Enthanu doubt? Comment cheyyu.')


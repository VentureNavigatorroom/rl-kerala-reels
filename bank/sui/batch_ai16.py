# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud135', 'tech_founder', 'A', 'office', 'കമ്പനി തുടങ്ങി രണ്ടു വർഷം ആയി.\nഡിപിഐഐടി കിട്ടുമോ?\nപത്ത് വർഷം വരെ സമയം ഉണ്ട്!', [('A', 'wide', 'രാഹുലേ, രണ്ടു വർഷം ആയല്ലോ, ഇനി വൈകിയോ?'), ('V', 'V', 'നേഹ, ഇല്ലേ, പത്ത് വർഷം വരെ സമയം ഉണ്ടല്ലോ!'), ('A', 'A', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് ഇത് കിട്ടും.'), ('V', 'wide', 'ഇനോവേഷൻ ഉണ്ടെങ്കിൽ അപേക്ഷിക്കാം കേട്ടോ.')],
 'കാലാവധി നോക്കൂ\nഇപ്പോൾ തന്നെ അപേക്ഷിക്കൂ', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കമ്പനി രജിസ്റ്റർ ചെയ്ത് പത്ത് വർഷം വരെ ഡിപിഐഐടി അംഗീകാരത്തിന് അപേക്ഷിക്കാം. നിങ്ങളുടെ കമ്പനിയുടെ വർഷങ്ങൾ എത്രയായി?',
 cap_en='You can apply for DPIIT recognition up to ten years from incorporation. How old is your company?',
 cap_mg='Company thudangi pathu varsham vare DPIIT-kku appeyikkam. Ningalude company ethrayayi?')

duo('ud136', 'grant_seeker', 'A', 'library', 'ഡിപിഐഐടി കിട്ടിയ ഉടനെ\nടാക്സ് ഇളവ് വരുമോ?\nവരുമെന്നാണ് പലരും കരുതുന്നത്!', [('A', 'wide', 'അനൂപേ, സർട്ടിഫിക്കറ്റ് കിട്ടി, ഇനി ടാക്സ് ഇല്ലല്ലോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് അങ്ങനെ ഓട്ടോമാറ്റിക് ആയി കിട്ടില്ല.'), ('A', 'A', 'ഇൻകം ടാക്സ് നിയമപ്രകാരം വേറെ അപേക്ഷിക്കണം.'), ('V', 'wide', 'ബോർഡ് അംഗീകാരം കിട്ടിയാലെ ടാക്സ് ഇളവ് ഉള്ളൂ.')],
 'പ്രത്യേകം അപേക്ഷ വേണം\nതെറ്റിധരിക്കരുതേ ഇത്', topics.CTAS['sui'][1], theme='crm',
 cap_ml='ഡിപിഐഐടി അംഗീകാരം കിട്ടിയാൽ ടാക്സ് ഇളവ് തനിയെ വരില്ല. അതിനായി പ്രത്യേക അനുമതി വേണം.',
 cap_en='DPIIT recognition does not automatically give you a tax holiday. You need a separate board approval.',
 cap_mg='DPIIT kittiyal tax ilavu thaniye varilla. Athinayi vere appeyikkendi varum.')

duo('ud137', 'traditional_innovator', 'A', 'rooftop', 'ടേൺഓവർ ഇരുനൂറ് കോടി,\nഇനി ഡിപിഐഐടി കിട്ടുമോ?\nപരിധി കൂട്ടിയത് അറിയാമോ?', [('A', 'wide', 'ശ്യാമേ, വലിയ ടേൺഓവർ ആയാൽ അംഗീകാരം പോകുമോ?'), ('V', 'V', 'ആര്യേ, ഇപ്പോൾ പരിധി ഇരുനൂറ് കോടിയായി മാറ്റിയിട്ടുണ്ട്.'), ('A', 'A', 'ഡീപ് ടെക് കമ്പനികൾക്ക് മുന്നൂറ് കോടിയാണ്.'), ('V', 'wide', 'ഈ തുക കവിയാത്ത കാലം വരെ പ്രശ്നം ഇല്ല.')],
 'പരിധി ശ്രദ്ധിക്കൂ\nകാര്യങ്ങൾ മനസ്സിലാക്കൂ', topics.CTAS['sui'][0], theme='new',
 cap_ml='ടേൺഓവർ പരിധി ഇരുനൂറ് കോടിയായി ഉയർത്തിയിട്ടുണ്ട്. ഡീപ് ടെക് കമ്പനികൾക്ക് ഇത് മുന്നൂറ് കോടിയാണ്.',
 cap_en='The turnover limit has been raised to two hundred crore rupees. For deep tech, it is three hundred.',
 cap_mg='Turnover paridhi 200 crore aayi uyarthiyittundu. Deep tech-kku ithu 300 crore aanu.')

duo('ud139', 'tech_founder', 'A', 'gym', 'ഡീപ് ടെക് കമ്പനികൾക്ക്\nപ്രത്യേക ഇളവ് ഉണ്ടോ?\nകാലാവധി അറിയാമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, സാധാരണ കമ്പനികൾക്ക് പത്ത് വർഷമാണല്ലോ?'), ('V', 'V', 'റിയാ, ഡീപ് ടെക് കമ്പനികൾക്ക് എന്താണ് നിയമം?'), ('A', 'A', 'അവർക്ക് ഇരുപത് വർഷം വരെ സമയം കിട്ടും.'), ('V', 'wide', 'ഈ വ്യത്യാസം മനസ്സിലാക്കി മുന്നോട്ട് പോകൂ.')],
 'വ്യത്യാസം അറിയൂ\nശരിയായ വഴിയിലൂടെ നീങ്ങൂ', topics.CTAS['sui'][1], theme='crm',
 cap_ml='ഡീപ് ടെക് വിഭാഗത്തിൽ പെടുന്ന സ്റ്റാർട്ടപ്പുകൾക്ക് ഇരുപത് വർഷം വരെ കാലാവധി ലഭിക്കാവുന്നതാണ്.',
 cap_en='Deep tech startups get up to twenty years of window for their recognition benefits.',
 cap_mg='Deep tech startups-kku irupathu varsham vare kalavadhi labhikkum.')

duo('ud140', 'grant_seeker', 'A', 'home', 'സർക്കാർ ടെൻഡർ വേണമെങ്കിൽ\nഈ അംഗീകാരം വേണം!\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'അരുണേ, സർക്കാർ പ്രോജക്ടുകളിൽ പങ്കെടുക്കാൻ പറ്റുന്നില്ലേ?'), ('V', 'V', 'സ്നേഹേ, ശരിയായ അംഗീകാരം കൈവശം ഉണ്ടോ?'), ('A', 'A', 'ഡിപിഐഐടി സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ എളുപ്പമാണ്.'), ('V', 'wide', 'പല സ്കീമുകൾക്കും ടെൻഡറുകൾക്കും ഇത് വേണം.')],
 'ഈ വിവരം\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['sui'][0], theme='new',
 cap_ml='നിരവധി സർക്കാർ സ്കീമുകൾക്കും ടെൻഡറുകൾക്കും ഡിപിഐഐടി അംഗീകാരം പ്രയോജനപ്പെടും. ഈ വിവരം കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='DPIIT recognition makes you eligible for many government schemes and tenders. Send this to a friend who needs it.',
 cap_mg='DPIIT recognition nerathe undakunnathu nallathanu. ee vivaram koottukaranu ayachu kodukkoo.')


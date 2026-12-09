# sui: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ut109', 'student_founder', 'A', 'classroom', '3 കാര്യം: DPIIT ആർക്കൊക്കെ കിട്ടും?', [('A', 'wide', 'ആദർശേ, എന്റെ സ്ഥാപനത്തിന് DPIIT അംഗീകാരം അപേക്ഷിക്കാൻ സാധിക്കുമോ?'), ('V', 'V', 'നിമ്മീ, ഏത് തരം ബിസിനസ് ഘടനയാണ് നിങ്ങൾ തിരഞ്ഞെടുത്തത്?'), ('A', 'A', 'പ്രൈവറ്റ് ലിമിറ്റഡ്, LLP, രജിസ്റ്റേഡ് പാർട്ണർഷിപ്പ് എന്നിവയ്ക്കാണ് ഇതിൽ യോഗ്യത.'), ('V', 'wide', 'പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഈ അംഗീകാരം ലഭിക്കില്ല.')],
 'ശരിയായ കമ്പനി ഘടന\nപ്രധാനം', topics.CTAS['sui'][0], theme='tip',
 cap_ml='DPIIT അംഗീകാരം ലഭിക്കുന്നതിന് ബിസിനസിന്റെ രജിസ്ട്രേഷൻ തരം വളരെ പ്രധാനമാണ്. പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഈ സർട്ടിഫിക്കറ്റ് അപേക്ഷിക്കാൻ സാധിക്കില്ല. നിങ്ങളുടെ സ്ഥാപനത്തിന്റെ തരം കൃത്യമായി മനസ്സിലാക്കിയിട്ടുണ്ടോ?',
 cap_en='Business registration type is crucial for DPIIT recognition. Proprietorships are not eligible for this scheme. Have you chosen the right structure for your startup?',
 cap_mg='DPIIT recognition labhikkan business registration type valare pradhanamanu. Proprietorship sthapanangalkku ithu labhikkilla. Ningalude business structure krithyamano?')

duo('ud110', 'tech_founder', 'A', 'rooftop', 'രജിസ്ട്രേഷൻ വന്ന് പത്ത് വർഷം കഴിഞ്ഞോ?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ കമ്പനി തുടങ്ങിയിട്ട് ഇപ്പോൾ പത്ത് വർഷമായി.'), ('V', 'V', 'ആര്യേ, ഇനി DPIIT അംഗീകാരത്തിനായി അപേക്ഷിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'പത്ത് വർഷം കഴിഞ്ഞ സ്ഥാപനങ്ങൾക്ക് സാധാരണ DPIIT അംഗീകാരം കിട്ടില്ല.'), ('V', 'wide', 'ഡീപ്പ് ടെക് കമ്പനികൾക്ക് ഇരുപത് വർഷം വരെ സമയമുണ്ട്.')],
 'സമയപരിധി കൃത്യമായി\nമനസ്സിലാക്കൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ കഴിഞ്ഞ് പത്ത് വർഷത്തിനുള്ളിലാണ് DPIIT അംഗീകാരത്തിനായി അപേക്ഷിക്കേണ്ടത്. എന്നാൽ ഡീപ്പ് ടെക് ബിസിനസുകൾക്ക് ഇതിൽ കൂടുതൽ സമയം ലഭിക്കും. നിങ്ങളുടെ കമ്പനി രജിസ്റ്റർ ചെയ്തിട്ട് എത്ര വർഷമായി?',
 cap_en='DPIIT recognition requires startups to be within 10 years of incorporation. However, Deep Tech companies get a longer timeline. How long has your company been registered?',
 cap_mg='Company registration kazhinju 10 varshathinullil DPIIT apply cheyyanam. Pakshe Deep Tech businessukalkku kooduthal samayam kittum. Ningalude company thudangeittu ethra varshamayi?')

duo('ud111', 'investor_ready', 'B', 'metro', 'DPIIT കിട്ടിയാൽ നികുതി ഒഴിവാകുമോ?', [('A', 'wide', 'കിരണേ, DPIIT കിട്ടിയതോടെ ടാക്സ് ഹോളിഡേ കിട്ടിയെന്ന് കരുതരുത്.'), ('V', 'V', 'അഞ്ജലീ, അത് ഓട്ടോമാറ്റിക്കായി ലഭിക്കുന്ന ഒന്നല്ലേ?'), ('A', 'A', 'ടാക്സ് ഹോളിഡേക്കായി ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിൽ പ്രത്യേക അപേക്ഷ നൽകണം.'), ('V', 'wide', 'ആദായനികുതി ഇളവ് ഇതിലൂടെ വേറെ അപ്ലൈ ചെയ്ത് വാങ്ങണം.')],
 'ഓരോ അപേക്ഷയും\nപ്രത്യേകം മനസ്സിലാക്കൂ', topics.CTAS['sui'][1], theme='faq',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ചതുകൊണ്ട് മാത്രം മൂന്ന് വർഷത്തെ ആദായനികുതി ഇളവ് സ്വയം ലഭിക്കില്ല. ഇതിനായി പ്രത്യേകമായി ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിൽ അപേക്ഷ സമർപ്പിക്കണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ വിവരങ്ങൾ ആവശ്യമെന്നുണ്ടോ?',
 cap_en='DPIIT recognition does not automatically grant the 3-year tax holiday. Founders must submit a separate application to the Inter-Ministerial Board. Would you like to know more about this process?',
 cap_mg='DPIIT recognition kittiyathu kondu mathram tax holiday swayam labhikkilla. Ithinayi Inter-Ministerial Boardil prathyekam apply cheyyanam. Ee karyam munpe ariyamayirunno?')

duo('ud113', 'grant_seeker', 'B', 'library', 'സർക്കാർ ടെൻഡറുകൾ എളുപ്പത്തിൽ കിട്ടാൻ', [('A', 'wide', 'അനൂപേ, സർക്കാരിന്റെ വലിയ ടെൻഡറുകളിൽ പങ്കെടുക്കാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, സ്റ്റാർട്ടപ്പുകൾക്ക് അതിൽ എന്തെങ്കിലും മുൻഗണനയുണ്ടോ?'), ('A', 'A', 'DPIIT അംഗീകാരമുള്ളവർക്ക് കേന്ദ്ര സംസ്ഥാന സ്കീമുകളിലും ടെൻഡറുകളിലും ഇളവുകൾ കിട്ടും.'), ('V', 'wide', 'തൊഴിൽ നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്തലും സാധ്യമാണ്.')],
 'സർക്കാരിന്റെ ആനുകൂല്യങ്ങൾ\nഉപയോഗപ്പെടുത്തൂ', topics.CTAS['sui'][1], theme='crm',
 cap_ml='DPIIT അംഗീകാരം ഉള്ള സ്ഥാപനങ്ങൾക്കിടയിൽ സർക്കാർ ടെൻഡറുകളിലും അപേക്ഷകളിലും പ്രത്യേക ഇളവുകൾ ലഭ്യമാണ്. തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്താനും ഇത് സഹായിക്കും. ഈ ആനുകൂല്യങ്ങൾ ഉപയോഗപ്പെടുത്താൻ ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='DPIIT recognised startups enjoy relaxations in government tenders and procurement schemes. It also enables self-certification under labor and environmental laws. Are you leveraging these benefits?',
 cap_mg='DPIIT recognition ullavarkku govt tendersilum schemesilum ilavukal kittum. Labor, environment niyamangalil self-certification cheyyanum ithu sahayikkum. Ee benefits upayogapuduthiyitto?')

duo('ud114', 'tech_founder', 'B', 'beach', 'പുതിയ ആശയം മാത്രം പോര എന്ത് വേണം?', [('A', 'wide', 'നിഖിലേ, ഒരു പുതിയ ബിസിനസ് തുടങ്ങി, DPIIT അപേക്ഷിക്കാൻ എന്താണ് വേണ്ടത്?'), ('V', 'V', 'ദിവ്യേ, വെറുമൊരു കമ്പനി രജിസ്ട്രേഷൻ മാത്രം മതിയോ?'), ('A', 'A', 'ഉൽപ്പന്നത്തിലോ സേവനത്തിലോ ഇന്നൊവേഷൻ അല്ലെങ്കിൽ സ്കേലബിൾ മോഡൽ തെളിയിക്കണം.'), ('V', 'wide', 'പുതിയ സാങ്കേതികവിദ്യയോ മെച്ചപ്പെട്ട രീതിയോ ഇതിൽ നിർബന്ധമാണ്.')],
 'ഇന്നൊവേഷൻ വ്യക്തമായി\nകാണിക്കൂ', topics.CTAS['sui'][0], theme='faq',
 cap_ml='DPIIT അംഗീകാരത്തിന് പുതിയ സാങ്കേതികവിദ്യയോ ഉൽപന്നങ്ങളിലെ ഇന്നൊവേഷനോ സ്കേലബിൾ ബിസിനസ് മാതൃകയോ അത്യാവശ്യമാണ്. വെറുമൊരു കമ്പനി രജിസ്ട്രേഷൻ മാത്രം കൊണ്ട് അപേക്ഷ നിരസിക്കപ്പെടാം. നിങ്ങളുടെ ഐഡിയയിൽ ഇന്നൊവേഷൻ ഉണ്ടോ?',
 cap_en='Innovation or scalability is mandatory for obtaining DPIIT recognition. Mere company registration is not sufficient to qualify. Does your business model feature innovation?',
 cap_mg='DPIIT recognition kittan productil innovation allekil scalable business model venam. Veruthe registration mathram pora. Ningalude businessil innovation undo?')

toon('ux17', 'grant_seeker', 'B', {'A': 'വാസു', 'B': 'അമ്മൂമ്മ', 'C': 'അമൽ'}, 'പത്ത് വർഷം കഴിഞ്ഞ കമ്പനി.\nDPIIT അംഗീകാരത്തിന് അർഹതയുണ്ടോ?', [('A', 'അമ്മൂമ്മേ, പത്ത് വർഷം കഴിഞ്ഞ കമ്പനിക്ക് DPIIT അംഗീകാരം കിട്ടുമോ?'), ('B', 'വാസു, ഇൻകോർപ്പറേഷൻ കഴിഞ്ഞ് പത്ത് വർഷം കഴിഞ്ഞാൽ ഈ അംഗീകാരത്തിന് അർഹതയില്ല.'), ('A', 'അപ്പോൾ ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പിന്റെ കാലാവധിയോ?'), ('B', 'അഞ്ച് വർഷം കഴിഞ്ഞ ഡീപ് ടെക് സ്ഥാപനങ്ങൾക്ക് പ്രത്യേക ഇളവുകൾ ബാധകമാണ്.')],
 {'title': 'DPIIT അംഗീകാര നിയമങ്ങൾ', 'rows': [('കാലാവധി', 'പത്ത് വർഷത്തിൽ താഴെ'), ('ഡീപ് ടെക്', 'ഇരുപത് വർഷം വരെ'), ('പ്രൊപ്രൈറ്റർഷിപ്പ്', 'അർഹതയില്ല')], 'total': ('പ്രധാന നിബന്ധന', 'ഇന്നൊവേഷൻ')},
 ['രജിസ്ട്രേഷൻ കഴിഞ്ഞ് പത്ത് വർഷത്തിൽ താഴെയായിരിക്കണം.', 'ഡീപ് ടെക് സംരംഭങ്ങൾക്ക് ഇരുപത് വർഷം വരെ ഇളവുണ്ട്.'],
 'കാലാവധി കൃത്യമായി നോക്കുക.\nനിയമങ്ങൾ മനസ്സിലാക്കുക.', topics.CTAS['sui'][0], mentor='B', series='വാസുവിന്റെ കയർ മെഷീൻ', ep=17, next='അടുത്ത എപ്പിസോഡിൽ കൂടുതൽ വിവരങ്ങൾ.', scene='shop', theme='faq',
 cap_ml='വാസുവിന്റെ കയർ മെഷീൻ, എപ്പിസോഡ് 17: DPIIT അംഗീകാരത്തിന്റെ കാലാവധി എത്രയാണെന്ന് അറിയാമോ? പത്ത് വർഷം കഴിഞ്ഞ കമ്പനികൾക്ക് ഇത് കിട്ടില്ലെന്ന് അമ്മൂമ്മ പറഞ്ഞുതരുന്നു. ഈ നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. കൂടുതൽ അറിയാൻ DPIIT എന്ന് കമന്റ് ചെയ്യൂ!',
 cap_en='Vasuvinte Coir Machine, episode 17: Do you know the validity period of DPIIT recognition? Ammuma explains that companies older than ten years are not eligible. Check out these rules. Comment DPIIT to know more!',
 cap_mg='Vasuvinte Coir Machine, episode 17: DPIIT recognition inte kaalavadhi ethra aanennu ariyamo? Comment cheyyoo DPIIT!')


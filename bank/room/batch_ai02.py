# room: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rmd008', 'paper_chaos', 'A', 'office', 'കമ്പനിയുടെ ROC ഫയലിംഗ്\nരേഖ തിരഞ്ഞ് നേരം പോയോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ ROC ഫയലിംഗ് ഡെഡ്\u200cലൈൻ അടുത്തപ്പോൾ പഴയ പിഡിഎഫ് കാണാനില്ല.'), ('V', 'V', 'നേഹ, വാട്\u200cസ്\u200cആപ്പിലും ഡ്രൈവിലും തിരഞ്ഞ് സമയം കളയുകയാണോ?'), ('A', 'A', 'എല്ലാ സർട്ടിഫിക്കറ്റുകളും ഒരുപോലെ സൂക്ഷിക്കാൻ ഒരു ഡിജിറ്റൽ ഇടമുണ്ട്.'), ('V', 'wide', 'ഫൈൻ ഒഴിവാക്കാൻ ഡെഡ്\u200cലൈൻ ഓര്മപ്പെടുത്തലുകളും ഇതിൽ ലഭിക്കും.')],
 'ഫൈൻ ഒഴിവാക്കാം\nരേഖകൾ സൂക്ഷിക്കാം', topics.CTAS['room'][0], theme='crm',
 cap_ml='കമ്പനിയുടെ ROC ഫയലിങ് സമയത്ത് രേഖകൾ തിരഞ്ഞ് സമയം കളയാതിരിക്കൂ. എല്ലാ ബിസിനസ് ഫയലുകളും ഡെഡ്\u200cലൈൻ റിമൈൻഡറുകളും ഒരിടത്ത് വേണോ? വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരാൻ ROOM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Stop searching for business documents at the last minute before compliance deadlines. Keep every paper and deadline alert in one place. Comment ROOM to join the waitlist.',
 cap_mg='Company ROC filing samayathu rekhakal thirinju samayam kalayathirikku. Ella business filesum deadline remindersum oridathu veno? Waitlistil cheran ROOM ennu comment cheyyu.')

duo('rmd009', 'investor_ready', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ ചോദിച്ച രേഖകൾ\nനിങ്ങളുടെ കയ്യിൽ റെഡിയാണോ?', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ ചോദിച്ച ഇൻകോർപ്പറേഷൻ സർട്ടിഫിക്കറ്റ് ഗൂഗിൾ ഡ്രൈവിൽ തപ്പുകയാണ്.'), ('V', 'V', 'ആര്യേ, അവസരം വരുമ്പോൾ ഫയലുകൾ കൃത്യമായി നൽകാൻ കഴിഞ്ഞില്ലെങ്കിൽ തിരിച്ചടിയാകും.'), ('A', 'A', 'എല്ലാ ലീഗൽ പേപ്പറും ഒരുമിച്ച് ഒരിടത്ത് വെച്ചാൽ ഭയം വേണ്ട.'), ('V', 'wide', 'ഏതൊക്കെ രേഖകളാണ് ബാക്കിയുള്ളതെന്ന് ചെക്\u200cലിസ്റ്റ് വഴി അറിയാം.')],
 'ഫയലുകൾ റെഡിയാക്കൂ\nഇൻവെസ്റ്ററെ നേടൂ', topics.CTAS['room'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാർ ചോദിക്കുമ്പോൾ കമ്പനി രേഖകൾ ഉടൻ നൽകാൻ സാധിക്കുന്നുണ്ടോ? മിസ്സിംഗ് പേപ്പറുകൾ കണ്ടെത്താനും ഫയലുകൾ സൂക്ഷിക്കാനും സഹായിക്കുന്ന സംവിധാനം വരുന്നു. വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരാൻ ROOM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Are your company documents ready when investors ask for due diligence? Track missing papers and keep files organized in one place. Comment ROOM to join the waitlist.',
 cap_mg='Investor choodikkuumbol company rekhakal udan nalkan sadhikunnundo? Missing papers kandethanum files sookshikkanum sahikkunna samvidhanam varunnu. Waitlistil cheran ROOM ennu comment cheyyu.')

duo('rmd010', 'loan_ready', 'B', 'home', 'ബാങ്ക് ലോണിന് ആവശ്യമായ\nരേഖകൾ ചിതറിക്കിടക്കുകയാണോ?', [('A', 'wide', 'അരുണേ, ബാങ്ക് ലോണിന് അപേക്ഷിക്കാൻ ചെന്നപ്പോൾ ജിഎസ്\u200cടിയും പേപ്പറും കിട്ടുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, പ്രധാനപ്പെട്ട ഫയലുകൾ പലയിടത്തായി പോയാൽ അപേക്ഷ വൈകും.'), ('A', 'A', 'ഒരു ഡിജിറ്റൽ റൂമിൽ എല്ലാം സൂക്ഷിച്ചാൽ ഈ പ്രശ്നം മാറും.'), ('V', 'wide', 'മാസം 199 രൂപയ്ക്ക് ഈ സൌകര്യം ലഭിക്കും.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['room'][0], theme='new',
 cap_ml='ബാങ്ക് ലോണിനും മറ്റ് ആവശ്യങ്ങൾക്കുമായി ബിസിനസ് രേഖകൾ കൃത്യമായി സൂക്ഷിക്കാൻ വിഷമിക്കുന്ന പ്രവാസി സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ. വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരാൻ ROOM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Send this to your NRI friend who is struggling to organize business documents for bank loans back home. Comment ROOM to join the waitlist.',
 cap_mg='Bank loanum mattu aavashyangalkkumayi business rekhakal krithyamayi sookshikkan vishamikkunna pravasi suhruthukalkku ithu ayachu kodukkoo. Waitlistil cheran ROOM ennu comment cheyyu.')

duo('rmd011', 'deadline_misser', 'B', 'metro', 'കമ്പനിയുടെ ജിഎസ്\u200cടി ഫയലിംഗ്\nതീയതി ഓർക്കാൻ പറ്റിയില്ലേ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ജിഎസ്\u200cടി തീയതി മറന്നത് കാരണം പെനാൽറ്റി വന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഓരോ മാസത്തെയും ഡെഡ്\u200cലൈൻ ഓർത്തു വെക്കാൻ പ്രയാസമാണ്.'), ('A', 'A', 'കംപ്ലയൻസ് ഡെഡ്\u200cലൈനുകൾ കൃത്യമായി ഓർമ്മിപ്പിക്കുന്ന റൂം വരുന്നുണ്ട്.'), ('V', 'wide', 'കൂട്ടുകാരെ റഫർ ചെയ്താൽ രണ്ട് മാസം സൌജന്യമായി ലഭിക്കും.')],
 'ഡെഡ്\u200cലൈനുകൾ മറക്കണ്ട\nപെനാൽറ്റി ഒഴിവാക്കാം', topics.CTAS['room'][0], theme='crm',
 cap_ml='കംപ്ലയൻസ് തീയതികൾ മറന്ന് പിഴ ഒടുക്കേണ്ട അവസ്ഥ വന്നിട്ടുണ്ടോ? കൃത്യമായ ഓര്മപ്പെടുത്തലുകളും ഫയൽ സ്റ്റോറേജും ഇനി ഒരിടത്ത് ലഭിക്കും. വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരാൻ ROOM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Have you paid penalties for missing compliance deadlines? Get legal date alerts and document tracking in one place. Comment ROOM to join the waitlist.',
 cap_mg='Compliance theethikal marannu piza odukkenda avastha vannittundo? Krithyamaya ormappaduthalukalum file storagum ini oridathu labhikkum. Waitlistil cheran ROOM ennu comment cheyyu.')

duo('rmd012', 'paper_chaos', 'B', 'classroom', 'സ്റ്റാർട്ടപ്പ് ഗ്രാന്റ് അപേക്ഷയ്ക്ക്\nരേഖ കാണാതെ വാല്യുവേഷൻ പോയോ?', [('A', 'wide', 'ആദർശേ, KSUM ഗ്രാന്റിന് അപേക്ഷിക്കാൻ നോക്കുമ്പോൾ സർട്ടിഫിക്കറ്റ് മിസ്സിംഗ് ആണ്.'), ('V', 'V', 'നിമ്മീ, അവസാന നിമിഷം പേപ്പറുകൾ തപ്പുന്നത് വലിയ നഷ്ട ഉണ്ടാക്കും.'), ('A', 'A', 'റൂമിൽ ഫയലുകൾ വെച്ചാൽ ഏതൊക്കെ രേഖ ലൈവാണ് എന്ന് കാണാം.'), ('V', 'wide', 'ആദ്യ വെയ്റ്റ്\u200cലിസ്റ്റിൽ സൌജന്യമായി അംഗമാകാം.')],
 'നിങ്ങൾക്ക് ഇതിൽ എന്ത്\nസംശയമാണ്? കമന്റ് ചെയ്യൂ', topics.CTAS['room'][0], theme='faq',
 cap_ml='ഗ്രാന്റുകൾക്കും മറ്റ് ആവശ്യങ്ങൾക്കുമായി സർട്ടിഫിക്കറ്റുകൾ സമയത്തിന് കിട്ടാതിരുന്നിട്ടുണ്ടോ? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരാൻ ROOM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Have you missed out on grants because documents were not handy? What questions do you have about this? Comment below and we will make reels for good questions. Comment ROOM to join the waitlist.',
 cap_mg='Grantukalkkum mattu aavashyangalkkumayi certificates samayathu kittathirunnittundo? Ninkalkku ithil enthu samshayamana? Comment cheyyu, nalla chodyankalkku njangal reel cheyyum. Waitlistil cheran ROOM ennu comment cheyyu.')

duo('rmd013', 'investor_ready', 'A', 'gym', 'കമ്പനിയുടെ ലൈസൻസ് പുതുക്കാൻ\nസമയമായത് അറിഞ്ഞില്ലേ?', [('A', 'wide', 'ജസ്റ്റിനേ, കമ്പനിയുടെ ലൈസൻസ് കാാലാവധി കഴിഞ്ഞ വിവരം വൈകിയാണ് അറിഞ്ഞത്.'), ('V', 'V', 'റിയാ, സ്ഥാപനം തുടങ്ങി കഴിഞ്ഞാൽ തീയതികൾ ഓർക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('A', 'A', 'എല്ലാ ലൈസൻസുകളും കൃത്യമായി ട്രാക്ക് ചെയ്യാൻ നാവിഗേറ്റർ റൂം വരുന്നു.'), ('V', 'wide', 'ലോഞ്ചിന് മുൻപ് വെയ്റ്റ്\u200cലിസ്റ്റിൽ ബുക്ക് ചെയ്യാം.')],
 'ലൈസൻസുകൾ ട്രാക്ക് ചെയ്യാം\nബിസിനസ് സുരക്ഷിതമാക്കാം', topics.CTAS['room'][0], theme='new',
 cap_ml='ബിസിനസ് ലൈസൻസുകൾ കൃത്യസമയത്ത് പുതുക്കാൻ മറന്നുപോകാറുണ്ടോ? റിമൈൻഡറുകളും ഡോക്യുമെന്റ് ട്രാക്കിംഗും ഒരിടത്ത് ലഭിക്കാൻ വെയ്റ്റ്\u200cലിസ്റ്റിൽ അംഗമാകൂ. ROOM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you forget to renew your business licences on time? Join the waitlist to get reminders and document tracking in one space. Comment ROOM to get early access.',
 cap_mg='Business licences krithyasamayathu puthukkan marannupogarundo? Remindersum document trackingum oridathu labhikkan waitlistil angamagu. ROOM ennu comment cheyyu.')

duo('rmt014', 'paper_chaos', 'B', 'library', '3 കാര്യം:\nബിസിനസ് രേഖകൾ സൂക്ഷിക്കാൻ', [('A', 'wide', 'അനൂപേ, ബിസിനസ് സർട്ടിഫിക്കറ്റുകൾ ഡിജിറ്റലായി ഒരിടത്ത് മാത്രം സൂക്ഷിക്കുക.'), ('V', 'V', 'ഗ്രീഷ്മേ, നിയമപരമായ ഡെഡ്\u200cലൈനുകൾക്ക് കലണ്ടർ റിമൈൻഡർ സെറ്റ് ചെയ്യുക.'), ('A', 'A', 'ഏതൊക്കെ രേഖ കാണാനില്ല എന്ന് കൃത്യമായി ചെക്ക് ചെയ്യുക.'), ('V', 'wide', 'ഇതെല്ലാം ഒരുമിച്ച് ചെയ്യാൻ നാവിഗേറ്റർ റൂം സഹായിക്കും.')],
 'രേഖകൾ സുരക്ഷിതമാക്കൂ\nടെൻഷൻ ഒഴിവാക്കൂ', topics.CTAS['room'][0], theme='tip',
 cap_ml='ബിസിനസ് രേഖകൾ നഷ്ടപ്പെടാതെ സൂക്ഷിക്കാനും ഡെഡ്\u200cലൈനുകൾ ഓര്ക്കാനും സഹായകരമായ വഴികൾ ഇതാ. ഫയലുകൾ ഒരിടത്ത് മാനേജ് ചെയ്യാൻ ROOM എന്ന് കമന്റ് ചെയ്ത് വെയ്റ്റ്\u200cലിസ്റ്റിൽ ചേരൂ.',
 cap_en='Here are 3 tips to store your business documents safely and track deadlines easily. Comment ROOM to join the waitlist for Navigator Room.',
 cap_mg='Business rekhakal nashtappedathe sookshikkanum deadlinukal orkkanum sahayakaramaya vazhikal itha. Files oridathu manage cheyyan ROOM ennu comment cheythu waitlistil cheru.')


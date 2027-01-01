# raise: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rzd075', 'preseed_mvp', 'B', 'office', 'ഐഡിയ മാത്രമുള്ളപ്പോൾ\nഫണ്ട് കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, പ്രീ-സീഡ് സ്റ്റേജിൽ ഐഡിയ മാത്രം വെച്ച് ഫണ്ട് ചോദിക്കാമോ?'), ('V', 'V', 'നേഹ, ഐഡിയയെക്കാൾ ഒരു MVP അതായത് മിനിമം വയബിൾ പ്രോഡക്റ്റ് ഉണ്ടോ എന്നാണ് നോക്കുക.'), ('A', 'A', 'മിനിമം വയബിൾ പ്രോഡക്റ്റ് എന്ന് പറഞ്ഞാൽ സിംപിൾ ആയിട്ടുള്ള ഒരു വർക്കിംഗ് മോഡൽ.'), ('V', 'wide', 'അത് കയ്യിലുണ്ടെങ്കിൽ ഇൻവെസ്റ്റർക്ക് വിശ്വാസം കൂടും.')],
 'ആദ്യം ഒരു MVP\nപിന്നെ ഫണ്ട്', topics.CTAS['raise'][1], theme='faq',
 cap_ml='ഐഡിയ മാത്രം പോരാ, ഒരു MVP എങ്കിലും കയ്യിലുണ്ടോ എന്ന് ഇൻവെസ്റ്റർ നോക്കും. ബിസിനസ് തുടങ്ങാൻ പണം ചോദിക്കുന്നതിന് മുൻപ് ഇത് ശ്രദ്ധിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Investors look for an MVP even at the pre-seed stage. Build a simple working model before pitching. What doubts do you have about this? Comment below and we will make a reel for good questions.',
 cap_mg='Idea mathram pora, oru MVP enkilum kayyilundo ennu investor nokkum. Business thudangan panam chodikkunnathinu munpu ithu sredhikkanam. Ningalkku ithil enthu samshayam aanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('rzd076', 'late_founder', 'B', 'rooftop', 'LLP രജിസ്റ്റർ ചെയ്താൽ\nഫണ്ട് കിട്ടില്ലേ?', [('A', 'wide', 'ശ്യാമേ, പാലക്കാട് ഒരു ഫൗണ്ടർ LLP തുടങ്ങി, പക്ഷെ ഇൻവെസ്റ്റർ പണം തരാൻ മടിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, വെഞ്ച്വർ ക്യാപിറ്റൽ ഫണ്ടുകൾ വരണമെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആണ് നല്ലത്.'), ('A', 'A', 'LLP ആകുമ്പോൾ ഷെയറുകൾ ഇഷ്യു ചെയ്യുന്നതിനും വാല്യുവേഷനും ഒക്കെ കുറച്ച് പരിമിതികൾ ഉണ്ട്.'), ('V', 'wide', 'ഫണ്ട് കിട്ടണമെങ്കിൽ സ്ട്രക്ചർ മാറ്റി പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കുന്നതാണ് ബുദ്ധി.')],
 'ഫണ്ട് വേണമെങ്കിൽ\nപ്രൈവറ്റ് ലിമിറ്റഡ്', topics.CTAS['raise'][1], theme='new',
 cap_ml='നിങ്ങൾ ഫണ്ട് കണ്ടെത്താൻ പ്ലാൻ ചെയ്യുന്നുണ്ടെങ്കിൽ LLP ഒഴിവാക്കി പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങുന്നതാണ് നല്ലത്. ഇൻവെസ്റ്റർമാർ എപ്പോഴും പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികളെയാണ് ഇഷ്ടപ്പെടുന്നത്. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ഗ്രൂപ്പുകളിലേക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='If you plan to raise funds, choosing a Private Limited company is better than an LLP. Investors generally prefer this structure. Share this info with your business groups.',
 cap_mg='Ningal fund kandethan plan cheyyunnundengil LLP ozhivakki Private Limited company thudangunnathaanu nallathu. Investors eppozhum Private Limited companykale aanu ishtappedunnathu. Ee vivaram ningalude business groupukalilekku share cheyyu.')

duo('rzd077', 'community_first', 'A', 'metro', 'ഗ്രൂപ്പിൽ നിന്ന്\nപണം പിരിക്കാമോ?', [('A', 'wide', 'കിരണേ, നമ്മുടെ കമ്മ്യൂണിറ്റിയിൽ നിന്ന് പണം പിരിച്ച് ബിസിനസ് തുടങ്ങിയാലോ?'), ('V', 'V', 'അഞ്ജലീ, സൂക്ഷിക്കണം, പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റ് വഴി ഒരു വർഷം 200 പേരിൽ കൂടുതൽ പാടില്ല.'), ('A', 'A', 'അതിൽ കൂടുതൽ ആളുകൾ ഉണ്ടെങ്കിൽ അത് പബ്ലിക് ഓഫർ ആയി മാറും.'), ('V', 'wide', 'അങ്ങനെ നിയമം ലംഘിച്ചാൽ വലിയ പിഴ വരാൻ സാധ്യതയുണ്ട്.')],
 'ലിമിറ്റ് 200 പേർ\nനിയമം മറക്കണ്ട', topics.CTAS['raise'][1], theme='faq',
 cap_ml='ഒരു സാമ്പത്തിക വർഷം 200 പേരിൽ കൂടുതൽ ആളുകളിൽ നിന്ന് പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റ് വഴി പണം വാങ്ങാൻ നിയമം അനുവദിക്കുന്നില്ല. ഇത് ലംഘിക്കുന്നത് വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകും. ഈ നിയമം അറിയാത്ത ഒരു സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Law limits private placement to 200 people in a financial year. Exceeding this makes it a public offer with heavy penalties. Send this to a friend who doesn't know this rule.",
 cap_mg='Oru sambathika varsham 200 peril kooduthal aalukalil ninnu private placement vazhi panam vangan niyamam anuvadhikkunnilla. Ithu langhikkunnathu valiya prashnangalkku karanamakum. Ee niyamam ariyatha oru suhruthinu ithu ayachu kodukkoo.')

duo('rzd079', 'marketplace_raise', 'B', 'home', 'പിച്ച് ഡെക്കിൽ\nപ്രൊജക്ഷൻ ഉണ്ടോ?', [('A', 'wide', 'അരുണേ, കണ്ണൂരിൽ ഒരു സ്റ്റാർട്ടപ്പ് ഡെക്ക് ഉണ്ടാക്കുന്നു, പക്ഷെ പ്രൊജക്ഷൻ എങ്ങനെ എന്ന് അറിയില്ല.'), ('V', 'V', 'സ്നേഹേ, അടുത്ത മൂന്ന് വർഷം എത്ര വരുമാനം വരും, എന്ത് ചെലവാകും എന്ന് കാണിക്കണം.'), ('A', 'A', 'പിച്ച് ഡെക്ക് എന്ന് പറയുന്നത് നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ കാണിക്കുന്ന പ്രസന്റേഷൻ ആണ്.'), ('V', 'wide', 'ഇൻവെസ്റ്റർക്ക് വിശ്വാസം വരാൻ കൃത്യമായ കണക്കുകൾ അവിടെ വേണം.')],
 'കണക്കുകൾ കൃത്യം\nഫണ്ട് ഉറപ്പ്', topics.CTAS['raise'][1], theme='crm',
 cap_ml='പിച്ച് ഡെക്കിൽ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻസ് ചേർക്കുന്നത് ഇൻവെസ്റ്റർമാരുടെ വിശ്വാസം വർദ്ധിപ്പിക്കും. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ കൃത്യമായ കണക്കുകളോടെ അവതരിപ്പിക്കാൻ പഠിക്കണം. ഇത് ഗൾഫിലുള്ള നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Adding financial projections to your pitch deck builds investor trust. Learn to present your business plan with accurate numbers. Send this to your friend in the Gulf.',
 cap_mg='Pitch deckil financial projections cherkkunnathu investormarude vishwasam vardhippikkum. Ningalude business plan krithyamaya kanakkukalode avatharippikkan padikkanam. Ithu Gulf-ulla ningalude suhruthinu ayachu kodukkoo.')

duo('rzd080', 'preseed_mvp', 'A', 'classroom', 'KSUM ഗ്രാന്റ്\nകിട്ടിയാൽ ഫണ്ടായോ?', [('A', 'wide', 'ആദർശേ, KSUM ഗ്രാന്റ് കിട്ടി, ഇനി ഇൻവെസ്റ്ററെ നോക്കേണ്ട കാര്യമില്ലല്ലോ?'), ('V', 'V', 'നിമ്മീ, ഗ്രാന്റ് എന്ന് പറഞ്ഞാൽ തിരിച്ചു കൊടുക്കേണ്ടാത്ത പണം ആണ്, പക്ഷെ അത് ഇൻവെസ്റ്റ്\u200cമെന്റ് അല്ല.'), ('A', 'A', 'KSUM കേരള സർക്കാരിന്റെ ഏജൻസി ആണ്, അവർ നമുക്ക് ആദ്യഘട്ടത്തിൽ സഹായം നൽകുന്നു.'), ('V', 'wide', 'ബിസിനസ് വലുതാക്കാൻ ഇൻവെസ്റ്ററെ കണ്ട് ഇക്വിറ്റി കൊടുത്ത് ഫണ്ട് കണ്ടെത്തേണ്ടി വരും.')],
 'ഗ്രാന്റ് തുടക്കം\nഫണ്ട് വളർച്ച', topics.CTAS['raise'][1], theme='faq',
 cap_ml='KSUM ഗ്രാന്റുകൾ ബിസിനസ് തുടങ്ങാൻ വലിയ സഹായമാണ്, എന്നാൽ അത് നിക്ഷേപമല്ല. ബിസിനസ് സ്കെയിൽ ചെയ്യാൻ ഇൻവെസ്റ്റർമാരിൽ നിന്ന് ഫണ്ട് കണ്ടെത്തേണ്ടി വരും. പുതിയ ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='KSUM grants are a great start but they are not the same as investment. You will need investors to scale your business later. Send this to a friend starting a new shop.',
 cap_mg='KSUM grantukal business thudangan valiya sahayamannu, ennal athu nikshepamalla. Business scale cheyyan investormaril ninnu fund kandethandi varum. Puthiya shop thudangunna suhruthinu ithu ayachu kodukkoo.')

duo('rzt081', 'preseed_mvp', 'A', 'library', '3 കാര്യം:\nഫണ്ട് ചോദിക്കും മുൻപ്', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്ററെ കാണാൻ പോകുമ്പോൾ എന്തൊക്കെ കയ്യിൽ കരുതണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യത്തേത് ഒരു പിച്ച് ഡെക്ക്, രണ്ടാമത്തേത് ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ റിപ്പോർട്ട്.'), ('A', 'A', 'മൂന്നാമത് നിങ്ങളുടെ കയ്യിൽ ഒരു വർക്കിംഗ് MVP ഉണ്ടെന്ന് ഉറപ്പ് വരുത്തുക.'), ('V', 'wide', 'ഇത്രയും ഉണ്ടെങ്കിൽ നിങ്ങൾക്ക് ആത്മവിശ്വാസത്തോടെ സംസാരിക്കാം.')],
 'തയ്യാറെടുപ്പ് പ്രധാനം\nഫണ്ട് എളുപ്പം', topics.CTAS['raise'][1], theme='tip',
 cap_ml='ഫണ്ട് ചോദിക്കാൻ പോകുന്നതിന് മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ കൃത്യമായി തയ്യാറാക്കി എന്ന് ഉറപ്പ് വരുത്തുക. നല്ലൊരു പിച്ച് ഡെക്കും വർക്കിംഗ് മോഡലും വിജയസാധ്യത വർദ്ധിപ്പിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Ensure these three things are ready before meeting an investor. A good pitch deck and a working model increase your chances of success. What are your doubts? Comment below.',
 cap_mg='Fund chodikkaan pokunnathinu munpu ee moonnu karyangal krithyamayi thayyaraki ennu urappu varuthuka. Nalloru pitch deckum working modelum vijayasadhyatha vardhippikkum. Ningalkku ithil enthu samshayam aanu? Comment cheyyu.')


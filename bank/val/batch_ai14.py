# val: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd075', 'share_transfer', 'B', 'library', 'ഷെയർ കൈമാറാൻ\nപഴയ റിപ്പോർട്ട് മതിയോ?', [('A', 'wide', 'അനൂപേ, കമ്പനിയുടെ ഷെയർ മാറ്റാൻ പഴയ വാല്യുവേഷൻ മതിയോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, വാല്യുവേഷൻ റിപ്പോർട്ടിന് നിശ്ചിത കാലാവധി മാത്രമേയുള്ളൂ.'), ('A', 'A', 'ബിസിനസ് വളരുന്നതിനനുസരിച്ച് പുതിയ റിപ്പോർട്ട് എടുക്കണം.'), ('V', 'wide', 'ഓരോ തവണ ഷെയർ മാറ്റുമ്പോഴും പുതിയ കണക്ക് ആവശ്യമാണ്.')],
 'കാലഹരണപ്പെട്ട റിപ്പോർട്ട്\nഉപയോഗിക്കരുത്', topics.CTAS['val'][0], theme='faq',
 cap_ml='ഷെയർ കൈമാറ്റത്തിന് പഴയ വാല്യുവേഷൻ റിപ്പോർട്ടുകൾ ഉപയോഗിക്കാൻ കഴിയില്ല. ഓരോ പ്രത്യേക ആവശ്യത്തിനും പുതിയ റിപ്പോർട്ട് എടുക്കുന്നതാണ് ഉചിതം. നിങ്ങൾക്ക് ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Old valuation reports cannot be used for share transfers. It is best to get a new report for each specific purpose. Do you want to know more about this?',
 cap_mg='Share kaimarathinu pazhaya valuation reportukal upayogikkan kazhiyilla. Oro prathyeka aavashyathinum puthiya report edukunnathannu uchitham. Ningalkku ithinekkurichu kooduthal ariyano?')

duo('qvt076', 'raising_round', 'B', 'home', '3 കാര്യങ്ങൾ:\nവാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കുമ്പോൾ', [('A', 'wide', 'അരുണേ, വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം, റിപ്പോർട്ട് നൽകുന്നത് അംഗീകൃത വാല്യുവർ ആണെന്ന് ഉറപ്പാക്കുക.'), ('A', 'A', 'രണ്ടാമത്, ബിസിനസ് മോഡലും പ്രൊജക്ഷനും കൃത്യമായി നൽകുക.'), ('V', 'wide', 'റിപ്പോർട്ടിന്റെ കാലാവധി കഴിഞ്ഞ് അത് ഉപയോഗിക്കരുത്.')],
 'കൃത്യമായ കണക്ക്\nബിസിനസ് വളർച്ചയ്ക്ക്', topics.CTAS['val'][1], theme='tip',
 cap_ml='വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ ഇവിടെയുണ്ട്. ശരിയായ വാല്യുവറെ തിരഞ്ഞെടുക്കുന്നത് വളരെ പ്രധാനമാണ്. ഇത് നിങ്ങളുടെ ബിസിനസ് പാർട്ണർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Here are 3 things to keep in mind when getting a valuation report. Choosing the right valuer is very important. Share this with your business partner.',
 cap_mg='Valuation report edukumbol shradhikenda 3 karyangal ivideyundu. Shariyaya valuere thiranjedukkunnathu valare pradhanamanu. Ithu ningalude business partnerkku share cheyyu.')

duo('qvd077', 'raising_round', 'A', 'classroom', 'വരുമാനം ഇല്ലാത്ത സ്റ്റാർട്ടപ്പിന്\nഎങ്ങനെ വാല്യുവേഷൻ ചെയ്യും?', [('A', 'wide', 'ആദർശേ, വരുമാനം തുടങ്ങാത്ത കമ്പനിക്ക് വാല്യുവേഷൻ കിട്ടുമോ?'), ('V', 'V', 'നിമ്മീ, അതെ, പ്രൊജക്ഷനും മാർക്കറ്റ് സാധ്യതയും വെച്ച് ചെയ്യാവുന്നതാണ്.'), ('A', 'A', 'ഭാവിയിലെ ലാഭസാധ്യത നോക്കിയാണ് റിപ്പോർട്ട് തയ്യാറാക്കുക.'), ('V', 'wide', 'ഇൻവെസ്റ്ററുമായി സംസാരിക്കാൻ ഈ കണക്ക് സഹായിക്കും.')],
 'ഐഡിയക്കും മൂല്യമുണ്ട്\nകണക്കുകൾ കൃത്യമെങ്കിൽ', topics.CTAS['val'][0], theme='new',
 cap_ml='വരുമാനം തുടങ്ങാത്ത സ്റ്റാർട്ടപ്പുകൾക്കും വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കാൻ സാധിക്കും. ഫ്യൂച്ചർ പ്രൊജക്ഷനുകൾ ഇതിനായി ഉപയോഗിക്കുന്നു. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even startups without revenue can get a valuation report. Future projections are used for this. Send this to a friend starting a new business.',
 cap_mg='Varumanam thudangatha startupukalkkum valuation report edukkan sadhikkum. Future projectionukal ithinayi upayogikkunnu. Puthiya business thudangunna suhruthinnu ithu ayachu kodukkoo.')

desk('qvk002', 'raising_round', 'A', 'ഇൻവെസ്റ്ററെ കാണും മുൻപ്\nവാല്യുവേഷൻ റിപ്പോർട്ട് വേണോ?', [('W', 'wide', 'സത്യം പറ, ഇൻവെസ്റ്റർ ചോദിക്കുമ്പോൾ കമ്പനിയുടെ വാല്യുവേഷൻ കാണിക്കേണ്ടി വരുമോ?'), ('K', 'react:shock', 'തീർച്ചയായും. ഫണ്ട് വാങ്ങുമ്പോൾ കമ്പനിയുടെ ശരിയായ മൂല്യം കാണിക്കണം.'), ('W', 'close', 'സെയിൽസ് ഒന്നും തുടങ്ങാത്ത കമ്പനിക്ക് എന്ത് മൂല്യം പറയാനാണ്?'), ('K', 'panel:idea', 'ബൈജു സെയിൽസ് ഇല്ലാത്ത സമയത്തും ഭാവി വരുമാന സാധ്യതകൾ വെച്ച് റിപ്പോർട്ട് ഉണ്ടാക്കി.'), ('K', 'panel:office', 'പ്രൊജക്ഷനും ബിസിനസ് മോഡലും ഉപയോഗിച്ചാണ് തുടക്കക്കാർ മൂല്യം തിട്ടപ്പെടുത്തുന്നത്.'), ('W', 'think:laptop', 'അപ്പോൾ പിച്ച് ഡെക്കിൽ ഈ കണക്ക് വേണം അല്ലേ?'), ('K', 'panel:docs', 'അതെ. CA നൽകുന്ന റിപ്പോർട്ട് ഇൻവെസ്റ്റർ ചർച്ചകൾക്ക് സഹായിക്കും.'), ('K', 'panel:certificate', 'എന്നാൽ ഷെയറുകൾ നൽകാൻ രജിസ്റ്റേർഡ് വാല്യുവറുടെ റിപ്പോർട്ട് നിയമപരമായി വേണം.'), ('W', 'gag:papers', 'ഈ ഒരു പേപ്പറിന് ഇത്ര വലിയ കാര്യമുണ്ടായിരുന്നോ!'), ('K', 'react:laugh', 'കൃത്യമായ വാല്യുവേഷൻ ഇൻവെസ്റ്റർമാർക്ക് വിശ്വാസം നൽകും.')],
 'ഇൻവെസ്റ്ററെ കാണും മുൻപ്\nവാല്യുവേഷൻ കൃത്യമാക്കൂ', topics.CTAS['val'][0], example='ബൈജു', theme='faq', opener='docs',
 cap_ml='കമ്പനിയിലേക്ക് പുതിയ നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് നിർബന്ധമാണ്. തുടക്കത്തിൽ വരുമാനം ഇല്ലെങ്കിലും ഭാവി സാധ്യതകൾ കണക്കാക്കി വാല്യുവേഷൻ തയ്യാറാക്കാം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ എഴുതൂ.',
 cap_en='Company valuation is mandatory when raising investments. For early startups with no revenue, projections and business models help determine value. What are your doubts about valuation?',
 cap_mg='Kampaniya valuation report nirdhandhamaanu investment vaangumpol. Doubt ullath choadhikku.')

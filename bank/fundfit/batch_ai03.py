# fundfit: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd033', 'profitable_shop', 'B', 'office', 'ലാഭമുള്ള കട\nഇൻവെസ്റ്റർക്ക് ഷെയർ\nകൊടുക്കണോ?', [('A', 'wide', 'രാഹുലേ, ഈ ബേക്കറി വലുതാക്കാൻ ഇൻവെസ്റ്ററെ കിട്ടി, 20% ഷെയർ വേണമെന്ന്.'), ('V', 'V', 'നേഹ, ഇപ്പോൾ ലാഭമുള്ള കടയല്ലേ, എന്തിനാണ് ലാഭത്തിന്റെ വിഹിതം എന്നും കൊടുക്കുന്നത്?'), ('A', 'A', 'വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ എടുത്താൽ പലിശ അടച്ചു തീർത്താൽ പോരേ?'), ('V', 'wide', 'ലോൺ തീരും വരെ മാത്രം ചെലവ്, ഇക്വിറ്റി എന്നാൽ എന്നും ലാഭത്തിന്റെ പങ്ക്.')],
 'ലാഭമുള്ള ബിസിനസിന്\nലോൺ ലാഭകരമാണ്', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് നിലവിൽ ലാഭത്തിലാണെങ്കിൽ ഇക്വിറ്റി കൊടുക്കുന്നത് ലാഭകരമാണോ എന്ന് ചിന്തിക്കുക. ഒരു തവണ ലോൺ എടുത്താൽ അത് പലിശയോടെ അടച്ചു തീർക്കാം. എന്നാൽ പങ്കാളിയെ ചേർത്താൽ ലാഭത്തിന്റെ പങ്ക് എന്നും നൽകേണ്ടി വരും.',
 cap_en='If your business is already profitable, consider if giving equity is the best move. A loan ends once repaid, but equity means sharing profits forever. Calculate the long-term cost before deciding.',
 cap_mg='Ningale business labhathilanel equity kodukkunnathinu munpu onnu chinthikku. Loan thirichu adachal athu theernnu, pakshe equity ennal eppozhum profit share cheyyanam.')

duo('ffd035', 'partnership_raise', 'B', 'rooftop', 'പാർട്ണർഷിപ്പിൽ\nഷെയർ കൊടുത്ത്\nപണം വാങ്ങാമോ?', [('A', 'wide', 'ശ്യാമേ, പാർട്ണർഷിപ്പ് ഫേമിൽ ഷെയർ കൊടുത്ത് ഫണ്ട് വാങ്ങാൻ പറ്റുമോ?'), ('V', 'V', 'ആര്യേ, ഇവിടെ ഷെയറുകൾ ഇല്ല, ഇൻവെസ്റ്റർ പാർട്ണറായി തന്നെ വരണം.'), ('A', 'A', 'അപ്പോൾ ബിസിനസിലെ ബാധ്യതകൾക്കും ആ പാർട്ണർ ഉത്തരവാദിയാകില്ലേ?'), ('V', 'wide', 'അതെ, ഒന്നുകിൽ പാർട്ണറാക്കണം അല്ലെങ്കിൽ LLP ആക്കി മാറ്റണം.')],
 'രജിസ്ട്രേഷൻ മാറ്റി\nഫണ്ട് വാങ്ങാം', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='പാർട്ണർഷിപ്പ് ഫേമിൽ കമ്പനികളിലെ പോലെ ഷെയറുകൾ കൈമാറാൻ കഴിയില്ല. ഇൻവെസ്റ്ററെ പാർട്ണറായി ചേർക്കുകയോ അല്ലെങ്കിൽ സ്ഥാപനം LLP ആക്കി മാറ്റുകയോ വേണം. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='You cannot issue shares in a partnership firm like a company. An investor must join as a partner or the firm must convert to an LLP or Private Limited. What are your doubts regarding this? Comment below.',
 cap_mg='Partnership firm-il shares kodukkan kazhiyilla. Investor partner aayi varanam allenkil LLP aayi mattanam. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('ffd036', 'returnee_expand', 'B', 'beach', 'തിരിച്ചു വന്ന പ്രവാസികൾക്ക്\nPMEGP ലോൺ\nഇപ്പോൾ കിട്ടുമോ?', [('A', 'wide', 'നിഖിലേ, ഗൾഫിൽ നിന്ന് വന്നു, കട വലുതാക്കാൻ PMEGP അപേക്ഷിക്കണം.'), ('V', 'V', 'ദിവ്യേ, ആ പോർട്ടലിൽ പുതിയ അപേക്ഷകൾ ഇപ്പോൾ എടുക്കുന്നില്ലല്ലോ.'), ('A', 'A', 'പുതിയ ഗൈഡ്ലൈൻ വരുന്നത് വരെ അത് നിർത്തി വെച്ചിരിക്കുകയാണ്.'), ('V', 'wide', 'അതുവരെ പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി ബാങ്കിൽ ചോദിക്കൂ.')],
 'പദ്ധതികൾ മാറി\nവരുന്നുണ്ട്', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='PMEGP 2.0 പോർട്ടലിൽ നിലവിൽ പുതിയ അപേക്ഷകൾ സ്വീകരിക്കുന്നത് നിർത്തി വെച്ചിരിക്കുകയാണ്. പുതിയ നിർദ്ദേശങ്ങൾ വന്ന ശേഷം മാത്രമേ ഇത് പുനരാരംഭിക്കൂ. അതുവരെ നിങ്ങളുടെ പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാം.',
 cap_en='New applications for PMEGP are currently paused on the portal as per recent updates. You can prepare your project report and check other options like Mudra or CGTMSE in the meantime.',
 cap_mg='PMEGP portalil puthiya apekshakal ippo sweekarikkunnilla. Puthiya nirdheshangal varunnath vare kaathirikkuka. Athuvare project report thayyaraki bankil anveshikkaam.')

duo('fft037', 'direct_import', 'A', 'classroom', '3 കാര്യം:\nനേരിട്ട് ഇംപോർട്ട്\nചെയ്യും മുൻപ്', [('A', 'wide', 'ആദർശേ, ചൈനയിൽ നിന്ന് നേരിട്ട് സ്റ്റോക്ക് എത്തിക്കാൻ തീരുമാനിച്ചു.'), ('V', 'V', 'നിമ്മീ, ആദ്യം തന്നെ IEC എടുത്തിട്ടുണ്ടോ എന്ന് നോക്കണം.'), ('A', 'A', 'പിന്നെ കസ്റ്റംസ് ഡ്യൂട്ടിയും പ്രോഡക്റ്റ് നിയമങ്ങളും നോക്കിയോ?'), ('V', 'wide', 'ഒറ്റ റിപ്പോർട്ടിൽ ബാങ്ക് ലോണിനും ഇത് ഉപയോഗിക്കാം.')],
 'രേഖകൾ ഉണ്ടെങ്കിൽ\nഇറക്കുമതി എളുപ്പം', topics.CTAS['fundfit'][1], theme='tip',
 cap_ml='നേരിട്ട് സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുന്നതിന് മുൻപ് IEC എടുക്കേണ്ടതുണ്ട്. കസ്റ്റംസ് നിയമങ്ങളും ഡ്യൂട്ടിയും കൃത്യമായി മനസ്സിലാക്കി മാത്രം മുന്നോട്ട് പോവുക. കൃത്യമായ പ്രോജക്ട് റിപ്പോർട്ട് ഇതിന് ആവശ്യമാണ്.',
 cap_en='Before importing directly, ensure you have an IEC. Understand customs duties and product rules clearly. A solid project report will help you with bank formalities too.',
 cap_mg='Direct import thudangum munpu IEC edukkanam. Customs dutyum rulesum krithyamayi manassilakkuka. Oru nalla project report undel bank loanum upayogikkam.')

duo('ffd039', 'profitable_shop', 'B', 'gym', 'ബിസിനസ് ലോണും\nഇൻവെസ്റ്ററും\nതമ്മിലുള്ള മാറ്റം', [('A', 'wide', 'ജസ്റ്റിനേ, പുതിയ ബ്രാഞ്ച് തുടങ്ങാൻ ഇൻവെസ്റ്ററെ നോക്കുകയാണ്.'), ('V', 'V', 'റിയാ, ബിസിനസ് ലാഭത്തിലാണെങ്കിൽ ലോൺ എടുത്താൽ പോരേ?'), ('A', 'A', 'ഇൻവെസ്റ്റർ വന്നാൽ എന്നും ലാഭം പങ്കിടണം, ലോൺ എന്നാൽ അങ്ങനെയല്ല.'), ('V', 'wide', 'പലിശ അടച്ചു തീർത്താൽ പിന്നെ ഫുൾ ലാഭവും നിങ്ങൾക്ക് തന്നെ.')],
 'ഈ വിവരം\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='ബിസിനസ് വിപുലീകരിക്കാൻ പണം കണ്ടെത്തുമ്പോൾ ഇൻവെസ്റ്ററെക്കാൾ ലോൺ ആണോ നല്ലതെന്ന് ചിന്തിക്കുക. ലാഭമുള്ള ബിസിനസാണെങ്കിൽ പലിശ അടച്ചു തീർക്കുന്നതാണ് ലാഭത്തിന്റെ പങ്ക് എന്നും കൊടുക്കുന്നതിനേക്കാൾ നല്ലത്. പുതിയ ഷോപ്പ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When expanding, consider if a loan is better than an investor. For a profitable business, paying interest is often cheaper than sharing profits forever. Send this to a friend planning to start a shop.',
 cap_mg='Business expand cheyyan loan aano investor aano nallathennu chinthikku. Labhamulla business aanel loan aanu nallath. Puthiya shop thudangan ulla friendinu ithu ayachu kodukku.')


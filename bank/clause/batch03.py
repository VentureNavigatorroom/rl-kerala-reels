# clause batch 03 (2 Dec, 00:17 slot): 3D reels on clauses not covered yet (liability cap, auto-renewal, arbitration seat, dispute steps, liquidation preference, tag-along, lease lock-in, royalty on gross). Facts only from topics.FACTS_CLAUSE. General information, not legal advice; no stamp duty or interest figures; never "court-proof".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CC, CR = topics.CTA_CLAUSE, topics.CTA_REDFLAG

duo('cld012', 'dev_contract', 'A', 'office', 'ചെറിയ ജോലി.\nപക്ഷേ ബാധ്യത\nപരിധിയില്ലാതെ', [
 ('V', 'V', 'ഹിമേ, ഒരു ചെറിയ ഡിസൈൻ ജോലിയുടെ കരാറിൽ എന്ത് നഷ്ടവും ഞാൻ നികത്തണം എന്ന്.'),
 ('A', 'A', 'ശരത്തേ, അതാണ് പരിധിയില്ലാത്ത ഇൻഡെംനിറ്റി. നഷ്ടപരിഹാരം നൽകാമെന്ന വാക്ക്, പക്ഷേ അതിരില്ലാതെ.'),
 ('V', 'V', 'എന്ത് ചെയ്യാം?'),
 ('A', 'A', 'ബാധ്യതയ്ക്ക് പരിധി ചോദിക്ക്, സാധാരണ കിട്ടിയ തുക വരെ. പരോക്ഷ നഷ്ടങ്ങൾ ഒഴിവാക്കാനും ചോദിക്ക്.'),
 ('V', 'wide', 'ചെറിയ ജോലി, ചെറിയ റിസ്ക്.'),
 ('A', 'wide', 'കരാറിലും അങ്ങനെ വേണം.')],
 'ചെറിയ ജോലി,\nചെറിയ റിസ്ക്', CC, theme='faq',
 cap_ml='ഇൻഡെംനിറ്റി എന്നാൽ നഷ്ടം നികത്താമെന്ന വാക്ക്. പരിധിയില്ലാത്ത ബാധ്യത ചെറിയ ബിസിനസിന് അപകടമാണ്: സാധാരണ കിട്ടിയ തുക വരെ പരിധി വെക്കാനും പരോക്ഷ നഷ്ടങ്ങൾ ഒഴിവാക്കാനും ചോദിക്കുക. പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ കരാറിൽ പരിധി ഉണ്ടോ?',
 cap_en="Indemnity is a promise to cover the other side's losses. Unlimited liability is dangerous for a small business: ask for a cap, usually up to the amount paid under the contract, and to exclude indirect losses. General information, not legal advice. Does your contract have a cap?",
 cap_mg='Indemnity ennaal nashtam nikatthaamenna vaakku. Paridhiyillaattha baadhyatha cheriya business-nu apakadamaanu: saadhaarana kittiya thuka vare paridhi vekkaanum paroksha nashtangal ozhivaakkaanum chodikkuka. Pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude karaaril paridhi undo?')

duo('cld013', 'about_to_sign', 'B', 'metro', 'സോഫ്റ്റ്‌വെയർ നിർത്താൻ\nമറന്നു. ഒരു വർഷം\nകൂടി പുതുക്കി', [
 ('A', 'wide', 'മനൂ, ബില്ലിംഗ് സോഫ്റ്റ്‌വെയർ നിർത്താൻ വിളിച്ചപ്പോൾ പറഞ്ഞു: ഓട്ടോമാറ്റിക്കായി ഒരു വർഷം കൂടി പുതുക്കി.'),
 ('V', 'V', 'സുനിതേ, ഓട്ടോ-റിന്യൂവൽ ക്ലോസ്. നിർത്താൻ 90 ദിവസം മുമ്പ് എഴുതി അറിയിക്കണം എന്ന് ഉണ്ടായിരുന്നോ?'),
 ('A', 'A', 'അതെ, ഞാൻ വായിച്ചില്ല.'),
 ('V', 'V', 'ഒപ്പിടുമ്പോൾ നോട്ടീസ് സമയം ചെറുതാക്കാൻ ചോദിക്ക്. പുതുക്കൽ തീയതി കലണ്ടറിൽ ഇട്.'),
 ('A', 'wide', 'കലണ്ടറിൽ ഒരു ഓർമ്മ.'),
 ('V', 'wide', 'ഒരു വർഷത്തെ ചെലവ് ലാഭം.')],
 'കലണ്ടറിൽ\nഒരു ഓർമ്മ', CR, theme='faq',
 cap_ml='ഓട്ടോ-റിന്യൂവൽ ക്ലോസുകളിൽ നീണ്ട നോട്ടീസ് സമയം ഉണ്ടാകാം; സമയത്ത് എഴുതി അറിയിച്ചില്ലെങ്കിൽ കരാർ വീണ്ടും പുതുക്കും. ഒപ്പിടുമ്പോൾ നോട്ടീസ് സമയം ചെറുതാക്കാൻ ചോദിക്കുക, തീയതി കലണ്ടറിൽ ഇടുക. നിങ്ങൾക്ക് ഇത് സംഭവിച്ചിട്ടുണ്ടോ?',
 cap_en="Auto-renewal clauses can have a long notice window; miss it and the contract renews again. Ask for a shorter notice period when signing and put the date in your calendar. Has this happened to you?",
 cap_mg='Auto-renewal clause-ukalil neenda notice samayam undaakaam; samayatthu ezhuthi ariyichillenkil karaar veendum puthukkum. Oppidumbol notice samayam cheruthaakkaan chodikkuka, theeyathi calendar-il iduka. Ningalkku ithu sambhavichittundo?')

duo('cld014', 'about_to_sign', 'A', 'library', 'കേസ് വന്നാൽ\nആർബിട്രേഷൻ\nഅങ്ങ് ദൂരെ', [
 ('V', 'V', 'ലിനീ, കോഴിക്കോട്ടെ എന്റെ ചെറിയ കമ്പനി. കരാറിൽ ആർബിട്രേഷൻ സ്ഥലം ദൂരെ ഒരു വലിയ നഗരം.'),
 ('A', 'A', 'അമലേ, ആർബിട്രേഷൻ എന്നാൽ കോടതിക്ക് പുറത്ത് ഒരു ആർബിട്രേറ്റർ തർക്കം തീർക്കുന്നത്. സ്ഥലം ദൂരെയെങ്കിൽ ഓരോ ഹിയറിങ്ങിനും യാത്ര.'),
 ('V', 'V', 'അപ്പോൾ ചെലവ് കൂടും.'),
 ('A', 'A', 'അടുത്തുള്ള സ്ഥലമോ ഓൺലൈൻ ഹിയറിങ്ങോ ചോദിക്ക്. ആദ്യം ചർച്ച, പിന്നെ മീഡിയേഷൻ എന്ന പടികളും എഴുതാം.'),
 ('V', 'wide', 'തർക്കം വരും മുമ്പ് വഴി എഴുതുക.'),
 ('A', 'wide', 'അതാണ് ബുദ്ധി.')],
 'തർക്കം വരും മുമ്പ്\nവഴി എഴുതുക', CC, theme='faq',
 cap_ml='ആർബിട്രേഷൻ (കോടതിക്ക് പുറത്തുള്ള തർക്ക പരിഹാരം) സ്ഥലം ദൂരെയാണെങ്കിൽ ചെറിയ ബിസിനസിന് ചെലവ് കൂടും. അടുത്തുള്ള സ്ഥലമോ ഓൺലൈൻ ഹിയറിങ്ങോ, ആദ്യം ചർച്ചയും മീഡിയേഷനും എന്ന പടികളും ചോദിക്കുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ കരാറിലെ സ്ഥലം എവിടെ?',
 cap_en="An arbitration seat in a far-away city makes any dispute costly for a small business. Ask for a nearby seat or online hearings, and for steps first: talks, then mediation. General information only. Where is the seat in your contract?",
 cap_mg='Arbitration (kodathikku puratthulla tharkka parihaaram) sthalam dooreyaanenkil cheriya business-nu chelavu koodum. Adutthulla sthalamo online hearing-o, aadyam charchayum mediation-um enna padikalum chodikkuka. Pothuvaaya vivaram maathram. Ningalude karaarile sthalam evide?')

duo('cld015', 'term_sheet', 'B', 'rooftop', '"1x\nലിക്വിഡേഷൻ\nപ്രിഫറൻസ്" എന്താ?', [
 ('A', 'wide', 'അഭിജിത്തേ, ടേം ഷീറ്റിൽ 1x നോൺ-പാർട്ടിസിപ്പേറ്റിംഗ് ലിക്വിഡേഷൻ പ്രിഫറൻസ് എന്ന്. എന്താ ഇത്?'),
 ('V', 'V', 'നസ്രീനേ, കമ്പനി വിൽക്കുമ്പോൾ ഇൻവെസ്റ്റർക്ക് ആദ്യം ഇട്ട പണം വരെ തിരികെ കിട്ടാനുള്ള അവകാശം.'),
 ('A', 'A', 'പാർട്ടിസിപ്പേറ്റിംഗ് ആണെങ്കിലോ?'),
 ('V', 'V', 'പണം തിരികെ എടുത്ത ശേഷം ബാക്കിയിലും പങ്ക്. ഫൗണ്ടർക്ക് 1x നോൺ-പാർട്ടിസിപ്പേറ്റിംഗ് ആണ് സാധാരണ നല്ലത്.'),
 ('A', 'wide', 'ഒരു വാക്ക്, വലിയ വ്യത്യാസം.'),
 ('V', 'wide', 'വായിച്ചിട്ട് ഒപ്പ്.')],
 'ഒരു വാക്ക്,\nവലിയ വ്യത്യാസം', CC, theme='faq',
 cap_ml='ലിക്വിഡേഷൻ പ്രിഫറൻസ് എന്നാൽ കമ്പനി വിൽക്കുമ്പോൾ ഇൻവെസ്റ്റർക്ക് ആദ്യം പണം തിരികെ കിട്ടാനുള്ള അവകാശം. 1x നോൺ-പാർട്ടിസിപ്പേറ്റിംഗ് പാർട്ടിസിപ്പേറ്റിംഗിനേക്കാൾ ഫൗണ്ടർമാർക്ക് സാധാരണ നല്ലതാണ്. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ ടേം ഷീറ്റിൽ ഏതാണ്?',
 cap_en='A liquidation preference lets investors get their money back first when the company is sold. 1x non-participating is usually founder-friendlier than participating. General information only. Which is in your term sheet?',
 cap_mg='Liquidation preference ennaal company vilkkumbol investor-kku aadyam panam thirike kittaanulla avakaasham. 1x non-participating participating-inekkaal founder-maarkku saadhaarana nallathaanu. Pothuvaaya vivaram maathram. Ningalude term sheet-il ethaanu?')

duo('cld016', 'term_sheet', 'A', 'classroom', 'വലിയ ഷെയർഹോൾഡർ\nവിറ്റു പോയി.\nചെറിയവർ കുടുങ്ങി', [
 ('V', 'V', 'ആൻസീ, എന്റെ സുഹൃത്തിന്റെ കമ്പനിയിൽ വലിയ ഷെയർഹോൾഡർ നല്ല തുകയ്ക്ക് വിറ്റു. ചെറിയ ഷെയർ ഉള്ളവർക്ക് ഒന്നുമില്ല.'),
 ('A', 'A', 'രാകേഷേ, ടാഗ്-അലോങ് ഉണ്ടായിരുന്നെങ്കിൽ അതേ നിബന്ധനയിൽ അവർക്കും കൂടെ വിൽക്കാമായിരുന്നു.'),
 ('V', 'V', 'ഡ്രാഗ്-അലോങ്ങിന്റെ എതിർവശം?'),
 ('A', 'A', 'അതെ. ഡ്രാഗ് വലിച്ചുകൊണ്ടുപോകുന്നു, ടാഗ് കൂടെ പോകാനുള്ള അവകാശം. ഷെയർഹോൾഡർ എഗ്രിമെന്റിൽ രണ്ടും നോക്ക്.'),
 ('V', 'wide', 'ഡ്രാഗ് വലിക്കും, ടാഗ് കൂട്ടും.'),
 ('A', 'wide', 'ഓർക്കാൻ എളുപ്പം.')],
 'ഡ്രാഗ് വലിക്കും,\nടാഗ് കൂട്ടും', CC, theme='faq',
 cap_ml='ടാഗ്-അലോങ് എന്നാൽ വലിയ ഷെയർഹോൾഡർ വിൽക്കുമ്പോൾ ചെറിയവർക്കും അതേ നിബന്ധനയിൽ കൂടെ വിൽക്കാനുള്ള അവകാശം. ഡ്രാഗ്-അലോങ് മറ്റുള്ളവരെ വിൽക്കാൻ നിർബന്ധിക്കുന്നു. ഷെയർഹോൾഡർ എഗ്രിമെന്റിൽ രണ്ടും പരിശോധിക്കുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ എഗ്രിമെന്റിൽ ടാഗ്-അലോങ് ഉണ്ടോ?',
 cap_en="Tag-along lets smaller holders sell on the same terms when a big shareholder sells. Drag-along forces others to sell. Check both in your shareholders' agreement. General information only. Does yours have tag-along?",
 cap_mg='Tag-along ennaal valiya shareholder vilkkumbol cheriyavarkkum athe nibandhanayil koode vilkkaanulla avakaasham. Drag-along mattullavare vilkkaan nirbandhikkunnu. Shareholder agreement-il randum parishodhikkuka. Pothuvaaya vivaram maathram. Ningalude agreement-il tag-along undo?')

duo('cld017', 'lease_franchise', 'B', 'beach', 'കട പൂട്ടി.\nഎന്നിട്ടും രണ്ട്\nവർഷത്തെ വാടക?', [
 ('A', 'wide', 'നവീനേ, ബീച്ചിനടുത്തുള്ള കഫേ നഷ്ടത്തിൽ പൂട്ടി. ഉടമ പറയുന്നു ബാക്കി രണ്ട് വർഷത്തെ വാടകയും വേണം.'),
 ('V', 'V', 'ഹസീനേ, ലീസിൽ ലോക്ക്-ഇൻ ഉണ്ടായിരുന്നോ? ആ കാലം തീരും മുമ്പ് ഒഴിഞ്ഞാൽ വാടക നൽകണം എന്ന നിബന്ധന.'),
 ('A', 'A', 'ഉണ്ടായിരുന്നു, അഞ്ച് വർഷം.'),
 ('V', 'V', 'ഒപ്പിടുമ്പോൾ ചെറിയ ലോക്ക്-ഇൻ, വാർഷിക വർദ്ധന, ഡെപ്പോസിറ്റ് തിരിച്ചു കിട്ടുന്ന വ്യവസ്ഥ ഇവ ചോദിക്കണം.'),
 ('A', 'wide', 'കട തുറക്കും മുമ്പ് പുറത്തുകടക്കാനുള്ള വഴി.'),
 ('V', 'wide', 'അതാണ് പാഠം.')],
 'തുറക്കും മുമ്പ്\nപുറത്തുകടക്കാനുള്ള വഴി', CR, theme='faq',
 cap_ml='ലീസിലെ ലോക്ക്-ഇൻ എന്നാൽ ആ കാലം തീരും മുമ്പ് ഒഴിഞ്ഞാലും വാടക നൽകണമെന്ന നിബന്ധന. ഒപ്പിടുമ്പോൾ ലോക്ക്-ഇൻ കാലം, വാർഷിക വാടക വർദ്ധന, ഡെപ്പോസിറ്റ് തിരിച്ചു കിട്ടുന്ന വ്യവസ്ഥ ഇവ വായിച്ച് ചർച്ച ചെയ്യുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ ലീസിൽ ലോക്ക്-ഇൻ എത്ര?',
 cap_en="A lease lock-in means rent stays payable for the rest of that period even if you leave early. When signing, read and negotiate the lock-in, the yearly escalation and the deposit refund terms. General information only. How long is your lock-in?",
 cap_mg='Lease-ile lock-in ennaal aa kaalam theerum mumbu ozhinjaalum vaadaka nalkanamenna nibandhana. Oppidumbol lock-in kaalam, vaarshika vaadaka varddhana, deposit thirichu kittunna vyavastha iva vaayichu charcha cheyyuka. Pothuvaaya vivaram maathram. Ningalude lease-il lock-in ethra?')

duo('cld018', 'lease_franchise', 'A', 'gym', 'റോയൽറ്റി ലാഭത്തിലല്ല,\nമൊത്തം\nവിൽപനയിൽ!', [
 ('V', 'V', 'ആശേ, ജിം ഫ്രാഞ്ചൈസി എടുത്തു. നഷ്ടമുള്ള മാസവും റോയൽറ്റി കൊടുക്കണം.'),
 ('A', 'A', 'ടിറ്റോ, റോയൽറ്റി ഗ്രോസ് സെയിൽസിൽ ആയിരിക്കും. ചെലവ് കുറയ്ക്കും മുമ്പുള്ള മൊത്തം വിൽപനയിൽ.'),
 ('V', 'V', 'അപ്പോൾ ലാഭമില്ലെങ്കിലും പോകും.'),
 ('A', 'A', 'അതെ. ഒപ്പിടും മുമ്പ് നിന്റെ മാർജിനിൽ നിന്ന് അത് കുറച്ചാൽ ബാക്കി എത്ര എന്ന് കണക്കാക്ക്. ഏരിയ സംരക്ഷണവും ചോദിക്ക്.'),
 ('V', 'wide', 'വിൽപനയല്ല, ബാക്കിയാണ് ലാഭം.'),
 ('A', 'wide', 'കണക്ക് ആദ്യം.')],
 'വിൽപനയല്ല,\nബാക്കിയാണ് ലാഭം', CR, theme='faq',
 cap_ml='പല ഫ്രാഞ്ചൈസി കരാറുകളിലും റോയൽറ്റി ഗ്രോസ് സെയിൽസിൽ (ചെലവ് കുറയ്ക്കും മുമ്പുള്ള മൊത്തം വിൽപന) ആണ്; നഷ്ടമുള്ള മാസവും അത് നൽകണം. ഒപ്പിടും മുമ്പ് മാർജിനിൽ നിന്ന് കുറച്ച് കണക്കാക്കുക, ഏരിയ സംരക്ഷണം ചോദിക്കുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങൾ ഫ്രാഞ്ചൈസി ആലോചിക്കുന്നുണ്ടോ?',
 cap_en="Many franchise agreements charge royalty on gross sales, before costs, so you pay it even in a loss-making month. Work it out against your margin before signing and ask for territory protection. General information only. Are you considering a franchise?",
 cap_mg='Pala franchise karaarukalilum royalty gross sales-il (chelavu kuraykkum mumbulla mottham vilpana) aanu; nashtamulla maasavum athu nalkanam. Oppidum mumbu margin-il ninnu kurachu kanakkaakkuka, area samrakshanam chodikkuka. Pothuvaaya vivaram maathram. Ningal franchise aalochikkunnundo?')

duo('cld019', 'about_to_sign', 'B', 'home', 'ആധാർ ഇ-സൈൻ\nചെയ്ത കരാർ\nസാധുവാണോ?', [
 ('A', 'wide', 'പ്രവീണേ, ക്ലയന്റ് ആധാർ ഇ-സൈൻ വഴി കരാർ ഒപ്പിട്ടു. പേപ്പറിൽ വേണ്ടേ?'),
 ('V', 'V', 'ഷഹനേ, ഐ.ടി ആക്ട് പ്രകാരം ഇലക്ട്രോണിക് കരാറും ആധാർ ഇ-സൈനും സാധുവാണ്. ചില ഒഴിവുകൾ മാത്രം.'),
 ('A', 'A', 'ഏതൊക്കെ?'),
 ('V', 'V', 'വിൽപത്രം, സ്ഥലം വിൽപന പോലുള്ളവ. സ്റ്റാമ്പിംഗ് വേണ്ടിടത്ത് കേരളത്തിൽ ഇ-സ്റ്റാമ്പിംഗ് ഉണ്ട്.'),
 ('A', 'wide', 'ഡിജിറ്റൽ ഒപ്പ്, യഥാർത്ഥ ഒപ്പ്.'),
 ('V', 'wide', 'സ്റ്റാമ്പ് മറക്കരുത്.')],
 'ഡിജിറ്റൽ ഒപ്പ്,\nയഥാർത്ഥ ഒപ്പ്', CC, theme='faq',
 cap_ml='ഐ.ടി ആക്ട് പ്രകാരം ഇലക്ട്രോണിക് കരാറുകളും ആധാർ ഇ-സൈനും സാധുവാണ്; വിൽപത്രം, സ്ഥലം വിൽപന പോലുള്ള ഒഴിവുകളുണ്ട്. സ്റ്റാമ്പ് ഡ്യൂട്ടി വേണ്ട കരാറുകൾക്ക് കേരളത്തിൽ ഇ-സ്റ്റാമ്പിംഗ് ഉപയോഗിക്കാം. പൊതുവായ വിവരം മാത്രം. നിങ്ങൾ ഇ-സൈൻ ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en="Under the IT Act, electronic contracts and Aadhaar eSign are valid, with exceptions such as wills and property sales. Where stamp duty applies, Kerala offers e-stamping. General information only. Do you use eSign?",
 cap_mg='IT Act prakaaram electronic karaarukalum Aadhaar e-sign-um saadhuvaanu; vilpathram, sthalam vilpana polulla ozhivukalundu. Stamp duty venda karaarukalkku Keralathil e-stamping upayogikkaam. Pothuvaaya vivaram maathram. Ningal e-sign upayogikkaarundo?')

# dr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd089', 'raising_first', 'A', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ച\nഡാറ്റ റൂം ലിങ്ക്\nകയ്യിലുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിക്കുന്നു, നമ്മുടെ പക്കൽ ആകെ ഒരു പിച്ച് ഡെക്ക് മാത്രമേ ഉള്ളൂ.'), ('V', 'V', 'നേഹ, ഡാറ്റ റൂം എന്നാൽ ഈ ഡെക്ക് തന്നെയല്ലേ, അതോ വേറെ എന്തെങ്കിലും ഉണ്ടോ?'), ('A', 'A', 'അല്ല, സർട്ടിഫിക്കറ്റുകൾ, കരാറുകൾ, കണക്കുകൾ ഒക്കെ അടുക്കി വെച്ച ഒരു ഫോൾഡർ ആണത്.'), ('V', 'wide', 'രേഖകൾ കൃത്യമാണെങ്കിൽ മാത്രമേ അവർ പണം മുടക്കാൻ തയ്യാറാവൂ.')],
 'രേഖകൾ ഒരുക്കാം\nവിശ്വാസം നേടാം', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാർക്ക് ബിസിനസിനെ കുറിച്ച് ആഴത്തിൽ പഠിക്കാൻ ഡാറ്റ റൂം അത്യാവശ്യമാണ്. ഇതിൽ നിങ്ങളുടെ എല്ലാ പ്രധാന രേഖകളും സുരക്ഷിതമായി അടുക്കി വെക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Investors need a data room to study your business in depth. You must organize all your key documents securely in one place. What is your doubt about this? Comment below, we will make reels for good questions.',
 cap_mg='Investor-markku businessine kurichu aazhathil padikkaan data room athyavashyam aanu. Ithil ningalude ella pradhana rekhakalum nannayi adukki vekkanam. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('drd090', 'investor_asked', 'A', 'metro', 'ഇൻവെസ്റ്റർ കാണും മുമ്പ്\nഈ 5 കാര്യങ്ങൾ\nശ്രദ്ധിക്കൂ', [('A', 'wide', 'കിരണേ, ഡാറ്റ റൂം ലിങ്ക് അയച്ചു, പക്ഷേ ഇൻവെസ്റ്റർക്ക് ചില പന്തികേടുകൾ തോന്നുന്നുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, പെൻഡിംഗ് ആയ ROC ഫയലിംഗും ഒപ്പിടാത്ത കരാറുകളും അവർക്ക് റെഡ് ഫ്ലാഗ് ആണ്.'), ('A', 'A', 'അപ്പോ ഇൻവെസ്റ്റർക്ക് അയക്കുന്നതിന് മുമ്പ് ഇതെല്ലാം ക്ലിയർ ചെയ്യേണ്ടേ?'), ('V', 'wide', 'അതെ, എല്ലാം അടുക്കും ചിട്ടയും ഉണ്ടെങ്കിൽ മാത്രമേ ഫണ്ടിംഗ് നടപടികൾ വേഗത്തിലാവൂ.')],
 'റെഡ് ഫ്ലാഗുകൾ\nഒഴിവാക്കൂ', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ഡാറ്റ റൂം അയക്കുന്നതിന് മുൻപ് എല്ലാ രേഖകളും നിയമപരമായി കൃത്യമാണെന്ന് ഉറപ്പുവരുത്തുക. ചെറിയ തെറ്റുകൾ പോലും വലിയ നിക്ഷേപങ്ങൾ മുടങ്ങാൻ കാരണമായേക്കാം. നിങ്ങളുടെ അനുഭവം എന്താണ്?',
 cap_en='Ensure all documents are legally correct before sending the data room. Even small mistakes can lead to major investment failures. What is your experience?',
 cap_mg='Data room ayakkunnathinu munpu ella rekhakalum niyamaparamayi krithyam aanennu urappu varuthuka. Cheriya thettukal polum valla nikshepangal mudangan kaaranamayaikkam. Ningalude anubhavam enthaanu?')

duo('drd091', 'loan_dd', 'B', 'home', 'ബാങ്ക് ലോണിനും\nഇപ്പോൾ ഡാറ്റ റൂം\nവേണമോ?', [('A', 'wide', 'അരുണേ, ബാങ്കിൽ ലോണിന് ചോദിച്ചപ്പോൾ അവർ രേഖകൾ എല്ലാം ഒരു ഫോൾഡറിൽ ആക്കി തരാൻ പറഞ്ഞു.'), ('V', 'V', 'സ്നേഹേ, വലിയ ലോണുകൾക്കും NBFC ഫണ്ടിംഗിനും ഡാറ്റ റൂം ഇപ്പോൾ നിർബന്ധമാണ്.'), ('A', 'A', 'അതിൽ ഇൻകോർപ്പറേഷൻ രേഖകളും കണക്കുകളും പ്രൊജക്ഷൻസും എല്ലാം ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'ബാങ്കിന് ബിസിനസിനെ കുറിച്ച് കൃത്യമായ ചിത്രം കിട്ടാൻ ഇത് സഹായിക്കും.')],
 'ബാങ്ക് ലോണിന്\nറെഡിയാകാം', topics.CTAS['dr'][0], theme='new',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും വലിയ ഫണ്ടിംഗുകൾക്കും ഇപ്പോൾ ഡിജിറ്റൽ ഡാറ്റ റൂം ആവശ്യമായി വരുന്നു. നിങ്ങളുടെ രേഖകൾ ഡിജിറ്റലായി സൂക്ഷിക്കുന്നത് നടപടികൾ എളുപ്പമാക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Digital data rooms are now required for bank loans and large funding. Storing your documents digitally will make the process easier. Do you want to know more about this?',
 cap_mg='Bank loanukalkkum valiya fundingukalkkum ippo digital data room aavashyamayi varunnu. Ningalude rekhakal digitally sookshikkunnathu nadapadikal eluppamaakkum.')

duo('drd092', 'selling_business', 'A', 'beach', 'ബിസിനസ് വിൽക്കാൻ\nആലോചനയുണ്ടോ?\nഇതറിയുക', [('A', 'wide', 'നിഖിലേ, എന്റെ ബിസിനസ് വാങ്ങാൻ ഒരാൾ വന്നിട്ടുണ്ട്, ഞാൻ എന്തൊക്കെ രേഖകൾ കാണിക്കണം?'), ('V', 'V', 'ദിവ്യേ, നിങ്ങളുടെ ടാക്സ് റെക്കോർഡുകളും കസ്റ്റമർ കരാറുകളും എല്ലാം ഒരു ഡാറ്റ റൂമിൽ ഒരുക്കണം.'), ('A', 'A', 'അവർക്ക് ബിസിനസിന്റെ ലാഭവും റിസ്കും മനസ്സിലാക്കാൻ ഇത് ആവശ്യമാണ്.'), ('V', 'wide', 'വാങ്ങുന്ന ആൾക്ക് വിശ്വാസം വരാൻ രേഖകളുടെ കൃത്യത പ്രധാനമാണ്.')],
 'ബിസിനസ് വിൽക്കാൻ\nരേഖകൾ വേണം', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ബിസിനസ് വിൽക്കുമ്പോഴോ പാർട്ണറെ ചേർക്കുമ്പോഴോ ഡാറ്റ റൂം വളരെ പ്രധാനമാണ്. ഇത് സുതാര്യത ഉറപ്പാക്കുന്നു. ഈ വീഡിയോ ബിസിനസ് വിൽക്കാൻ ആഗ്രഹിക്കുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='A data room is very important when selling a business or adding a partner. It ensures transparency. Send this video to that friend who wants to sell their business.',
 cap_mg='Business vilkkumpozho partnere cherkkumpozho data room valare pradhana aanu. Ithu sutharyatha urappaakkunnu. Ee video business vilkkan aagrahikkunna aa suhruthinu ayachu kodukkoo.')

duo('drd093', 'unregistered_dr', 'A', 'classroom', 'രജിസ്റ്റർ ചെയ്യാത്ത\nബിസിനസിന് ഡാറ്റ റൂം\nഉണ്ടാക്കാമോ?', [('A', 'wide', 'ആദർശേ, ഞാൻ ബിസിനസ് രജിസ്റ്റർ ചെയ്തിട്ടില്ല, ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിച്ചാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നിമ്മീ, രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ ഡാറ്റ റൂമിൽ പ്രധാന രേഖയായ സർട്ടിഫിക്കറ്റ് ഓഫ് ഇൻകോർപ്പറേഷൻ ഉണ്ടാവില്ല.'), ('A', 'A', 'അപ്പോ ആദ്യം കമ്പനി രജിസ്റ്റർ ചെയ്തിട്ട് വേണം ഡാറ്റ റൂം തയ്യാറാക്കാൻ അല്ലേ?'), ('V', 'wide', 'അതെ, രജിസ്ട്രേഷനും ടാക്സ് ഫയലിംഗും കഴിഞ്ഞാൽ മാത്രമേ ഡാറ്റ റൂം പൂർണ്ണമാകൂ.')],
 'ആദ്യം രജിസ്ട്രേഷൻ\nപിന്നെ ഡാറ്റ റൂം', topics.CTAS['dr'][0], theme='faq',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ ഇല്ലാതെ ഡാറ്റ റൂം അപൂർണ്ണമാണ്. നിക്ഷേപം സ്വീകരിക്കാൻ ആഗ്രഹിക്കുന്നവർ ആദ്യം നിയമപരമായ എല്ലാ രജിസ്ട്രേഷനുകളും പൂർത്തിയാക്കണം. നിങ്ങൾക്ക് എന്ത് സംശയമാണ്?',
 cap_en='A data room is incomplete without company registration. Those who want to accept investment must first complete all legal registrations. What doubt do you have?',
 cap_mg='Company registration illathe data room apoornnam aanu. Nikshepam sweekarikkan aagrahikkunnavar aadyam niyamaparamaya ella registrationukalum poorthiyaakkanam.')

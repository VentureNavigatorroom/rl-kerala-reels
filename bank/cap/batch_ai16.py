# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd186', 'messy_shares', 'B', 'library', 'ആർക്കൊക്കെ എത്ര ഷെയർ എന്ന് കൃത്യമായി\nഅറിയാമോ?', [('A', 'wide', 'അനൂപേ, ആദ്യം കൂടെ നിന്നവർക്ക് വാക്കാൽ ഓഹരി നൽകിയോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് പിന്നീട് വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകും.'), ('A', 'A', 'എല്ലാ വാഗ്ദാനങ്ങളും കൃത്യമായ രേഖകളിൽ വരുത്തണം.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള അംഗീകാരങ്ങൾ നിർബന്ധമാണ്.')],
 'വാക്കുകൾ അല്ല\nരേഖകളാണ് പ്രധാനം', topics.CTAS['cap'][0], theme='faq',
 cap_ml='തുടക്കത്തിൽ നൽകിയ വാഗ്ദാനങ്ങൾ രേഖകളിൽ ഇല്ലെങ്കിൽ പിന്നീട് ബുദ്ധിമുട്ടാകും. എല്ലാ വിവരങ്ങളും കൃത്യമായി എഴുതി സൂക്ഷിക്കുക. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Verbal promises of shares without written records cause serious issues later. Keep everything documented properly. What do you think?',
 cap_mg='Thudakkathil nalkiya vagdanamgal rekhakalil illengil pinnedu buddimuttakum. Ella vivarangalum krichyamai ezhuthi sookshikkuka.')

duo('ctd187', 'share_transfer', 'A', 'rooftop', 'ഷെയർ കൈമാറ്റം ചെയ്ത ശേഷം ഫോം നൽകിയോ?', [('A', 'wide', 'ശ്യാമേ, ഓഹരികൾ കൈമാറിയ ഉടൻ നടപടികൾ പൂർത്തിയാക്കണം.'), ('V', 'V', 'ആര്യേ, ആർസി ഓഫീസിൽ വിവരങ്ങൾ നൽകാൻ മറക്കരുത്.'), ('A', 'A', 'അലോട്മെന്റ് റിട്ടേൺ കൃത്യസമയത്ത് ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ പിന്നീട് വലിയ തടസ്സങ്ങൾ വരും.')],
 'കൃത്യമായ ഫയലിംഗ്\nസുരക്ഷിതമായ ബിസിനസ്', topics.CTAS['cap'][1], theme='new',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ കൃത്യമായ ഫോമുകൾ ഫയൽ ചെയ്യാൻ മറക്കരുത്. നിയമപരമായ നടപടികൾ പാലിക്കുന്നത് കമ്പനിക്ക് സുരക്ഷിതമാണ്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Do not forget to file forms after a share transfer. Following legal procedures keeps the company safe. Share this with someone who needs it.',
 cap_mg='Share kaimattam cheyyumbol krichyamaaya formukal file cheyyan marakkaruth. Niyamaparamaaya nadapatikal palikkunathu companykku surakshithamanu.')

duo('ctd189', 'founder_split', 'B', 'home', 'ഓരോ പുതിയ റൗണ്ടിലും ഓഹരി\nകുറയുന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, പുതിയ നിക്ഷേപകർ വരുമ്പോൾ ഓഹരികളുടെ ശതമാനം മാറും.'), ('V', 'V', 'സ്നേഹേ, ഇത് നിലവിലുള്ള ഉടമകളുടെ ഓഹരികളെ ബാധിക്കും.'), ('A', 'A', 'ഡൈല്യൂഷൻ എന്താണെന്ന് കൃത്യമായി മനസ്സിലാക്കണം.'), ('V', 'wide', 'കണക്കുകൾ ഒരിക്കലും തെറ്റാൻ പാടില്ല.')],
 'കൃത്യമായ കണക്ക്\nവ്യക്തമായ ഭാവി', topics.CTAS['cap'][1], theme='crm',
 cap_ml='നിക്ഷേപങ്ങൾ വരുമ്പോൾ നിലവിലുള്ള ഓഹരികളുടെ ശതമാനം കുറയുന്നത് സ്വാഭാവികമാണ്. എന്നാൽ കണക്കുകൾ വ്യക്തമായി സൂക്ഷിക്കണം. ഈ വിവരം ആർക്കാണ് ആവശ്യമായിട്ടുള്ളത്?',
 cap_en='Percentage dilution happens when new rounds bring in investments. Keep your numbers clear and updated. Send this to someone who needs to know.',
 cap_mg='Nkshepangal varumbol nilavilulla oharikalude sathamanam kurayunnuathu swabahavikaanu. Ennal kanakkal vyaktamayi sookshikkuka.')

desk('ctk005', 'share_transfer', 'A', 'ഷെയർ കൈമാറ്റം\nരേഖകളിൽ ഇല്ലെങ്കിൽ?', [('W', 'wide', 'സത്യം പറ, അനു ഷെയർ കൈമാറ്റം രേഖകളിൽ വന്നില്ലെങ്കിൽ പണി കിട്ടുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ക്യാപ് ടേബിൾ രേഖകളുമായി ഒത്തുപോയില്ലെങ്കിൽ കുഴപ്പമാകും.'), ('W', 'close', 'കമ്പനി രേഖകൾ നോക്കുമ്പോൾ എന്താണ് നോക്കേണ്ടത്?'), ('K', 'panel:docs', 'അനു രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് കൃത്യമായി അപ്ഡേറ്റ് ചെയ്തു സൂക്ഷിക്കണം.'), ('K', 'panel:notice', 'ഓരോ ഷെയർ മാറ്റവും ROC ഫയലിംഗിലും കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('W', 'think:laptop', 'ഫയലിംഗ് തെറ്റിയാൽ പ്രശ്നം വരുമോ?'), ('K', 'panel:warning', 'നിക്ഷേപകർ ഡ്യൂ ഡിലിജൻസ് നടത്തുമ്പോൾ ഈ വിവരങ്ങൾ പരിശോധിക്കും.'), ('K', 'panel:cross', 'രേഖകളിലെ പൊരുത്തക്കേടുകൾ വലിയൊരു തടസ്സമായി മാറിയേക്കാം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടുമല്ലോ!'), ('K', 'react:laugh', 'എല്ലാം കൃത്യമായി രേഖപ്പെടുത്തി വെച്ചാൽ ടെൻഷൻ ഒഴിവാക്കാം.'), ('W', 'close', 'ഇനി രേഖകൾ എല്ലാം ഒന്നുകൂടി പരിശോധിക്കണം.')],
 'ഷെയർ കൈമാറ്റം\nശ്രദ്ധിക്കൂ', topics.CTAS['cap'][0], example='അനു', theme='faq', opener='docs',
 cap_ml='കമ്പനിയിലെ ഷെയർ കൈമാറ്റങ്ങൾ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിലും ROC ഫയലിംഗിലും കൃത്യമായി രേഖപ്പെടുത്തണം. നിക്ഷേപകർ പരിശോധിക്കുമ്പോൾ രേഖകളിലെ പൊരുത്തക്കേടുകൾ വലിയ പ്രശ്നമാകും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Share transfers must be properly updated in company records and ROC filings to avoid due diligence issues.',
 cap_mg='share_transfer')


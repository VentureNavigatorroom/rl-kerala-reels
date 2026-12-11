# cap: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd124', 'messy_shares', 'B', 'library', 'വാക്കുകൊണ്ട് ഷെയർ\nനൽകിയാൽ അത്\nകണക്കിൽ വരുമോ?', [('A', 'wide', 'അനൂപേ, ആദ്യകാലത്ത് സഹായിച്ചവർക്ക് കുറച്ച് ഷെയർ വാക്ക് കൊടുത്തിരുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് ബോർഡ് മീറ്റിംഗിൽ പാസാക്കി എഴുതി വെച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ല, വെറുതെ ഒരു ഉറപ്പ് കൊടുത്തതാണ്.'), ('V', 'wide', 'എങ്കിൽ അത് നിയമപരമായി നിലനിൽക്കില്ല, കൃത്യമായി രേഖപ്പെടുത്തണം.')],
 'ഷെയർ വാഗ്ദാനങ്ങൾ\nഎഴുതി അംഗീകരിക്കുക', topics.CTAS['cap'][1], theme='faq',
 cap_ml='തുടക്കത്തിൽ സഹായിക്കുന്നവർക്ക് ഷെയർ നൽകാമെന്ന് വാക്ക് കൊടുക്കാറുണ്ടോ? ഇത്തരം വാഗ്ദാനങ്ങൾ ബോർഡ് അംഗീകാരത്തോടെ കൃത്യമായി രേഖപ്പെടുത്തിയില്ലെങ്കിൽ പിന്നീട് വലിയ തർക്കങ്ങൾക്ക് കാരണമാകും. നിങ്ങളുടെ കമ്പനിയിൽ ഇങ്ങനെ ആർക്കെങ്കിലും വാക്ക് നൽകിയിട്ടുണ്ടോ?',
 cap_en='Giving verbal promises of shares to early helpers? Without proper board approval and written records, these promises hold no legal value and can lead to future disputes. Is every share promise in your company documented?',
 cap_mg='Thudakkathil sahayikkunnavarkku share nalkamennu vaakku kodukkarundo? Board approval illatha vaakku parayunnathil karyamilla. Ellam krithyamayi ezhuthy vekkuka. Ningalude companyil ingane arengilum undo?')

duo('ctd125', 'share_transfer', 'B', 'metro', 'ഷെയർ കൈമാറിയാൽ\nകമ്പനിയിൽ മാത്രം\nപറഞ്ഞാൽ മതിയോ?', [('A', 'wide', 'കിരണേ, ഞാൻ എന്റെ പകുതി ഷെയർ പാർട്ണർക്ക് കൈമാറി.'), ('V', 'V', 'അഞ്ജലീ, കമ്പനിയുടെ രജിസ്റ്ററിൽ മാറ്റം വരുത്തി ROC വഴി അറിയിച്ചോ?'), ('A', 'A', 'അതൊക്കെ വേണോ? ഞങ്ങൾ തമ്മിൽ പേപ്പറിൽ എഴുതിയിട്ടുണ്ട്.'), ('V', 'wide', 'ഷെയർ ട്രാൻസ്ഫർ സർക്കാരിനെ അറിയിച്ചില്ലെങ്കിൽ അത് ഔദ്യോഗികമാകില്ല.')],
 'ഷെയർ മാറ്റങ്ങൾ\nROC വഴി അറിയിക്കുക', topics.CTAS['cap'][0], theme='crm',
 cap_ml='ഷെയറുകൾ കൈമാറുമ്പോൾ കമ്പനിയുടെ ആഭ്യന്തര രജിസ്റ്ററിൽ മാറ്റം വരുത്തുകയും ROC വഴി അറിയിക്കുകയും വേണം. വെറും വെള്ളക്കടലാസിലെ കരാർ കൊണ്ട് മാത്രം ഷെയർ കൈമാറ്റം പൂർത്തിയാകില്ല. നിങ്ങളുടെ കമ്പനിയിലെ ഷെയർ മാറ്റങ്ങൾ അറിയിച്ചിട്ടുണ്ടോ?',
 cap_en="Transferring shares isn't official until it's updated in the company register and filed with the ROC. A simple agreement between parties is not enough for legal compliance. Have you filed your share transfers properly?",
 cap_mg='Shares kaimarumbol company registerilum ROC recordsilum matam varuthanam. Verum oru agreement kond mathram karyamilla. Ningalude share transfer krithyamayi report cheythitto?')

duo('ctt129', 'demat_due', 'A', 'gym', '3 കാര്യം:\nക്യാപ് ടേബിൾ\nകൃത്യമാക്കാൻ ഇതാ!', [('A', 'wide', 'ജസ്റ്റിനേ, നമ്മുടെ ഷെയർ ഹോൾഡിംഗ് കണക്കുകൾ എവിടെയാണ് സൂക്ഷിക്കേണ്ടത്?'), ('V', 'V', 'റിയാ, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്, ഡീമാറ്റ്, പിന്നെ ഒരു ക്യാപ് ടേബിൾ.'), ('A', 'A', 'ഇവ മൂന്നും എപ്പോഴും ഒരേ കണക്കായിരിക്കണം അല്ലേ?'), ('V', 'wide', 'അതെ, ഇൻവെസ്റ്റർമാർ ആദ്യം നോക്കുന്നത് ഈ പൊരുത്തമാണ്.')],
 'രേഖകൾ എപ്പോഴും\nഒത്തുനോക്കി വെക്കുക', topics.CTAS['cap'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ കമ്പനിയുടെ ഷെയർ കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക: അപ്ഡേറ്റ് ചെയ്ത ക്യാപ് ടേബിൾ, കൃത്യമായ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്, പിന്നെ ആവശ്യമെങ്കിൽ ഡീമാറ്റ് റെക്കോർഡുകൾ. നിങ്ങളുടെ കമ്പനിയിൽ ഈ മൂന്നും ഒത്തുനോക്കാറുണ്ടോ?',
 cap_en='To keep your share records clean, maintain an updated cap table, an accurate register of members, and demat records where applicable. Investors always check if these three match. Do you reconcile your share records?',
 cap_mg='Company share records krithyamakkan cap table, register of members, pinne demat records ennivayellam match ayirikkanam. Investment roundinu munpu ithu check cheyyarundo?')

toon('ctx12', 'messy_shares', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മാവൻ', 'C': 'ഷഹീൻ'}, 'എക്സൽ ഷീറ്റിലെ കണക്കാണോ\nകമ്പനിയുടെ യഥാർത്ഥ രേഖ?', [('A', 'അമ്മാവൻ, എക്സൽ ഷീറ്റിൽ ഞാൻ കണക്ക് കൃത്യമായി എഴുതിയിട്ടുണ്ട്.'), ('B', 'ഫാത്തിമേ, എക്സൽ ഷീറ്റ് മാത്രമാണ് രേഖ എന്ന് കരുതരുത്.'), ('A', 'പിന്നെ ഏതാണ് കമ്പനിയുടെ ഒഫിഷ്യൽ രേഖയായി കണക്കാക്കുന്നത്?'), ('B', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഷെയർ സർട്ടിഫിക്കറ്റും ഒത്തുനോക്കണം.')],
 {'title': 'ഷെയർ രേഖകൾ', 'rows': [('എക്സൽ', 'വ്യക്തിഗത കണക്ക്'), ('രജിസ്റ്റർ', 'മെമ്പേഴ്സ് ലിസ്റ്റ്'), ('സർട്ടിഫിക്കറ്റ്', 'ഉടമസ്ഥത രേഖ')], 'total': ('ആകെ', 'രേഖകൾ ഒത്തുനോക്കുക')},
 ['എക്സൽ ഷീറ്റ് മാത്രം രേഖയായി കാണരുത്.', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് കൃത്യമായി സൂക്ഷിക്കുക.'],
 'രേഖകൾ തമ്മിൽ പൊരുത്തപ്പെടണം,\nഎങ്കിൽ മാത്രമേ കൃത്യത ഉണ്ടാവൂ.', topics.CTAS['cap'][0], mentor='B', series='ഫാത്തിമയുടെ ഷെയർ കണക്ക്', ep=12, next='അടുത്ത അറിവുകളുമായി വീണ്ടും വരാം.', scene='office', theme='faq',
 cap_ml='ഫാത്തിമയുടെ ഷെയർ കണക്ക്, എപ്പിസോഡ് 12: എക്സൽ ഷീറ്റ് മാത്രം കമ്പനിയുടെ രേഖയായി കണക്കാക്കാൻ കഴിയില്ല. രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഷെയർ സർട്ടിഫിക്കറ്റും തമ്മിൽ പൊരുത്തമുണ്ടായിരിക്കണം. നിങ്ങളുടെ കമ്പനി രേഖകൾ കൃത്യമാണോ? CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Fatimayude Share Kanakku, episode 12: Excel sheet is not the only company record. Register of members and share certificates must match. Are your company records accurate? Comment CAPTABLE.',
 cap_mg='Fatimayude Share Kanakku, episode 12: Excel sheet mathram company de rekha alla. Register of members um share certificates um match cheyyanam. Ningalude company rekhas accurate ano? Comment CAPTABLE.')

# cap: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd140', 'pre_round', 'B', 'office', 'ഇൻവെസ്റ്റർ വരുന്നോ?\nക്യാപ് ടേബിൾ മാത്രം പോരാ!', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ വരുന്നുണ്ട്, നമ്മുടെ എക്സൽ ഷീറ്റ് റെഡിയല്ലേ?'), ('V', 'V', 'നേഹ, എക്സൽ മാത്രം പോരാ, അത് കമ്പനി റെക്കോർഡുമായി ഒത്തുനോക്കണം.'), ('A', 'A', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ROC ഫയലിംഗും മാച്ച് ആയാലേ അവർ പണം തരൂ.'), ('V', 'wide', 'കണക്കിലെ ചെറിയ മാറ്റം പോലും വലിയ പണിയാകും.')],
 'രേഖകൾ കൃത്യമാക്കൂ\nനിക്ഷേപം ഉറപ്പാക്കൂ', topics.CTAS['cap'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ക്യാപ് ടേബിൾ എക്സലിൽ മാത്രം ഒതുങ്ങുന്നുണ്ടോ? ഇൻവെസ്റ്റർ വരുമ്പോൾ കമ്പനിയുടെ ഒഫീഷ്യൽ റെക്കോർഡുകളും ക്യാപ് ടേബിളും ഒത്തുനോക്കും. ഇതിൽ മാറ്റം കണ്ടാൽ അത് വലിയൊരു റെഡ് ഫ്ലാഗ് ആണ്. നിങ്ങളുടെ രേഖകൾ കൃത്യമാണോ?',
 cap_en='Is your cap table only in an Excel sheet? Investors check if it matches the official register of members and ROC filings. Any mismatch is a major red flag during due diligence. Are your records matching?',
 cap_mg='Ningalude cap table Excel-il mathramano? Investor varumbol official records-umayi ithu match cheyyum. Records thammil vyathyasam undayal athu paniyakum. Ningalude records okke krithyamano?')

duo('ctd141', 'messy_shares', 'A', 'metro', 'വാക്കുകൊണ്ട് ഷെയർ നൽകിയോ?\nഅപകടം വരുന്നുണ്ട്!', [('A', 'wide', 'കിരണേ, സഹായിച്ചവരോടൊക്കെ ഷെയർ തരാമെന്ന് ഞാൻ പറഞ്ഞിട്ടുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, അതൊക്കെ ലിഖിതമായി എഴുതി അംഗീകരിച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ലെങ്കിൽ നാളെ അവർ അവകാശവാദവുമായി വരും, ഇൻവെസ്റ്റർ പേടിക്കും.'), ('V', 'wide', 'ഓരോ വാഗ്ദാനവും ശരിയായി രേഖപ്പെടുത്തണം.')],
 'വാഗ്ദാനങ്ങൾ എഴുതി വെക്കൂ\nബിസിനസ് സുരക്ഷിതമാക്കൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ആദ്യകാലത്ത് സഹായിച്ചവർക്ക് ഷെയർ നൽകാമെന്ന് വെറുതെ വാക്ക് കൊടുത്താൽ മതിയോ? ഇത്തരം വാഗ്ദാനങ്ങൾ കൃത്യമായി എഴുതി ബോർഡ് അംഗീകരിക്കണം. ഇല്ലെങ്കിൽ ഭാവിയിൽ വലിയ തർക്കങ്ങൾക്ക് ഇത് കാരണമാകും. നിങ്ങളുടെ കമ്പനിയിൽ ഇത്തരം വാഗ്ദാനങ്ങൾ ഉണ്ടോ?',
 cap_en='Did you promise shares to early helpers verbally? These must be written down and properly approved. Otherwise, it leads to legal issues and scares away investors. Have you documented all share promises?',
 cap_mg='Sahayichavarkku shares nalkamennu vaakku kodutho? Ithu ezhuthi approve cheythillengil pinneedu prashnamakum. Investor varumbol ithu thirichadiyakum. Ningal ella promises-um ezhuthi vachittundo?')

duo('ctd142', 'share_transfer', 'B', 'rooftop', 'ഷെയർ കൈമാറിയോ?\nPAS-3 മറക്കല്ലേ!', [('A', 'wide', 'ശ്യാമേ, പുതിയ ഷെയർ നൽകി, ഇനി വേറെ ഒന്നും ചെയ്യാനില്ലല്ലോ?'), ('V', 'V', 'ആര്യേ, ROC-യിൽ PAS-3 ഫോം ഫയൽ ചെയ്തോ?'), ('A', 'A', 'അത് ചെയ്തില്ലെങ്കിൽ നിയമപരമായി ആ ഷെയർ ഇഷ്യൂ പൂർത്തിയാകില്ല.'), ('V', 'wide', 'ഓരോ അലോട്ട്മെന്റിനും ഫോം നിർബന്ധമാണ്.')],
 'ഫോം കൃത്യമായി നൽകൂ\nഅലോട്ട്മെന്റ് പൂർത്തിയാക്കൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='പുതിയ ഷെയറുകൾ നൽകിയാൽ മാത്രം പോരാ, അത് ROC-യെ അറിയിക്കണം. PAS-3 എന്ന ഫോം കൃത്യസമയത്ത് ഫയൽ ചെയ്തില്ലെങ്കിൽ ഷെയർ നൽകിയത് നിയമപരമായി പൂർണ്ണമാകില്ല. നിങ്ങൾ ഈ ഫോം ഫയൽ ചെയ്യാറുണ്ടോ?',
 cap_en="Issuing shares is not enough; you must inform the ROC. If you don't file form PAS-3 on time, the share allotment is not legally complete. Do you file your returns of allotment correctly?",
 cap_mg='Puthiya shares nalkiyal mathram pora, ROC-ye ariyikkanam. PAS-3 form file cheythillengil allotment poorna-milla. Ningal ee form krithyamayi file cheyyarundo?')

duo('ctd143', 'demat_due', 'B', 'home', 'ഷെയർ സർട്ടിഫിക്കറ്റ് പേപ്പറിലാണോ?\nമാറ്റാൻ സമയമായി!', [('A', 'wide', 'അരുണേ, എന്റെ ഷെയർ സർട്ടിഫിക്കറ്റ് കയ്യിലുണ്ട്, ഇത് പോരെ?'), ('V', 'V', 'സ്നേഹേ, പുതിയ നിയമപ്രകാരം പല പ്രൈവറ്റ് കമ്പനികൾക്കും ഡീമാറ്റ് നിർബന്ധമാണ്.'), ('A', 'A', '2025 ജൂൺ 30-നകം ഇത് പൂർത്തിയാക്കണം എന്നാണ് പുതിയ നിർദ്ദേശം.'), ('V', 'wide', 'സ്മോൾ കമ്പനികൾക്ക് ഇപ്പോൾ ഇതിൽ ഇളവുണ്ട്.')],
 'ഡീമാറ്റ് സമയത്ത് ചെയ്യൂ\nനിയമം പാലിക്കൂ', topics.CTAS['cap'][1], theme='new',
 cap_ml='നിങ്ങളുടെ പ്രൈവറ്റ് കമ്പനിയിലെ ഷെയറുകൾ ഇപ്പോഴും പേപ്പർ സർട്ടിഫിക്കറ്റിലാണോ? സ്മോൾ കമ്പനികൾ ഒഴികെയുള്ളവർക്ക് ഡീമാറ്റ് നിർബന്ധമാക്കിയിട്ടുണ്ട്. 2025 ജൂൺ 30 ആണ് ഇതിനുള്ള സമയപരിധി. നിങ്ങളുടെ കമ്പനി ഡീമാറ്റിലേക്ക് മാറിയോ?',
 cap_en='Are your private company shares still in paper format? Except for small companies, demat is now mandatory. The deadline is 30 June 2025. Has your company shifted to demat yet?',
 cap_mg='Ningalude shares ippozhum paper certificate-il aano? Small companies ozhike ullavarkku ippo demat nirbandhamanu. 2025 June 30-nu munpu ithu cheyyanam. Ningal demat-ilekku mariyo?')

duo('ctd144', 'pre_round', 'A', 'library', 'നിക്ഷേപം വന്നാൽ\nനിങ്ങളുടെ ഓഹരി കുറയുമോ?', [('A', 'wide', 'അനൂപേ, പുതിയ റൗണ്ട് ഫണ്ടിംഗ് വരുന്നു, എന്റെ 50 ശതമാനം അതുപോലെ നിൽക്കില്ലേ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, പുതിയ ഷെയറുകൾ ഇറക്കുമ്പോൾ പഴയവരുടെ ശതമാനം കുറയും.'), ('A', 'A', 'ഇതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്, ഇത് ക്യാപ് ടേബിളിൽ കാണിക്കണം.'), ('V', 'wide', 'ഓരോ റൗണ്ടിലും ഇത് കൃത്യമായി കണക്കാക്കണം.')],
 'ഡൈല്യൂഷൻ അറിഞ്ഞിരിക്കൂ\nകൃത്യമായ കണക്ക് സൂക്ഷിക്കൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='പുതിയ ഇൻവെസ്റ്റർ വരുമ്പോൾ നിങ്ങളുടെ ഓഹരി ശതമാനം കുറയുന്നത് എങ്ങനെയാണെന്ന് അറിയാമോ? ഡൈല്യൂഷൻ എന്ന ഈ പ്രക്രിയ ക്യാപ് ടേബിളിൽ കൃത്യമായി രേഖപ്പെടുത്തണം. നിങ്ങൾ ഈ കണക്ക് നോക്കാറുണ്ടോ?',
 cap_en='Do you know how your ownership percentage drops when a new investor comes in? This process, called dilution, must be accurately reflected in the cap table. Do you track your dilution?',
 cap_mg='Puthiya investor varumbol ningalude share percentage kurayunnathu enganeyanu? Dilution krithyamayi cap table-il kanikkanam. Ningal ee kanakku nokkarundo?')

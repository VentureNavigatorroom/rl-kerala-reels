# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd139', 'online_seller_pg', 'A', 'home', 'ഓൺലൈൻ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ\nKYC എന്തുകൊണ്ട് വേണം?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് എന്തിനാണ് ഈ KYC നടപടികൾ?'), ('V', 'V', 'സ്നേഹേ, ബാങ്ക് വഴി വരുന്ന പണം ആയതുകൊണ്ട് ഒഴിവാക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'കേന്ദ്ര ബാങ്ക് നിയമപ്രകാരം എല്ലാ ബിസിനസ്സും KYC പൂർത്തിയാക്കണം.'), ('V', 'wide', 'ശരിയായ രേഖകൾ നൽകിയാൽ പണം സുരക്ഷിതമായി അക്കൗണ്ടിലെത്തും.')],
 'KYC വിവരങ്ങൾ\nശരിയായി നൽകൂ', topics.CTAS['pg'][0], theme='faq',
 cap_ml='ഓൺലൈൻ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കുന്നതിന് KYC നടപടികൾ നിർബന്ധമാണ്. ആർ\u200cബി\u200cഐ നിയമങ്ങൾ അനുസരിച്ചാണ് ബിസിനസ്സുകളുടെ രേഖകൾ പരിശോധിക്കുന്നത്. ശരിയായ വിവരങ്ങൾ നൽകുന്നത് വഴി തടസ്സങ്ങളില്ലാതെ പേയ്\u200cമെന്റുകൾ സ്വീകരിക്കാം. നിങ്ങളുടെ അക്കൗണ്ട് വേഗത്തിൽ സർവീസിലേക്ക് മാറ്റാൻ ഇതിലെ സംശയങ്ങൾ തീർക്കണോ?',
 cap_en='KYC is mandatory for every online payment gateway in India as per RBI and PMLA guidelines. Submitting accurate business documents speeds up your onboarding. Are you facing any issues with your payment gateway setup?',
 cap_mg='Online payment gateway labhikkann KYC nadapadikal nirmandham aanu. Business rekhakal nalki account active aakaam. Ningalkk ethil enthenkilum samshayam undo?')

duo('pgd140', 'service_pro_pg', 'B', 'office', 'പെയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ പേര്\nPAN-മായി മാച്ച് ആവുന്നില്ലേ?', [('A', 'wide', 'രാഹുലേ, പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷയിൽ പേര് മാച്ച് ആവുന്നില്ലെന്ന് സന്ദേശം വന്നു.'), ('V', 'V', 'നേഹ, ബാങ്ക് അക്കൗണ്ടിലെ പേരും PAN-ലെ പേരും വേറെയാണോ?'), ('A', 'A', 'അതെ, അക്കൗണ്ടിലെ പേരും പാനിലെ പേരും കൃത്യമായി ഒന്നുതന്നെ വേണം.'), ('V', 'wide', 'പേരുകളിലെ അക്ഷരത്തെറ്റുകൾ മാറ്റിയാൽ അപേക്ഷ വേഗത്തിൽ പാസാകും.')],
 'എല്ലാ രേഖകളിലും\nഒരേ പേര് വേണം', topics.CTAS['pg'][1], theme='crm',
 cap_ml='പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ ആക്റ്റിവേഷന് PAN, ബാങ്ക് അക്കൗണ്ട്, ബിസിനസ് രജിസ്ട്രേഷൻ എന്നിവയിലെ പേരുകൾ ഒരുപോലെയായിരിക്കണം. പേരിൽ വ്യത്യാസമുണ്ടെങ്കിൽ അപേക്ഷ നിരസിക്കപ്പെടാം. നിങ്ങളുടെ രേഖകളിലെ പേരുകൾ കൃത്യമാണോ എന്ന് പരിശോധിച്ചോ?',
 cap_en='Name mismatch across PAN, bank account, and registration is a common reason for gateway rejection. Ensure all details match exactly before applying. Have you checked your business document names?',
 cap_mg='Payment gateway kittaathirikkaan main kaaranam name mismatch aanu. PAN, bank account, registration ellaam ore peril aayirikkanam. Ningalude details ellaam sarikkayalle?')

duo('pgd141', 'new_company_pg', 'A', 'office', 'കമ്പനിയുടെ ഗേറ്റ്\u200cവേ\nMOA-യും AOA-യും വേണമെന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷയ്ക്ക് MOA-യും AOA-യും ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹ, പുതിയ മാറ്റങ്ങൾ അനുസരിച്ച് ഇത് നിർബന്ധമാണോ?'), ('A', 'A', 'അതെ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് ഇവയും ബോർഡ് പ്രമേയവും വേണം.'), ('V', 'wide', 'കമ്പനി രേഖകൾ കൃത്യമായി നൽകിയാൽ വെരിഫിക്കേഷൻ പെട്ടെന്ന് തീരും.')],
 'കമ്പനി ഗേറ്റ്\u200cവേയ്ക്ക്\nരേഖകൾ തയ്യാറാക്കൂ', topics.CTAS['pg'][0], theme='new',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ CIN, MOA, AOA, ബോർഡ് റെസല്യൂഷൻ എന്നിവ ആവശ്യമാണ്. ശരിയായ രേഖകൾ കയ്യിലുണ്ടെങ്കിൽ നടപടികൾ വേഗത്തിലാക്കാം. നിങ്ങളുടെ കമ്പനിയുടെ ഗേറ്റ്\u200cവേ KYC പൂർത്തിയായതാണോ?',
 cap_en='Private limited companies need CIN, MOA, AOA, and board resolution for payment gateway onboarding. Keeping these updated avoids delays. Do you need details on company compliance documents?',
 cap_mg='Private limited company kku payment gateway edukkumpol MOA, AOA, Board Resolution nalkanam. Document submit cheyyumbol ee kaaryangal sradhikkuka. Enthaan abhipraayam?')

duo('pgd142', 'app_founder_pg', 'A', 'rooftop', '10 ശതമാനത്തിൽ കൂടുതൽ ഓഹരി?\nUBO ഡിക്ലറേഷൻ വേണം!', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയുടെ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷയിൽ UBO ഫോം ചോദിച്ചിരിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, പത്ത് ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ള ഉടമകളുടെ വിവരമാണോ?'), ('A', 'A', 'അതെ, അത്തരം ഉടമകളുടെ ഡിക്ലറേഷൻ നൽകിയാലേ ഗേറ്റ്\u200cവേ ലഭിക്കൂ.'), ('V', 'wide', 'ഉടമസ്ഥാവകാശ വിവരങ്ങൾ സുതാര്യമാക്കാൻ ഈ നിയമം സഹായിക്കുന്നു.')],
 'ഉടമസ്ഥരുടെ വിവരങ്ങൾ\nകൃത്യമായി നൽകൂ', topics.CTAS['pg'][1], theme='crm',
 cap_ml='കമ്പനിയിൽ പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ള ഉടമകൾ (UBO) ഡിക്ലറേഷൻ സമർപ്പിക്കേണ്ടതുണ്ട്. പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ KYC സുഗമമാക്കാൻ ഇത് അത്യാവശ്യമാണ്. പുതിയ ഗേറ്റ്\u200cവേ അപേക്ഷ നൽകാൻ ഉദ്ദേശിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Beneficial ownership declaration is mandatory for shareholders holding over 10% in a company for gateway onboarding. Keep your ownership structure clear. Send this to a friend setting up their company payment gateway.',
 cap_mg='Company-il 10 percent-il kooduthal share ullavar UBO declaration nalkanam. Gateway KYC vegam kazhiyaan ithu kaaryamaanu. Company thudangunna koottukarkku ithu ayachu kodukkoo.')

duo('pgd143', 'proprietor_pg', 'B', 'metro', 'ബിസിനസ് അക്കൗണ്ടിലേക്ക് തന്നെ\nഗേറ്റ്\u200cവേ സെറ്റിൽമെന്റ് വരണോ?', [('A', 'wide', 'കിരണേ, പ്രൊപ്രൈറ്റർഷിപ്പിന്റെ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ പണം ഏത് ബാങ്കിലേക്ക് വരും?'), ('V', 'V', 'അഞ്ജലീ, ബിസിനസ്സിന്റെ പേരിൽ തന്നെയുള്ള ബാങ്ക് അക്കൗണ്ട് വേണമെന്നുണ്ടോ?'), ('A', 'A', 'അതെ, ബിസിനസ്സിന്റെ പേരിലുള്ള അക്കൗണ്ടിലേക്ക് മാത്രമേ സെറ്റിൽമെന്റ് വരൂ.'), ('V', 'wide', 'വ്യക്തിഗത അക്കൗണ്ട് മാറ്റി ബിസിനസ് അക്കൗണ്ട് തന്നെ നൽകുക.')],
 'ബിസിനസ് അക്കൗണ്ടിൽ തന്നെ\nസെറ്റിൽമെന്റ് എടുക്കൂ', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പ്രൊപ്രൈറ്റർ ബിസിനസ്സുകളുടെ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ സെറ്റിൽമെന്റ് ബിസിനസ്സ് പേപ്പറുമായി ബന്ധപ്പെടുത്തിയ അക്കൗണ്ടിലേക്ക് മാത്രമേ വരൂ. PAN ബാങ്ക് രേഖകളുമായി ഒത്തുനോക്കിയ ശേഷമാണ് അനുമതി നൽകുന്നത്. നിങ്ങൾക്ക് പേയ്\u200cമെന്റ് സെറ്റിൽമെന്റിൽ സംശയമുണ്ടോ?',
 cap_en='Payment gateway settlements require a bank account registered in the business name. Cross-verify your identity proofs before applying. What questions do you have about gateway setup?',
 cap_mg='Business peril ulla bank account-ilekk maathrame gateway settlement varoo. Individual account nalkiyaal application reject aavaam. Ningalkk enthenkilum doubts undo?')

duo('pgd144', 'online_seller_pg', 'B', 'library', 'ഗേറ്റ്\u200cവേ അപേക്ഷയിൽ CKYC\nഉണ്ടെങ്കിൽ വീഡിയോ കോൾ വേണ്ടേ?', [('A', 'wide', 'അനൂപേ, പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ ഓൺബോർഡിംഗിൽ വീഡിയോ KYC ഒഴിവാക്കാൻ വഴിയുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, നേരത്തെ ചെയ്ത് വെച്ച CKYC റെക്കോർഡ് കയ്യിലുണ്ടോ?'), ('A', 'A', 'ഉണ്ടെങ്കിൽ വേഗത്തിൽ വെരിഫിക്കേഷൻ പൂർത്തിയാകും, ഇല്ലെങ്കിൽ വീഡിയോ കോൾ വേണം.'), ('V', 'wide', 'ലളിതമായ തിരിച്ചറിയൽ രേഖകൾ നൽകിയാൽ പ്രോസസ്സ് വേഗത്തിലാകും.')],
 'വീഡിയോ KYC-ക്ക്\nരേഖകൾ തയ്യാറാക്കൂ', topics.CTAS['pg'][1], theme='new',
 cap_ml='പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ വെരിഫിക്കേഷന് CKYC റെക്കോർഡുകൾ ഉപകരിക്കും. CKYC ഇല്ലാത്തവർ വീഡിയോ KYC വഴി നടപടികൾ പൂർത്തിയാക്കേണ്ടതുണ്ട്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Existing CKYC records help speed up payment gateway onboarding, while video KYC is done otherwise. Clear documentation ensures smoother processing. Comment your questions below and we will make a reel on good questions!',
 cap_mg='Gateway kyc vegam kazhiyaan CKYC rekhakal sahayeekkum. Illenkil video kyc nalkanam. Ningalkk ithil enthanu samshayam? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

duo('pgt145', 'service_pro_pg', 'B', 'beach', '3 കാര്യം:\nഗേറ്റ്\u200cവേ KYC തടസ്സമില്ലാതെ തീർക്കാൻ', [('A', 'wide', 'നിഖിലേ, പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ദിവ്യേ, മൂന്ന് കാര്യങ്ങൾ കൃത്യമാക്കിയാൽ മതിയാകുമോ?'), ('A', 'A', 'PAN, അക്കൗണ്ട് പേര് മാച്ചിംഗ്, ബിസിനസ് അഡ്രസ്സ് പ്രൂഫ്, വീഡിയോ KYC എന്നിവ കൃത്യമാക്കുക.'), ('V', 'wide', 'രേഖകൾ ശരിയാണെങ്കിൽ അപേക്ഷ നിരസിക്കപ്പെടില്ല.')],
 'ഗേറ്റ്\u200cവേ രേഖകൾ\nകൃത്യമായി സമർപ്പിക്കൂ', topics.CTAS['pg'][0], theme='tip',
 cap_ml='പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കുന്നതിന് PAN, ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങൾ, അഡ്രസ്സ് പ്രൂഫ് എന്നിവ കൃത്യമായി സമർപ്പിക്കണം. KYC നടപടികൾ കൃത്യമാക്കിയാൽ അപേക്ഷ നിരസിക്കപ്പെടുന്നത് ഒഴിവാക്കാം. നിങ്ങളുടെ ബിസിനസ്സ് അപേക്ഷ തയ്യാറാണോ?',
 cap_en='Here are 3 key checks for a smooth payment gateway KYC: match document names, submit clean identity proof, and be ready for video verification. Is your setup ready for onboarding?',
 cap_mg='Gateway KYC reject aavaathirikkaan PAN, Bank account, address proof enniva sarikkayi nalkuka. Ningalude business gateway ready aayo?')


# dr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('drd032', 'raising_first', 'A', 'office', 'ഇൻവെസ്റ്റർ ലിങ്ക് ചോദിച്ചു\nഎന്താണ് ഡാറ്റ റൂം?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ കാണാൻ ഡാറ്റ റൂം ലിങ്ക് ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹ, അതെന്താ സംഭവം? ഡ്രൈവ് ഫോൾഡർ മതിയോ?'), ('A', 'A', 'സർട്ടിഫിക്കറ്റ്, സാമ്പത്തിക കണക്ക്, കരാറുകൾ സുരക്ഷിതമായി വെയ്ക്കുന്ന ഓൺലൈൻ ഫോൾഡറാണിത്.'), ('V', 'wide', 'ഡ്യൂ ഡിലിജൻസ് സമയത്ത് ഇൻവെസ്റ്റർ ഇത് പരിശോധിക്കും.')],
 'രേഖകൾ കൃത്യമായി വെക്കൂ\nഇൻവെസ്റ്ററെ ആകർഷിക്കൂ', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാർ കാണാൻ ചോദിക്കുന്ന ഡാറ്റ റൂം എന്താണെന്ന് അറിയാമോ? കമ്പനിയുടെ മുഴുവൻ പ്രധാന രേഖകളും അടങ്ങിയ സുരക്ഷിതമായ ഓൺലൈൻ ഫോൾഡറാണിത്. നിങ്ങളുടെ ബിസിനസ് രേഖകൾ കൃത്യമാണോ?',
 cap_en='Do you know what a data room is when investors ask for it? It is a secure online folder containing all your company documents. Are your business records complete?',
 cap_mg='Investor choodikkunna data room enthaanennu ariyaamo? Companyude ellaa pradhaana rekhakalum adangiya secure online folder aanithu. Ningalude business rekhakal krithyamaano?')

duo('drd033', 'loan_dd', 'B', 'home', 'ബാങ്ക് ലോണിനും\nഡാറ്റ റൂം വേണമെന്നോ?', [('A', 'wide', 'അരുണേ, ബാങ്കിൽ നിന്ന് വലിയ ലോൺ ചോദിച്ചപ്പോൾ ഫോൾഡർ ചോദിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇൻവെസ്റ്റർമാർക്ക് മാത്രമല്ലേ ഡാറ്റ റൂം നൽകേണ്ടത്?'), ('A', 'A', 'ബാങ്കുകൾക്കും വലിയ കസ്റ്റമേഴ്സിനും വരെ ഡാറ്റ റൂം വേണം.'), ('V', 'wide', 'ബിസിനസിന്റെ സാമ്പത്തിക നില അറിയാനാണ് ഇത് ചോദിക്കുന്നത്.')],
 'ബാങ്ക് ലോൺ എളുപ്പമാക്കാൻ\nരേഖകൾ റെഡിയാക്കൂ', topics.CTAS['dr'][1], theme='new',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും വലിയ കസ്റ്റമർ ടെൻഡറുകൾക്കും ഡാറ്റ റൂം ആവശ്യമാണ്. ബിസിനസിന്റെ കൃത്യമായ സാമ്പത്തിക വിവരങ്ങൾ ബാങ്കിന് നൽകാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ രേഖകൾ ഫോൾഡറിലാക്കി വെച്ചിട്ടുണ്ടോ?',
 cap_en='Data rooms are required for bank loans and big tenders as well. It helps banks evaluate your business stability quickly. Have you organised your financial documents yet?',
 cap_mg='Bank loan-ukalkkum valiya customer tenders-num data room aavashyamaanu. Business-inte krithyamaaya financial vivarangal bank-inu nalkaanaayi ithu sahaayikkum. Ningalude rekhakal ready aano?')

duo('drd034', 'investor_asked', 'B', 'library', 'ഡാറ്റ റൂമിൽ\nഎന്തൊക്കെ വെക്കണം?', [('A', 'wide', 'അനൂപേ, ഡാറ്റ റൂം ഉണ്ടാക്കാൻ പറഞ്ഞു, ഫയലുകൾ ഏതാ വെക്കേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, രജിസ്ട്രേഷൻ രേഖകളും ടാക്സ് ഫയലിംഗും മാത്രം മതിയോ?'), ('A', 'A', 'MOA, ബാങ്ക് സ്റ്റേറ്റ്മെന്റ്, GST, ട്രേഡ്മാർക്ക്, കരാറുകൾ എന്നിവ വേണം.'), ('V', 'wide', 'പിച്ച് ഡെക്കും പ്രൊജക്ഷനും ഇതിൽ അടങ്ങിയിരിക്കണം.')],
 'എല്ലാ രേഖകളും കരുതൂ\nഡ്യൂ ഡിലിജൻസ് ജയിക്കൂ', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ഡാറ്റ റൂമിൽ ഉൾപ്പെടുത്തേണ്ട പ്രധാന രേഖകൾ ഏതൊക്കെയാണെന്ന് അറിയുക. കമ്പനി രജിസ്ട്രേഷൻ, ടാക്സ് റിട്ടേൺ, കരാറുകൾ, IP എന്നിവ ഇതിൽ വേണം. നിങ്ങളുടെ ഡാറ്റ റൂമിൽ എന്ത് കുറവുണ്ട്?',
 cap_en='Know the essential documents to keep in your data room. Incorporation papers, tax returns, contracts, and IP details are crucial. Are all your files ready for investors?',
 cap_mg='Data room-il ulppeduthenda pradhaana rekhakal aethokkeyaanennu ariyaam. Company registration, tax return, contracts, IP enniva ithil venam. Ningalude files ready aano?')

duo('drd035', 'selling_business', 'B', 'rooftop', 'കമ്പനി വിൽക്കാൻ\nഡാറ്റ റൂം നിർബന്ധമാണോ?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് വാങ്ങാൻ വന്നയാൾ ഡാറ്റ റൂം വേണം എന്ന് പറയുന്നു.'), ('V', 'V', 'ആര്യേ, കമ്പനി വിൽക്കുമ്പോൾ ഇത് എന്തിനാണ് ചോദിക്കുന്നത്?'), ('A', 'A', 'വാങ്ങുന്നയാൾക്ക് ബിസിനസിന്റെ സത്യവസ്ഥ അറിയാൻ ഡാറ്റ റൂം വേണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ ഡീലുകൾ പെട്ടെന്ന് പൂർത്തിയാക്കാൻ സഹായിക്കും.')],
 'ഡീൽ വേഗത്തിൽ മുടക്കമില്ലാതെ\nഈ ആൾക്ക് അയക്കൂ', topics.CTAS['dr'][1], theme='faq',
 cap_ml='കമ്പനിയോ ഓഹരിയോ വിൽക്കുമ്പോൾ വാങ്ങുന്നവർ ഡാറ്റ റൂം പരിശോധിക്കും. സ്ഥാപനത്തിന്റെ നിയമപരമായ ബാധ്യതകളും ബാങ്ക് രേഖകളും അറിയാനാണിത്. ബിസിനസ് വിൽക്കാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='Buyers inspect data rooms before acquiring a business or buying shares. Clear compliance and financial records build trust instantly. Share this with a friend who is planning to sell their company.',
 cap_mg='Company-yo shares-o vilkkumbol vaangunnavar data room parishodhikkkum. Business vilkkaan aagrahikkunna suhruthinu ithu ayakkoolloo.')

duo('drd036', 'unregistered_dr', 'A', 'gym', 'രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ\nഡാറ്റ റൂം നൽകാൻ പറ്റുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, കമ്പനി രജിസ്റ്റർ ചെയ്യുന്നതിന് മുൻപ് ഡാറ്റ റൂം ചോദിച്ചാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'റിയാ, രേഖകൾ ഒന്നും ഇല്ലാതെ നൽകാൻ പറ്റുമോ?'), ('A', 'A', 'ആദ്യം രജിസ്ട്രേഷനും മറ്റ് സാമ്പത്തിക പ്രൊജക്ഷനുകളും പൂർത്തിയാക്കണം.'), ('V', 'wide', 'വിട്ടുപോയ രേഖകൾ തയ്യാറാക്കിയ ശേഷമേ ഇൻവെസ്റ്റർക്ക് നൽകാവൂ.')],
 'രേഖകൾ പൂർത്തിയാക്കൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['dr'][1], theme='faq',
 cap_ml='ബിസിനസ് രജിസ്ട്രേഷനും സാമ്പത്തിക രേഖകളും പൂർത്തിയാക്കിയ ശേഷമേ ഡാറ്റ റൂം നൽകാവൂ. അപൂർണ്ണമായ വിവരങ്ങൾ ഇൻവെസ്റ്റർമാരിൽ സംശയം ഉണ്ടാക്കാം. ഡാറ്റ റൂം ഒരുക്കാൻ എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Complete your company registration and projections before giving data room access. Incomplete files cause doubts for potential investors. Do you need help organizing your documents?',
 cap_mg='Business registration-um financial rekhakallum poorthiyaakkiya sheshame data room nalkaavoo. Data room orukkaan enthengilum samshayamaundo?')

duo('drt037', 'raising_first', 'A', 'beach', '3 കാര്യം:\nഡാറ്റ റൂം റെഡിയാക്കാൻ', [('A', 'wide', 'നിഖിലേ, ഇൻവെസ്റ്റർക്ക് നൽകാൻ ഡാറ്റ റൂം വേഗത്തിൽ എങ്ങനെ ഒരുക്കാം?'), ('V', 'V', 'ദിവ്യേ, ഏതൊക്കെ ഫോൾഡറുകളാണ് ആദ്യം വേണ്ടത്?'), ('A', 'A', 'രജിസ്ട്രേഷൻ, സാമ്പത്തിക കണക്ക്, കരാറുകൾ എന്നിവ പ്രത്യേകം ഫോൾഡറിലാക്കുക.'), ('V', 'wide', 'ആക്സസ് സെക്യൂർ ചെയ്ത് കൃത്യമായ പേര് നൽകി സൂക്ഷിക്കുക.')],
 'ഡാറ്റ റൂം കൃത്യമാക്കൂ\nഇൻവെസ്റ്ററെ നേടൂ', topics.CTAS['dr'][0], theme='tip',
 cap_ml='ഡാറ്റ റൂം എളുപ്പത്തിൽ ഒരുക്കാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. രേഖകൾ കൃത്യമായ ഫോൾഡറുകളിൽ ആക്കി സെക്യൂർ ആയി സൂക്ഷിക്കുക. നിങ്ങളുടെ ബിസിനസിന് ഡാറ്റ റൂം തയ്യാറാണോ?',
 cap_en='Keep these 3 things in mind while preparing a data room. Organize incorporation, financial and legal files with proper access controls. Is your business ready for due diligence?',
 cap_mg='Data room eluppathil orukkaan ee 3 kaaryangal shraddhikkoo. Rekhakal krithyamaaya folder-ukalilaakki secure aayi sookshikkuka. Ningalude business ready aano?')


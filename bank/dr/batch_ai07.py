# dr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd065', 'raising_first', 'B', 'office', 'ആദ്യ ഫണ്ടിംഗ്:\nഇൻവെസ്റ്റർ ചോദിക്കുന്ന\nആ ഫോൾഡർ!', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ പൈസ തരുന്നതിന് മുൻപ് എല്ലാ രേഖകളും ഒരു ഫോൾഡറിൽ ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹ, അതിനെയാണോ ഡാറ്റ റൂം എന്ന് പറയുന്നത്? എന്തൊക്കെയാണ് അതിൽ വേണ്ടത്?'), ('A', 'A', 'അതെ, കമ്പനി രജിസ്ട്രേഷൻ, ടാക്സ് പേപ്പറുകൾ, അഗ്രിമെന്റുകൾ എന്നിവ കൃത്യമായി വെക്കണം.'), ('V', 'wide', 'എല്ലാം അടുക്കി വെച്ചാൽ ഡ്യൂ ഡിലിജൻസ് വേഗത്തിൽ തീർക്കാൻ പറ്റും.')],
 'രേഖകൾ അടുക്കി വെക്കാം\nവിശ്വാസം നേടാം', topics.CTAS['dr'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിൽ ഇൻവെസ്റ്റർമാർ പണം മുടക്കുന്നതിന് മുൻപ് ഡാറ്റ റൂം പരിശോധിക്കും. ഇതിൽ കമ്പനിയുടെ എല്ലാ പ്രധാന രേഖകളും ഉണ്ടായിരിക്കണം. നിങ്ങളുടെ ഫയലുകൾ റെഡിയാണോ?',
 cap_en='Investors review a data room before funding your business. It must contain all key company documents. Are your files ready?',
 cap_mg='Ningalude businessil investor mar panam mudakkunnathinu munpu data room parishodhikkum. Ithil companyude ella pradhana rekhakalum undayirikkanam. Ningalude files ready aano?')

duo('drd066', 'investor_asked', 'B', 'rooftop', 'ഡാറ്റ റൂമിൽ\nപിച്ച് ഡെക്ക് മാത്രം\nപോര!', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർക്ക് ഡാറ്റ റൂം ലിങ്ക് അയച്ചു, പക്ഷേ അവർക്ക് കൂടുതൽ രേഖകൾ വേണം.'), ('V', 'V', 'ആര്യേ, വെറും ഡെക്ക് മാത്രം പോര, നിങ്ങളുടെ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻസും അതിൽ ഉണ്ടോ?'), ('A', 'A', 'അതില്ല, ബാങ്ക് സ്റ്റേറ്റ്മെന്റും ടാക്സ് ഫയലിംഗും കൂടി വെക്കാൻ അവർ പറയുന്നു.'), ('V', 'wide', 'ഭാവിയിലെ ലാഭക്കണക്കും ടീം വിവരങ്ങളും കൂടി ഉണ്ടെങ്കിൽ മാത്രമേ അവർക്ക് ഉറപ്പ് കിട്ടൂ.')],
 'കൃത്യമായ കണക്കുകൾ\nനിക്ഷേപം ഉറപ്പിക്കും', topics.CTAS['dr'][1], theme='faq',
 cap_ml='ഡാറ്റ റൂമിൽ വെറും പ്രസന്റേഷൻ മാത്രം പോര. കൃത്യമായ കണക്കുകളും ബാങ്ക് സ്റ്റേറ്റ്മെന്റുകളും ഇൻവെസ്റ്റർമാർക്ക് ആവശ്യമാണ്. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='A pitch deck is not enough for a data room. Investors need accurate financials and bank statements. What doubts do you have? Comment below and we will make a reel for good questions.',
 cap_mg='Data roomil verum presentation mathram pora. Krithyamaya kanakkukalum bank statementsum investor markku aavashyamannu. Ithinekurichu ningalkku enthu samshayamannu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('drd067', 'loan_dd', 'A', 'metro', 'ബാങ്ക് ലോണിനും\nഇപ്പോൾ ഡിജിറ്റൽ\nരേഖകൾ!', [('A', 'wide', 'കിരണേ, ബിസിനസ് ലോണിന് അപേക്ഷിച്ചപ്പോൾ ബാങ്ക് എല്ലാ രേഖകളും ഓൺലൈനായി ചോദിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, അതിനെയാണ് ലോൺ ഡ്യൂ ഡിലിജൻസ് എന്ന് പറയുന്നത്, ഡാറ്റ റൂം പോലെ തന്നെ.'), ('A', 'A', 'GST റിട്ടേണുകളും ROC ഫയലിംഗും കൃത്യമല്ലെങ്കിൽ ലോൺ കിട്ടാൻ പാടായിരിക്കും.'), ('V', 'wide', 'എല്ലാ സർട്ടിഫിക്കറ്റുകളും ഒരു സെക്യൂർ ഫോൾഡറിൽ ഉണ്ടെങ്കിൽ ബാങ്കിന് വേഗം പരിശോധിക്കാം.')],
 'രേഖകൾ ഡിജിറ്റലാക്കാം\nലോൺ എളുപ്പമാക്കാം', topics.CTAS['dr'][0], theme='new',
 cap_ml='ബാങ്ക് ലോണുകൾക്ക് ഇപ്പോൾ ഡിജിറ്റൽ രേഖകൾ അത്യാവശ്യമാണ്. നിങ്ങളുടെ ടാക്സ് റിട്ടേണുകളും കമ്പനി ഫയലിംഗും കൃത്യമായി ഒരു ഫോൾഡറിൽ സൂക്ഷിക്കുക. ഇത് ബാങ്കിന്റെ പരിശോധന വേഗത്തിലാക്കും.',
 cap_en="Digital documents are now essential for bank loans. Keep your tax returns and company filings organized in a folder. This speeds up the bank's review.",
 cap_mg='Bank loanukalkku ippo digital rekhakal athyavashyamannu. Ningalude tax returnsum company filingum krithyamayi oru folderil sookshikkuka. Ithu bankinte parishodhana vegathilakkum.')

duo('drd069', 'unregistered_dr', 'A', 'home', 'രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ\nഇൻവെസ്റ്റർ\nപിന്മാറുമോ?', [('A', 'wide', 'അരുണേ, എന്റെ ബിസിനസ് ഇതുവരെ രജിസ്റ്റർ ചെയ്തിട്ടില്ല, ഇൻവെസ്റ്റർക്ക് ഡാറ്റ റൂം നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, പറ്റില്ല, ആദ്യം കമ്പനി രജിസ്റ്റർ ചെയ്ത് അതിന്റെ രേഖകൾ ഫോൾഡറിൽ വെക്കണം.'), ('A', 'A', 'രജിസ്ട്രേഷൻ ഇല്ലാതെ ഇൻവെസ്റ്റർ പൈസ തരില്ലേ? അതൊരു വലിയ പ്രശ്നമാണോ?'), ('V', 'wide', 'അതെ, ലീഗൽ രേഖകൾ ഇല്ലാത്തത് വലിയൊരു റെഡ് ഫ്ലാഗ് ആണ്, ആദ്യം അത് ചെയ്യണം.')],
 'നിയമപരമായ അടിത്തറ\nആദ്യം ഉറപ്പാക്കാം', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ബിസിനസ് രജിസ്ട്രേഷൻ ഇല്ലാതെ ഇൻവെസ്റ്റർമാരിൽ നിന്ന് ഫണ്ട് വാങ്ങുന്നത് പ്രായോഗികമല്ല. ഡാറ്റ റൂമിലെ ആദ്യ രേഖ കമ്പനി രജിസ്ട്രേഷൻ ആയിരിക്കണം. നിങ്ങളുടെ രജിസ്ട്രേഷൻ പൂർത്തിയായതാണോ?',
 cap_en='Raising funds without business registration is not practical. The first document in a data room should be the company registration. Is your registration complete?',
 cap_mg='Business registration illathe investor maril ninnu fund vangunnath prayogikamalla. Data roomile aadhya rekha company registration aayirikkanam. Ningalude registration poorthiyayathano?')

duo('drd070', 'messy_docs', 'A', 'library', 'രേഖകൾ കുഴഞ്ഞുമറിഞ്ഞാൽ\nഇൻവെസ്റ്റർ\nപോകും!', [('A', 'wide', 'അനൂപേ, ഡാറ്റ റൂമിൽ എല്ലാം ഉണ്ട്, പക്ഷേ ഇൻവെസ്റ്റർ പറയുന്നു ഒന്നും മനസ്സിലാകുന്നില്ലെന്ന്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഫയലുകൾക്ക് കൃത്യമായ പേരും ഫോൾഡർ ഘടനയും നൽകിയിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ല, എല്ലാം ഒരുമിച്ച് ഒരു ഫോൾഡറിൽ അങ്ങ് ഇട്ടു. അതൊരു തെറ്റാണോ?'), ('V', 'wide', 'അതെ, ഓരോ വിഭാഗത്തിനും വെവ്വേറെ ഫോൾഡർ നൽകണം, ഇല്ലെങ്കിൽ അവർക്ക് വിശ്വാസം വരില്ല.')],
 'ചിട്ടയായ ഫോൾഡറുകൾ\nവേഗത്തിലുള്ള നിക്ഷേപം', topics.CTAS['dr'][1], theme='new',
 cap_ml='ഡാറ്റ റൂമിലെ രേഖകൾ ചിട്ടയായി അടുക്കി വെച്ചില്ലെങ്കിൽ ഇൻവെസ്റ്റർമാർക്ക് അത് ബുദ്ധിമുട്ടാകും. ഓരോ വിഭാഗത്തിനും പ്രത്യേക ഫോൾഡറുകൾ നൽകുക. നിങ്ങളുടെ ഫയലുകൾ കൃത്യമായി ക്രമീകരിച്ചിട്ടുണ്ടോ?',
 cap_en='Investors will find it difficult if data room documents are not organized. Create separate folders for each category. Are your files organized correctly?',
 cap_mg='Data roomile rekhakal chittayayi adukki vechillenkil investor markku athu budhimuttakum. Oro vibhagathinum prathyeka folders nalkuka. Ningalude files krithyamayi kramachirichittundo?')

duo('drt071', 'raising_first', 'A', 'classroom', '3 കാര്യം:\nഡാറ്റ റൂമിൽ\nനിർബന്ധമായും വേണ്ടത്', [('A', 'wide', 'ആദർശേ, ആദ്യമായി ഒരു ഇൻവെസ്റ്ററെ കാണുമ്പോൾ ഡാറ്റ റൂമിൽ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നിമ്മീ, ഒന്ന് കമ്പനി രജിസ്ട്രേഷൻ പേപ്പറുകൾ, രണ്ട് കഴിഞ്ഞ വർഷത്തെ ബാങ്ക് സ്റ്റേറ്റ്മെന്റുകൾ.'), ('A', 'A', 'മൂന്നാമത്തെ കാര്യം എന്താണ്? അത് വളരെ പ്രധാനമാണോ?'), ('V', 'wide', 'അതെ, ഫൗണ്ടർമാർ തമ്മിലുള്ള അഗ്രിമെന്റ് നിർബന്ധമാണ്, ഇത് പലരും മറന്നുപോകും.')],
 'ഈ 3 കാര്യങ്ങൾ\nമറക്കാതെ സൂക്ഷിക്കൂ', topics.CTAS['dr'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ ആദ്യത്തെ ഡാറ്റ റൂം തയ്യാറാക്കുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ മറക്കരുത്. രജിസ്ട്രേഷൻ പേപ്പറുകൾ, ബാങ്ക് സ്റ്റേറ്റ്മെന്റുകൾ, ഫൗണ്ടർ അഗ്രിമെന്റ് എന്നിവ നിർബന്ധമാണ്. നിങ്ങളുടെ ഡാറ്റ റൂം റെഡിയാണോ?',
 cap_en="Don't forget these three things when preparing your first data room: registration papers, bank statements, and founder agreement. Is your data room ready?",
 cap_mg='Ningalude aadhyathe data room thayyarakkumpol ee moonu karyangal makkaryuthe. Registration papers, bank statements, founder agreement enniva nirbandhamannu. Ningalude data room ready aano?')


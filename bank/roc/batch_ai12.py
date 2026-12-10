# roc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd085', 'late_filer', 'A', 'home', 'ഫയലിംഗ് വൈകിയാൽ എത്ര പോകും?\nദിവസം 100 വച്ച് കൂടും', [('A', 'wide', 'അരുണേ, ഒരു വർഷത്തെ ഫയലിംഗ് വിട്ടുപോയി. കുറച്ച് ലേറ്റ് ഫീ കൊടുത്താൽ പോരെ?'), ('V', 'V', 'സ്നേഹേ, ഒരു ഫോമിന് ദിവസം 100 രൂപ വച്ചാണ് പിഴ വരുന്നത്.'), ('A', 'A', 'അതിന് ലിമിറ്റ് ഒന്നുമില്ലേ? ഇല്ല, എത്ര ദിവസം വൈകുന്നോ അത്രയും കൂടും.'), ('V', 'wide', 'ഓരോ ഫോമിനും ഇത് ബാധകമാണ്. വേഗം തീർക്കുന്നതാണ് ബുദ്ധി.')],
 'ലേറ്റ് ഫീ ഒഴിവാക്കാം\nകൃത്യസമയത്ത് ഫയൽ ചെയ്യൂ', topics.CTAS['roc'][1], theme='faq',
 cap_ml='ROC ഫയലിംഗ് വൈകിയാൽ ഓരോ ദിവസവും 100 രൂപ വീതം പിഴ വരും. ഇതിന് പ്രത്യേക പരിധി ഒന്നുമില്ല. നിങ്ങളുടെ ലേറ്റ് ഫീ ഒഴിവാക്കാൻ ഇന്നുതന്നെ ശ്രദ്ധിക്കൂ. ഫയലിംഗ് കൃത്യമാണോ?',
 cap_en='Late filing of ROC forms attracts a penalty of 100 per day per form with no upper limit. Act fast to avoid heavy fines. Is your compliance up to date?',
 cap_mg='ROC filing vaikiyal oro divasavum 100 roopa veetham pizha varum. Ithinu prathyeka paridhi onnumilla. Ningalude late fee ozhivakkan innuthanne shradhikkuka.')

duo('rcd086', 'llp_owner', 'A', 'beach', 'ബിസിനസ് നടന്നില്ലെങ്കിലും\nLLP ഫയലിംഗ് വേണോ?', [('A', 'wide', 'നിഖിലേ, ഈ വർഷം സീറോ ബിസിനസ് ആയിരുന്നു. LLP ഫയലിംഗ് ഒഴിവാക്കാമല്ലോ?'), ('V', 'V', 'ദിവ്യേ, അത് പറ്റില്ല. ബിസിനസ് ഉണ്ടെങ്കിലും ഇല്ലെങ്കിലും ഫോം 11 നൽകണം.'), ('A', 'A', 'മെയ് 30 കഴിഞ്ഞല്ലോ. ഇനി എന്ത് ചെയ്യും? വേഗം ഫയൽ ചെയ്യൂ.'), ('V', 'wide', 'ഒക്ടോബർ 30-ന് മുമ്പ് ഫോം 8-ഉം നൽകാൻ മറക്കരുത്.')],
 'സീറോ ബിസിനസ് ആയാലും\nLLP ഫയലിംഗ് നിർബന്ധം', topics.CTAS['roc'][1], theme='crm',
 cap_ml='LLP നടത്തുന്നവർ അറിയാൻ. ബിസിനസ് നടന്നില്ലെങ്കിലും ഫോം 11, ഫോം 8 എന്നിവ കൃത്യസമയത്ത് ഫയൽ ചെയ്യണം. മെയ്, ഒക്ടോബർ മാസങ്ങൾ മറക്കരുത്. നിങ്ങളുടെ LLP കൃത്യമാണോ?',
 cap_en="LLP compliance is mandatory even with zero business. Form 11 is due by May 30 and Form 8 by October 30. Don't ignore these deadlines. Are you compliant?",
 cap_mg='LLP nadathunnavar ariyan. Business nadannillenkilum Form 11, Form 8 enniva krithya samayathu file cheyanam. Ningalude LLP krithyamaano?')

duo('rcd087', 'nri_director', 'B', 'metro', 'ഗൾഫിലുള്ള ഡയറക്ടർമാർ ശ്രദ്ധിക്കാൻ\nKYC ചെയ്തില്ലെങ്കിൽ പണി കിട്ടും', [('A', 'wide', 'കിരണേ, ഞാൻ ഗൾഫിലാണ്, നാട്ടിലെ കമ്പനിയുടെ കാര്യം നോക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, സെപ്റ്റംബർ 30 കഴിഞ്ഞാൽ നിങ്ങളുടെ ഡയറക്ടർ ഐഡി ബ്ലോക്ക് ആകും.'), ('A', 'A', 'എന്താണ് ചെയ്യേണ്ടത്? എല്ലാ വർഷവും DIR-3 KYC അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ പിഴയും വരും, ഡയറക്ടർ സ്ഥാനവും പോകും.')],
 'ഡയറക്ടർമാർ ശ്രദ്ധിക്കുക\nKYC മുടക്കരുത്', topics.CTAS['roc'][0], theme='new',
 cap_ml='നാട്ടിലെ കമ്പനികളിൽ ഡയറക്ടർമാരായ പ്രവാസികൾ സെപ്റ്റംബർ 30-നകം DIR-3 KYC പൂർത്തിയാക്കണം. ഇല്ലെങ്കിൽ ഡയറക്ടർ ഐഡി റദ്ദാക്കപ്പെടാം. നിങ്ങളുടെ KYC കഴിഞ്ഞോ?',
 cap_en='NRI directors must complete DIR-3 KYC by September 30 every year. Failure results in DIN deactivation and penalties. Have you updated your KYC details?',
 cap_mg='Naattile company-kalil director-maraya pravasikal September 30-nakam DIR-3 KYC poorthiyakkanam. Illenkil DIN cancel aakum. Ningalude KYC kazhinjo?')

duo('rcd088', 'dormant_company', 'A', 'classroom', '3 വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ\nകമ്പനി തന്നെ ഇല്ലാതാകും', [('A', 'wide', 'ആദർശേ, കമ്പനി ഇപ്പോൾ പ്രവർത്തിക്കുന്നില്ല. അതുകൊണ്ട് ഫയലിംഗ് നിർത്തി.'), ('V', 'V', 'നിമ്മീ, തുടർച്ചയായി 3 വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ വലിയ പ്രശ്നമാണ്.'), ('A', 'A', 'എന്ത് സംഭവിക്കും? കമ്പനി ലിസ്റ്റിൽ നിന്ന് മാറ്റും, ഡയറക്ടർമാർക്ക് വിലക്കും വരും.'), ('V', 'wide', '5 വർഷത്തേക്ക് വേറെ കമ്പനി തുടങ്ങാൻ കഴിയില്ല. സൂക്ഷിക്കണം.')],
 'ഫയലിംഗ് മുടക്കരുത്\nവിലക്ക് ഒഴിവാക്കാം', topics.CTAS['roc'][1], theme='faq',
 cap_ml='തുടർച്ചയായി 3 വർഷം ഫയലിംഗ് മുടങ്ങിയാൽ കമ്പനി സ്ട്രക്ക് ഓഫ് ചെയ്യപ്പെടാം. ഡയറക്ടർമാർക്ക് 5 വർഷത്തെ വിലക്കും നേരിടേണ്ടി വരും. നിങ്ങളുടെ ഫയലിംഗ് മുടങ്ങിയിട്ടുണ്ടോ?',
 cap_en="Non-filing for 3 consecutive years can lead to company strike-off and 5-year disqualification for directors. Don't risk your future. Is your company active?",
 cap_mg='Thudarchayayi 3 varsham filing mudangiyal company strike-off cheyyapedam. Director-markku vilakkum varum. Ningalude filing mudangiyittundo?')

duo('rcd089', 'new_company_roc', 'B', 'rooftop', 'ഈ വർഷത്തെ ROC ഫയലിംഗ്\nതീയതി നീട്ടിയിട്ടുണ്ട്', [('A', 'wide', 'ശ്യാമേ, സെപ്റ്റംബർ കഴിഞ്ഞു, ഇനിയും ഫയലിംഗ് കഴിഞ്ഞില്ലല്ലോ എന്ന് പേടിയുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ഈ വർഷം AOC-4 ഫയൽ ചെയ്യാൻ ഡിസംബർ 31 വരെ സമയമുണ്ട്.'), ('A', 'A', 'അപ്പോൾ MGT-7 കാര്യമോ? അത് ജനുവരി 31 വരെ നീട്ടിയിട്ടുണ്ട്.'), ('V', 'wide', 'ഈ ഇളവ് ഈ വർഷത്തേക്ക് മാത്രമാണ്. വേഗം തീർക്കൂ.')],
 'ഫയലിംഗ് നീട്ടിയിട്ടുണ്ട്\nഅവസരം ഉപയോഗിക്കൂ', topics.CTAS['roc'][1], theme='new',
 cap_ml='ഈ വർഷത്തെ ROC ഫയലിംഗിന് സമയപരിധി നീട്ടി നൽകിയിട്ടുണ്ട്. AOC-4 ഡിസംബർ 31 വരെയും MGT-7 ജനുവരി 31 വരെയും ഫയൽ ചെയ്യാം. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='MCA has extended the filing deadlines for this year. AOC-4 is extended to Dec 31, 2026, and MGT-7 to Jan 31, 2027. Send this to someone who needs to know.',
 cap_mg='Ee varshathe ROC filing samayaparidhi neetti nalkiyittundu. Ee vivaram ningalude suhruthinu ayachu kodukkuka.')

duo('rct090', 'new_company_roc', 'B', 'library', '3 കാര്യം:\nകമ്പനി തുടങ്ങിയാൽ ഉടനെ', [('A', 'wide', 'അനൂപേ, രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ ആദ്യം എന്ത് ചെയ്യണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, 30 ദിവസത്തിനുള്ളിൽ ആദ്യത്തെ ഓഡിറ്ററെ നിയമിക്കണം.'), ('A', 'A', 'പിന്നെ ബാങ്ക് അക്കൗണ്ട് തുറന്ന് 180 ദിവസത്തിനകം INC-20A നൽകണം.'), ('V', 'wide', 'എല്ലാ വർഷവും സെപ്റ്റംബറിൽ AGM നടത്താനും മറക്കരുത്.')],
 'തുടക്കക്കാർ ശ്രദ്ധിക്കാൻ\nനിയമങ്ങൾ പാലിക്കൂ', topics.CTAS['roc'][0], theme='tip',
 cap_ml='പുതിയ കമ്പനി തുടങ്ങിയവർ ചെയ്യേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ഓഡിറ്റർ നിയമനം, INC-20A ഫയലിംഗ്, AGM എന്നിവ കൃത്യമായി ചെയ്യണം. ഇതിൽ ഏതെങ്കിലും വിട്ടുപോയോ?',
 cap_en='3 essentials for new companies: Appoint first auditor in 30 days, file INC-20A in 180 days, and hold AGM by September. Are you following these steps?',
 cap_mg='Puthiya company thudangiyavar cheyyenda 3 pradhana karyangal. Auditor, INC-20A, AGM enniva krithyamayi cheyanam. Ningal ithu cheytho?')


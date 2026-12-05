# roc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd027', 'late_filer', 'A', 'office', 'ലേറ്റ് ഫീസിന്\nലിമിറ്റ് ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി ഫയലിംഗ് കുറച്ച് വൈകി. പിഴയ്ക്ക് വല്ല പരിധിയും ഉണ്ടോ?'), ('V', 'V', 'നേഹ, ഇല്ല. വൈകുന്ന ഓരോ ദിവസത്തിനും തുക കൂടിക്കൊണ്ടേയിരിക്കും.'), ('A', 'A', 'ഒരു ഫോമിന് ദിവസം നൂറ് വച്ച് പരിധിയില്ലാതെ തുക കൂടും.'), ('V', 'wide', 'കൃത്യസമയത്ത് തന്നെ ഫോമുകൾ ഫയൽ ചെയ്യാൻ ശ്രദ്ധിക്കൂ.')],
 'സമയത്ത് ചെയ്യൂ\nലാഭം ഉണ്ടാക്കൂ', topics.CTAS['roc'][1], theme='faq',
 cap_ml='കമ്പനി ആനുവൽ ഫയലിംഗ് വൈകിയാൽ ഒരു ഫോമിന് ദിവസം നൂറ് എന്ന കണക്കിൽ പ്രതിദിനം തുക കൂടും. ഇതിന് പരിധി ഒന്നുമില്ല. നിങ്ങളുടെ ഫയലിംഗ് ശേഷിക്കുന്നുണ്ടോ?',
 cap_en='Late filing of ROC forms incurs a late fee of 100 per day per form with no upper cap. Are your compliance filings up to date?',
 cap_mg='Company annual filing vaikiyaal divasam 100 vecham thuka koodum. Limit onnum illa. Ningalude filing baakiyundo?')

duo('rcd028', 'dormant_company', 'B', 'home', 'കച്ചവടം സീറോ.\nഫയലിംഗ് വേണ്ടേ?', [('A', 'wide', 'അരുണേ, ഈ വർഷം LLP-യിൽ ബിസിനസ് ഒന്നുമില്ല. പിന്നെയും ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും ചെയ്യണം. ബിസിനസ് ഇല്ലെങ്കിലും ഡ്യൂ ഡേറ്റ് മാറില്ല.'), ('A', 'A', 'മേയ് മുപ്പതിന് ഫോം പതിനൊന്നും ഒക്ടോബർ മുപ്പതിന് ഫോം എട്ടും നൽകണം.'), ('V', 'wide', 'സീറോ ബിസിനസ് ആണെങ്കിലും കൃത്യമായി ഫയൽ ചെയ്യണം.')],
 'ഡ്യൂ ഡേറ്റ്\nമറക്കരുത്', topics.CTAS['roc'][1], theme='crm',
 cap_ml='LLP-കളിൽ ബിസിനസ് നടന്നില്ലെങ്കിലും ആനുവൽ ഫയലിംഗ് നിർബന്ധമാണ്. മേയ് മുപ്പതിന് ഫോം പതിനൊന്നും ഒക്ടോബർ മുപ്പതിന് ഫോം എട്ടും നൽകണം. നിങ്ങളുടെ LLP ഫയൽ ചെയ്തോ?',
 cap_en='Even with zero business, an LLP must file Form 11 by 30 May and Form 8 by 30 October. Have you filed your LLP returns?',
 cap_mg='LLP-yil business illelum annual filing nirthabandham aanu. May 30-n Form 11, October 30-n Form 8 nalkanam. Ningalude LLP file cheytho?')

duo('rcd029', 'new_company_roc', 'B', 'library', 'കമ്പനി തുടങ്ങി.\nആദ്യ പടവുകൾ അറിയാമോ?', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്തു. ഇനി എപ്പോഴാണ് ഓഡിറ്ററെ വെക്കേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, മുപ്പത് ദിവസത്തിനുള്ളിൽ ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം.'), ('A', 'A', 'പിന്നെ നൂറ്റി എൺപത് ദിവസത്തിനകം INC-20A ഫയൽ ചെയ്യുകയും വേണം.'), ('V', 'wide', 'തുടക്കത്തിലെ കോംപ്ലയൻസ് കൃത്യമായി ചെയ്തുതീർക്കൂ.')],
 'തുടക്കം തന്നെ\nകൃത്യമാക്കൂ', topics.CTAS['roc'][0], theme='new',
 cap_ml='കമ്പനി തുടങ്ങി മുപ്പത് ദിവസത്തിനകം ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം. അതുപോലെ നൂറ്റി എൺപത് ദിവസത്തിനകം INC-20A ഫയൽ ചെയ്യുകയും വേണം. നിങ്ങളുടെ കമ്പനി തുടക്ക ഫയലിംഗ് പൂർത്തിയാക്കിയോ?',
 cap_en='A new company must appoint its first auditor within 30 days and file INC-20A within 180 days of incorporation. Are your initial filings complete?',
 cap_mg='Company thudangi 30 divasathakam first auditor-e niyamichu 180 divasathakam INC-20A file cheyanam. Ningalude company ithu cheytho?')

duo('rcd030', 'nri_director', 'B', 'metro', 'വിദേശത്തുള്ള ഡയറക്ടർ\nKYC ചെയ്യണോ?', [('A', 'wide', 'കിരണേ, ഞാൻ ഗൾഫിലാണ്. എന്റെ ഡയറക്ടർ KYC സെപ്റ്റംബറിൽ ചെയ്യണോ?'), ('V', 'V', 'അഞ്ജലീ, തീർച്ചയായും! എല്ലാ ഡയറക്ടർമാരും സെപ്റ്റംബർ മുപ്പതിന് മുമ്പ് ചെയ്യണം.'), ('A', 'A', 'DIR-3 KYC സമയത്ത് ചെയ്യാതിരുന്നാൽ ഡയറക്ടർ ഐഡി നിഷ്ക്രിയമാകും.'), ('V', 'wide', 'നാട്ടിലാണെങ്കിലും വിദേശത്താണെങ്കിലും KYC നിർബന്ധമാണ്.')],
 'വിദേശത്തായാലും\nKYC ചെയ്യൂ', topics.CTAS['roc'][0], theme='faq',
 cap_ml='കമ്പനി ഡയറക്ടർമാർ എല്ലാവരും സെപ്റ്റംബർ മുപ്പതിന് മുമ്പ് DIR-3 KYC പൂർത്തിയാക്കണം. വിദേശത്തിരിക്കുന്ന ഡയറക്ടർമാർക്കും ഇത് ബാധകമാണ്. നിങ്ങളുടെ KYC ചെയ്തോ?',
 cap_en='Every director must complete DIR-3 KYC by 30 September, regardless of whether they reside in India or abroad. Have you completed your KYC?',
 cap_mg='Ella company director-marum September 30-n mumbu DIR-3 KYC cheyanam. Gulf-il ullavarkkum ithu baadhakam aanu. KYC cheytho?')

duo('rcd031', 'late_filer', 'B', 'gym', 'മൂന്ന് വർഷം\nഫയലിംഗ് മുടങ്ങിയാൽ?', [('A', 'wide', 'ജസ്റ്റിനേ, മൂന്ന് വർഷമായി കമ്പനി ഫയലിംഗ് ചെയ്തിട്ടില്ല. എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'റിയാ, വലിയ കുഴപ്പമുണ്ട്! കമ്പനി സ്ട്രൈക്ക് ഓഫ് ആകാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'മാത്രമല്ല ഡയറക്ടർമാരെ അഞ്ച് വർഷത്തേക്ക് അയോഗ്യരാക്കുകയും ചെയ്യാം.'), ('V', 'wide', 'തുടർച്ചയായ വീഴ്ച വലിയ നിയമപ്രശ്നങ്ങൾ ഉണ്ടാക്കും.')],
 'കമ്പനി പോകാതെ\nനോക്കൂ', topics.CTAS['roc'][1], theme='crm',
 cap_ml='തുടർച്ചയായി മൂന്ന് വർഷം ഫയലിംഗ് മുടങ്ങിയാൽ കമ്പനി സ്ട്രൈക്ക് ഓഫ് ചെയ്യപ്പെടാം. ഡയറക്ടർമാർ അഞ്ച് വർഷത്തേക്ക് ഡിസ്ക്വാളിഫൈ ആകാനും സാധ്യതയുണ്ട്. നിങ്ങളുടെ ഫയലിംഗ് മുടങ്ങിയിട്ടുണ്ടോ?',
 cap_en='Failing to file returns for 3 consecutive years can lead to company strike-off and director disqualification for 5 years. Is your compliance backlogged?',
 cap_mg='Thudarchayaayi 3 varsham filing mudangiyaal company strike-off aagaam, director 5 varshathaku disqualify aagaam. Filing baakiyundo?')

duo('rcd032', 'new_company_roc', 'B', 'rooftop', 'AGM കഴിഞ്ഞാൽ\nഅടുത്തത് എന്ത്?', [('A', 'wide', 'ശ്യാമേ, സെപ്റ്റംബർ മുപ്പതിന് മുമ്പ് AGM കഴിഞ്ഞു. ഇനി എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ആര്യേ, AGM കഴിഞ്ഞ് മുപ്പത് ദിവസത്തിനകം AOC-4 ഫയൽ ചെയ്യണം.'), ('A', 'A', 'പിന്നെ അറുപത് ദിവസത്തിനകം MGT-7 അല്ലെങ്കിൽ MGT-7A ചെയ്യണം.'), ('V', 'wide', 'AGM കഴിഞ്ഞാലും ഈ പ്രധാന ഫോമുകൾ നൽകണം.')],
 'AGM കഴിഞ്ഞാലും\nഫയലിംഗ് ബാക്കി', topics.CTAS['roc'][0], theme='new',
 cap_ml='AGM കഴിഞ്ഞാൽ കോംപ്ലയൻസ് തീർന്നില്ല. AGM കഴിഞ്ഞ് മുപ്പത് ദിവസത്തിനകം AOC-4 ഫോമും അറുപത് ദിവസത്തിനകം MGT-7 അല്ലെങ്കിൽ MGT-7A ഫോമും ഫയൽ ചെയ്യണം. ഫയലിംഗ് പൂർത്തിയായോ?',
 cap_en='Holding an AGM is just the start; file Form AOC-4 within 30 days and Form MGT-7/7A within 60 days of the AGM. Are your forms filed?',
 cap_mg='AGM kazhinjaal AOC-4 30 divasathakam, MGT-7/7A 60 divasathakam file cheyanam. Ningalude filing kazhindo?')

duo('rct033', 'llp_owner', 'B', 'beach', '3 കാര്യം:\nROC ഡ്യൂ ഡേറ്റുകൾ', [('A', 'wide', 'നിഖിലേ, കമ്പനികളും LLP-കളും ഓർത്തുവെക്കേണ്ട മൂന്ന് പ്രധാന തിയതികൾ പറയാമോ?'), ('V', 'V', 'ദിവ്യേ, LLP ഫോം പതിനൊന്ന് മേയ് മുപ്പതിനാണ് നൽകേണ്ടത്.'), ('A', 'A', 'എല്ലാ ഡയറക്ടർമാരുടെയും DIR-3 KYC സെപ്റ്റംബർ മുപ്പതിനകം വേണം.'), ('V', 'wide', 'LLP ഫോം എട്ട് ഒക്ടോബർ മുപ്പതിനകവും സമർപ്പിക്കണം.')],
 'തിയതികൾ\nഓർത്തുവെക്കൂ', topics.CTAS['roc'][1], theme='tip',
 cap_ml='ഓർത്തുവെക്കേണ്ട മൂന്ന് തിയതികൾ: മേയ് 30-ന് LLP ഫോം 11, സെപ്റ്റംബർ 30-ന് ഡയറക്ടർ DIR-3 KYC, ഒക്ടോബർ 30-ന് LLP ഫോം 8. ഈ ഡ്യൂ ഡേറ്റുകൾ നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Three key compliance dates: Form 11 for LLPs by 30 May, DIR-3 KYC for directors by 30 September, and Form 8 for LLPs by 30 October. Do you track these deadlines?',
 cap_mg='Ormavendha 3 dates: May 30-n LLP Form 11, Sept 30-n DIR-3 KYC, Oct 30-n LLP Form 8. Ee dates ormathundo?')

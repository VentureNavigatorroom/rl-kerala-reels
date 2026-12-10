# roc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd091', 'new_company_roc', 'A', 'office', 'ഈ വർഷത്തെ AOC-4\nഡേറ്റ് നീട്ടിയിട്ടുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, AOC-4 ഫയൽ ചെയ്യാൻ സമയം കഴിഞ്ഞോ എന്ന് പേടിയാണ്.'), ('V', 'V', 'നേഹ, ഈ വർഷത്തെ ഡേറ്റ് മാറ്റിയിട്ടുണ്ടോ?'), ('A', 'A', '2025-26 വർഷത്തേക്ക് AOC-4 ഡിസംബർ 31 വരെ നീട്ടിയിട്ടുണ്ട്.'), ('V', 'wide', 'സമയം കിട്ടിയപ്പോൾ തന്നെ ഫയലിംഗ് തീർക്കൂ.')],
 'സമയം നീട്ടിയാലും\nനേരത്തെ ഫയൽ ചെയ്യൂ', topics.CTAS['roc'][0], theme='new',
 cap_ml='ഈ സാമ്പത്തിക വർഷത്തെ AOC-4 ഫയലിംഗ് തിയതിയിൽ മാറ്റമുണ്ട്. ഡിസംബർ 31 വരെ സമയം ലഭിക്കും. നിങ്ങളുടെ കമ്പനി ഫയലിംഗ് പൂർത്തിയായ കേസ് ആണോ?',
 cap_en='MCA extended AOC-4 filing for FY 2025-26 to 31 December 2026. Make sure to complete it on time. Have you completed your company filings?',
 cap_mg='Ee varshaththe AOC-4 filing date Dec 31 vare neettiittund. Samayathuthanne filing poorthiyaakkoo. Ningalute filing kazhinjo?')

duo('rcd092', 'late_filer', 'A', 'gym', '3 വർഷം ഫയൽ\nചെയ്തില്ലെങ്കിൽ എന്ത് പറ്റും?', [('A', 'wide', 'ജസ്റ്റിനേ, മൂന്ന് വർഷമായി കമ്പനി ഫയലിംഗ് ഒന്നും നടത്തിയിട്ടില്ല.'), ('V', 'V', 'റിയാ, ഡയറക്ടർമാർക്ക് എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('A', 'A', 'ഡയറക്ടർമാരെ 5 വർഷത്തേക്ക് ഡിസ്ക്വാളിഫൈ ചെയ്യാം, കമ്പനി പൂട്ടിപ്പോകാം.'), ('V', 'wide', 'ഫയലിംഗ് മുടക്കിയാൽ പണി വരും.')],
 'ഫയലിംഗ് മുടക്കിയാൽ\nഡയറക്ടർഷിപ്പ് പോകും', topics.CTAS['roc'][1], theme='crm',
 cap_ml='തുടർച്ചയായി മൂന്ന് വർഷം ഫയലിംഗ് മുടങ്ങിയാൽ ഡയറക്ടർമാർക്ക് വിലക്ക് വരും. കമ്പനി സ്ട്രൈക്ക് ഓഫ് ചെയ്യാനും സാധ്യതയുണ്ട്. നിങ്ങളുടെ ഫയലിംഗ് കൃത്യമാണോ?',
 cap_en='Not filing for 3 consecutive years can disqualify directors for 5 years and strike off the company. Is your compliance up to date?',
 cap_mg='3 varsham thudarhchayaayi filing mudangiyaal directors disqualify aakum. Ningalute company filing krithyamaano?')

duo('rcd093', 'new_company_roc', 'B', 'classroom', 'കമ്പനി തുടങ്ങി 6 മാസം,\nഈ ഫയലിംഗ് ചെയ്തോ?', [('A', 'wide', 'ആദർശേ, കമ്പനി രജിസ്റ്റർ ചെയ്തിട്ട് ആറു മാസമായി, കച്ചവടം തുടങ്ങാൻ പറ്റിയില്ല.'), ('V', 'V', 'നിമ്മീ, INC-20A എന്ന ഫോം കൊടുത്തോ?'), ('A', 'A', 'കമ്പനി തുടങ്ങി 180 ദിവസത്തിനുള്ളിൽ INC-20A ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'കമ്മൻസ്മെന്റ് ഓഫ് ബിസിനസ് കൃത്യമായി ചെയ്യണം.')],
 'പുതിയ കമ്പനിക്ക്\nINC-20A നിർബന്ധം', topics.CTAS['roc'][0], theme='faq',
 cap_ml='പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്താൽ 180 ദിവസത്തിനുള്ളിൽ INC-20A ഫയൽ ചെയ്തിരിക്കണം. ബിസിനസ് തുടങ്ങാൻ ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ കമ്പനി ഇത് ചെയ്തോ?',
 cap_en="INC-20A must be filed within 180 days of incorporation to commence business. Don't skip this initial step. Has your company filed INC-20A?",
 cap_mg='Company thudangi 180 divasathinnullil INC-20A file cheyyanam. Ningal eethu stage-il aanu?')

duo('rcd094', 'nri_director', 'B', 'metro', 'ഗൾഫിലിരുന്ന് കമ്പനി മറന്നാൽ\nഡയറക്ടർഷിപ്പ് പോകുമോ?', [('A', 'wide', 'കിരണേ, ഞാൻ ഗൾഫിലാണ്, നാട്ടിലെ കമ്പനിയുടെ KYC ഒന്നും ചെയ്തിട്ടില്ല.'), ('V', 'V', 'അഞ്ജലീ, എല്ലാ വർഷവും KYC ചെയ്യണോ?'), ('A', 'A', 'സെപ്റ്റംബർ 30-ന് മുമ്പ് ഡയറക്ടർമാർ DIR-3 KYC ചെയ്യണം.'), ('V', 'wide', 'ഗൾഫിലാണെങ്കിലും KYC മുടക്കരുത്.')],
 'ഗൾഫിലായാലും\nKYC മുടക്കരുത്', topics.CTAS['roc'][0], theme='crm',
 cap_ml='പ്രവാസി ഡയറക്ടർമാർ സെപ്റ്റംബർ 30-ന് മുമ്പ് ഡയറക്ടർ KYC പൂർത്തിയാക്കണം. ഇല്ലെങ്കിൽ ഡയറക്ടർ ഐഡി നിഷ്ക്രിയമാകും. ഈ വർഷത്തെ KYC ചെയ്തോ?',
 cap_en='NRI directors must complete DIR-3 KYC before September 30 every year. Failing to do so deactivates the DIN. Have you updated your DIR-3 KYC?',
 cap_mg='Pravasi directors September 30-nu mumbu DIR-3 KYC cheyyanam. Ningalute KYC poorthiyaayo?')

duo('rcd095', 'new_company_roc', 'B', 'library', 'കമ്പനി തുടങ്ങി,\nആദ്യ ഓഡിറ്ററെ എപ്പോൾ വെക്കും?', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനി തുടങ്ങി, ആദ്യ ഓഡിറ്ററെ എന്നാ വെക്കേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, വർഷാവസാനം വെച്ചാൽ പോരേ?'), ('A', 'A', 'കമ്പനി തുടങ്ങി 30 ദിവസത്തിനുള്ളിൽ ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം.'), ('V', 'wide', 'ആദ്യ മാസത്തിൽ തന്നെ ഓഡിറ്ററെ വെക്കണം.')],
 'ആദ്യ ഓഡിറ്ററെ\n30 ദിവസത്തിൽ വെക്കൂ', topics.CTAS['roc'][1], theme='faq',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ കഴിഞ്ഞ് 30 ദിവസത്തിനുള്ളിൽ ഒന്നാം ഓഡിറ്ററെ നിയമിക്കേണ്ടതുണ്ട്. വൈകിയാൽ നിയമപ്രശ്നങ്ങൾ ഉണ്ടാകാം. ബോർഡ് മീറ്റിംഗ് വഴി ഓഡിറ്ററെ നിയമിച്ചോ?',
 cap_en="First auditor must be appointed within 30 days of incorporation. Don't delay this mandatory post-incorporation step. Have you appointed your first auditor?",
 cap_mg='Company thudangi 30 divasathinnullil first auditor-e vekkanam. Ningal auditor-e vechittundo?')

duo('rct096', 'new_company_roc', 'A', 'rooftop', '3 കാര്യം:\nROC ഫയലിംഗ് ഓർക്കാൻ', [('A', 'wide', 'ശ്യാമേ, കമ്പനി ഫയലിംഗ് കാര്യങ്ങൾ ഓർക്കാൻ എളുപ്പ വഴി ഉണ്ടോ?'), ('V', 'V', 'ആര്യേ, എന്തൊക്കെയാണ് പ്രധാന തിയതികൾ?'), ('A', 'A', 'സെപ്റ്റംബർ 30-ന് AGM, AOC-4 മുപ്പത് ദിവസത്തിലും MGT-7 അറുപത് ദിവസത്തിലും ചെയ്യണം.'), ('V', 'wide', 'തിയതികൾ കൃത്യമായി മനസ്സിൽ വെക്കുക.')],
 'ROC ഡേറ്റുകൾ\nകൃത്യമായി ഓർക്കുക', topics.CTAS['roc'][1], theme='tip',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്കുള്ള 3 പ്രധാന ഫയലിംഗ് ഓർമ്മപ്പെടുത്തലുകൾ. AGM തീയതിയും തുടർന്നുള്ള ഫയലിംഗുകളും തെറ്റിക്കരുത്. നിങ്ങളുടെ കമ്പനി കലണ്ടർ റെഡിയാണോ?',
 cap_en='3 key compliance steps for Pvt Ltd companies: AGM by Sept 30, AOC-4 within 30 days, MGT-7 within 60 days. Are your annual returns ready?',
 cap_mg='Pvt Ltd company annual filing dates krithyamaayi orkkuka. Ningalute company filings tayyaaraano?')


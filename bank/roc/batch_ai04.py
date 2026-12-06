# roc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd043', 'new_company_roc', 'B', 'rooftop', 'കമ്പനി രജിസ്റ്റർ ചെയ്തു.\n30 ദിവസം കൗണ്ട്ഡൗൺ!', [('A', 'wide', 'ശ്യാമേ, കമ്പനി പേപ്പർ കിട്ടി. അടുത്ത വർഷമല്ലേ ആദ്യ ഓഡിറ്റ്?'), ('V', 'V', 'ആര്യേ, ഓഡിറ്റിംഗ് അടുത്ത വർഷമാണ്. പക്ഷേ ആദ്യ ഓഡിറ്ററെ ഇപ്പോൾ വച്ചോ?'), ('A', 'A', 'കമ്പനി തുടങ്ങി 30 ദിവസത്തിനുള്ളിൽ ഫസ്റ്റ് ഓഡിറ്ററെ നിയമിക്കണം.'), ('V', 'wide', 'ആദ്യ മാസത്തെ പേപ്പർ വർക്ക് മറക്കരുത്.')],
 '30 ദിവസത്തിനുള്ളിൽ\nഓഡിറ്ററെ നിയമിക്കൂ.', topics.CTAS['roc'][1], theme='faq',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ കഴിഞ്ഞ് 30 ദിവസത്തിനുള്ളിൽ ആദ്യത്തെ ഓഡിറ്ററെ നിയമിക്കണം. ഇത് വൈകുന്നത് കമ്പനി റിക്കോർഡുകളെ ബാധിക്കും. നിങ്ങളുടെ ഓഡിറ്റർ നിയമനം കഴിഞ്ഞോ?',
 cap_en='First auditor must be appointed within 30 days of company incorporation. Missing this deadline creates compliance issues. Have you appointed your first auditor?',
 cap_mg='Company registration kazhinju 30 divasathinnullil aadhyathe auditor-ne appoint cheyyanam. Ithu vaikunnathu records-ne baadhikkum. Ningalude auditor appointment kazhindo?')

duo('rcd044', 'dormant_company', 'A', 'library', '3 വർഷം ബിസിനസ് ഇല്ല.\nഡയറക്ടർക്ക് 5 വർഷം ബാൻ!', [('A', 'wide', 'അനൂപേ, പ്രവർത്തനമില്ലാത്ത കമ്പനിയുടെ പേപ്പർ 3 വർഷമായി അയച്ചിട്ടില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ബിസിനസ് ഇല്ലാത്ത കമ്പനിക്ക് എന്തിനാണ് ഫയലിംഗ്?'), ('A', 'A', '3 വർഷം തുടർച്ചയായി ഫയൽ ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർക്ക് 5 വർഷം വിലക്ക് വരും.'), ('V', 'wide', 'ബിസിനസ് ഇല്ലെങ്കിലും ഫയലിംഗ് കൃത്യമാക്കണം.')],
 'മൂന്ന് വർഷം\nഫയലിംഗ് മുടക്കരുത്.', topics.CTAS['roc'][1], theme='faq',
 cap_ml='തുടർച്ചയായി 3 വർഷം ഫയലിംഗ് നടത്തിയില്ലെങ്കിൽ ഡയറക്ടർമാർക്ക് 5 വർഷത്തേക്ക് വിലക്ക് വരാം. ബിസിനസ് നടന്നിട്ടില്ലെങ്കിലും ഫയലിംഗ് നിർബന്ധമാണ്. നിങ്ങളുടെ കമ്പനി ഫയലിംഗ് പെൻഡിംഗ് ഉണ്ടോ?',
 cap_en='Non-filing for 3 consecutive years can disqualify directors for 5 years and strike off the company. Annual returns are required even with zero business. Are your filings pending?',
 cap_mg='Thudarchayaayi 3 varsham filing nadathiyillengil directors-nu 5 varshathekku ban varaam. Business nadannittillengilum filing nirbandham aanu. Ningalude company filing pending undo?')

duo('rcd045', 'late_filer', 'A', 'gym', 'ഓരോ ദിവസവും തുക കൂടി.\nലിമിറ്റ് ഇല്ലാത്ത പിഴ!', [('A', 'wide', 'ജസ്റ്റിനേ, ഫയലിംഗ് രണ്ട് മാസം വൈകി. ചെറിയ തുക അടച്ച് തീർക്കാമെന്ന് കരുതി.'), ('V', 'V', 'റിയാ, ഡിലേ ഫീസിന് ലിമിറ്റ് ഇല്ലേ?'), ('A', 'A', 'കമ്പനി കാര്യ മന്ത്രാലയമായ MCA യിൽ ഓരോ ഫോമിനും ദിവസം 100 വച്ച് ലിമിറ്റ് ഇല്ലാതെ കൂടും.'), ('V', 'wide', 'ഓരോ ദിവസവും വൈകുന്നത് വലിയ ബാധ്യതയാകും.')],
 'വൈകാതെ ഫയൽ ചെയ്ത്\nസേവ് ചെയ്യൂ.', topics.CTAS['roc'][0], theme='new',
 cap_ml='ROC ഫയലിംഗ് വൈകുമ്പോൾ ഓരോ ഫോമിനും പ്രതിദിനം 100 വച്ച് പരിധിയില്ലാതെ പിഴത്തുക കൂടും. കൃത്യസമയത്ത് ഫയൽ ചെയ്യുന്നത് അനാവശ്യ ചെലവുകൾ ഒഴിവാക്കും. നിങ്ങളുടെ ഫയലിംഗ് ഡേറ്റ് കഴിഞ്ഞോ?',
 cap_en='ROC late fee is 100 per day per form with no upper limit. Timely compliance saves your money and protects status. Have you checked your compliance status?',
 cap_mg='ROC filing vaikumpol oro form-num prathidinam 100 vechu limit illaathe koodum. Krithya samayathu file cheyyunnathu nallathaannu. Ningalude filing date kazhindo?')

duo('rcd046', 'llp_owner', 'A', 'beach', 'LLP തുടങ്ങി.\nനോട്ടീസ് വന്ന് നിറഞ്ഞു!', [('A', 'wide', 'നിഖിലേ, ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ് ആയ LLP യിൽ ബിസിനസ് ഒന്നും നടന്നിട്ടില്ല.'), ('V', 'V', 'ദിവ്യേ, സീറോ ബിസിനസ് ആണെങ്കിലും ഫോം അയക്കണോ?'), ('A', 'A', 'LLP ആകുമ്പോൾ മെയ് 30-ന് ഫോം 11-ഉം ഒക്ടോബർ 30-ന് ഫോം 8-ഉം അയക്കണം.'), ('V', 'wide', 'വ്യാപാമില്ലെങ്കിലും ഡേറ്റ് തെറ്റിക്കരുത്.')],
 'മേയ് 30, ഒക്ടോബർ 30\nതീയതികൾ ഓർക്കുക.', topics.CTAS['roc'][1], theme='faq',
 cap_ml='LLP യിൽ ബിസിനസ് ഇല്ലെങ്കിലും മെയ് 30-ന് ഫോം 11-ഉം ഒക്ടോബർ 30-ന് ഫോം 8-ഉം ഫയൽ ചെയ്യണം. തീയതികൾ തെറ്റിയാൽ വലിയ തുക നൽകേണ്ടി വരും. നിങ്ങളുടെ LLP ഫയലിംഗ് കൃത്യമാണോ?',
 cap_en='LLPs must file Form 11 by 30 May and Form 8 by 30 October every year, even with zero business. Avoid daily late penalties by filing on time. Are your LLP forms filed?',
 cap_mg='LLP-yil business illengilum May 30-nu Form 11-um October 30-nu Form 8-um file cheyyanam. Dates thettiyaal nalladhalla. Ningalude LLP filing krithyam aano?')

duo('rct047', 'new_company_roc', 'A', 'home', '3 ഡേറ്റ് ഓർക്കുക:\nഫയലിംഗ് തെറ്റില്ല!', [('A', 'wide', 'അരുണേ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയുടെ ഫയലിംഗ് തീയതികൾ മാറിപ്പോകുന്നു.'), ('V', 'V', 'സ്നേഹേ, എപ്പോഴൊക്കെയാണ് പ്രധാന ഫയലിംഗ് തീയതികൾ വരുന്നത്?'), ('A', 'A', 'സെപ്റ്റംബർ 30-ന് AGM, 30 ദിവസത്തിൽ AOC-4, 60 ദിവസത്തിൽ MGT-7.'), ('V', 'wide', 'ക്യാലണ്ടറിൽ റിമൈൻഡർ സെറ്റ് ചെയ്തു വെക്കൂ.')],
 'ക്യാലണ്ടറിൽ ഈ\nമൂന്ന് തീയതി കുറിക്കൂ.', topics.CTAS['roc'][0], theme='tip',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾ സെപ്റ്റംബർ 30-ന് മുമ്പ് AGM നടത്തണം. തുടർന്ന് 30 ദിവസത്തിനകം AOC-4 ഉം 60 ദിവസത്തിനകം MGT-7 ഉം സമർപ്പിക്കണം. നിങ്ങളുടെ ഫയലിംഗ് ഡേറ്റുകൾ ഓർമ്മയുണ്ടോ?',
 cap_en='Private Limited companies must hold their AGM by 30 September, file AOC-4 within 30 days, and MGT-7 within 60 days. Keep your annual calendar marked. Do you track these dates?',
 cap_mg='Pvt Ltd company-kal September 30-nu mumbu AGM nadathanam. Thudarnnu 30 divasathinakam AOC-4 um 60 divasathinakam MGT-7 um submit cheyyanam. Ningalude filing dates ormayundo?')

toon('rcx12', 'nri_director', 'B', {'A': 'മനോജ്', 'B': 'അപ്പൂപ്പൻ'}, 'വിദേശത്തുള്ള ഡയറക്ടർ.\nKYC എങ്ങനെ\nകൃത്യമായി ചെയ്യും?', [('A', 'അപ്പൂപ്പാ, പുറത്തുളള ഡയറക്ടർമാർക്ക് KYC ചെയ്യേണ്ടതുണ്ടോ?'), ('B', 'മനോജ്, എല്ലാ ഡയറക്ടർമാരും സെപ്റ്റംബർ 30-ന് മുമ്പ് DIR-3 KYC പൂർത്തിയാക്കണം.'), ('A', 'മൂന്ന് വർഷം ഫയൽ ചെയ്യാതിരുന്നാൽ എന്താണ് സംഭവിക്കുക?'), ('B', 'തുടർച്ചയായി 3 വർഷം മുടങ്ങിയാൽ ഡയറക്ടർക്ക് 5 വർഷത്തേക്ക് വിലക്ക് വരാം.')],
 {'title': 'ഡയറക്ടർ കോംപ്ലയൻസ്', 'rows': [('DIR-3 KYC', 'സെപ്റ്റംബർ 30'), ('3 വർഷ വീഴ്ച', '5 വർഷം വിലക്ക്'), ('കമ്പനി അവസ്ഥ', 'സ്ട്രൈക്ക് ഓഫ് സാധ്യത')], 'total': ('ശ്രദ്ധിക്കുക', 'വിലക്ക് ഒഴിവാക്കൂ')},
 ['എല്ലാ ഡയറക്ടർമാരും സെപ്റ്റംബർ 30-ന് മുമ്പ് DIR-3 KYC ചെയ്യുക.', '3 വർഷം ഫയലിംഗ് മുടങ്ങിയാൽ ഡയറക്ടർക്ക് 5 വർഷത്തെ വിലക്ക് ലഭിക്കും.'],
 'KYC സമയത്ത് പൂർത്തിയാക്കൂ.\nഡയറക്ടർ വിലക്ക് ഒഴിവാക്കൂ.', topics.CTAS['roc'][0], mentor='B', series='മനോജിന്റെ ഉറങ്ങുന്ന കമ്പനി', ep=12, next='പുതിയ സീസൺ കാണാം', scene='office', theme='new',
 cap_ml='മനോജിന്റെ ഉറങ്ങുന്ന കമ്പനി, എപ്പിസോഡ് 12: വിദേശത്തുള്ള ഡയറക്ടർമാരുടെ KYC ഫയലിംഗും ഫയലിംഗ് മുടങ്ങിയാലുള്ള പ്രശ്നങ്ങളും ഈ എപ്പിസോഡിൽ ചർച്ച ചെയ്യുന്നു. സെപ്റ്റംബർ 30-ന് മുമ്പ് DIR-3 KYC ചെയ്യേണ്ടത് അത്യാവശ്യമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റിൽ എഴുതൂ. പുതിയ വിവരങ്ങൾക്കായി പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en='Manojinju Urangunna Company, episode 12: Grandfather explains the importance of DIR-3 KYC for directors and the consequences of non-compliance. Completing KYC before September 30 is crucial. Ask your queries in the comments. Follow the page for more updates.',
 cap_mg='Manojinte Urangunna Company, episode 12: Nadin purathulla director-maarudeyum DIR-3 KYC compliance kurichu appooppan parayunnu. September 30-nu mumbu KYC poorthiyaakkanam. Ningalude doubts commentil chodhikuu. Putiya episodes kaanan ippol thanne follow cheyyu.')


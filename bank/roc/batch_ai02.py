# roc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd034', 'llp_owner', 'A', 'beach', 'LLP എടുത്തവർ\nശ്രദ്ധിക്കേണ്ട രണ്ട്\nതീയതികൾ?', [('A', 'wide', 'നിഖിലേ, LLP നടത്തുന്നവർ ഏതെല്ലാം മാസങ്ങളിലാണ് ഫയലിംഗ് നടത്തേണ്ടത്?'), ('V', 'V', 'ദിവ്യേ, കമ്പനികളെപ്പോലെ സെപ്റ്റംബർ 30 ആണോ അവസാന തീയതി?'), ('A', 'A', 'LLP ഫോം 11 മെയ് 30-നും ഫോം 8 ഒക്ടോബർ 30-നും ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'വർഷാവസാന തീയതികൾ മുൻകൂട്ടി ഓർത്തു വെക്കുക.')],
 'LLP ഫയലിംഗ്\nകൃത്യമായി ചെയ്യുക', topics.CTAS['roc'][1], theme='faq',
 cap_ml='LLP ഉടമകൾ പ്രധാനമായും രണ്ട് തീയതികൾ ഓർക്കണം. മെയ് 30-ന് മുമ്പ് ഫോം 11-ഉം ഒക്ടോബർ 30-ന് മുമ്പ് ഫോം 8-ഉം ഫയൽ ചെയ്യണം. നിങ്ങളുടെ LLP ഫയലിംഗ് പൂർത്തിയാണോ?',
 cap_en='LLPs in India must file Form 11 by 30th May and Form 8 by 30th October every year. Keep these deadlines in mind. Is your LLP compliant?',
 cap_mg='LLP owner-maar May 30 matrum October 30 deadline-ukal orthu vekkanam. Kooduthal ariyaan comment cheyyoo.')

duo('rcd035', 'late_filer', 'B', 'library', 'ഫയലിംഗ് ഒരു ദിവസം\nവൈകിയാൽ എന്താണ്\nസംഭവിക്കുക?', [('A', 'wide', 'അനൂപേ, ROC ഫയലിംഗ് കുറച്ചു ദിവസം വൈകിയാൽ വലിയ പ്രശ്നമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നീട് ഒരുമിച്ച് ഫയൽ ചെയ്താൽ പോരേ?'), ('A', 'A', 'ഓരോ ദിവസത്തിനും പ്രതിദിന വൈകൽ നിരക്ക് കൂടും, ഇതിന് പരിധിയില്ല.'), ('V', 'wide', 'ദിവസം വൈകുംതോറും ബാധ്യത വർദ്ധിക്കും.')],
 'വൈകൽ നിരക്ക്\nകൂടാതെ നോക്കുക', topics.CTAS['roc'][0], theme='new',
 cap_ml='ROC ഫയലിംഗുകൾ വൈകുമ്പോൾ ഓരോ ദിവസത്തിനും ഓരോ ഫോമിനും വൻ തുക വൈകൽ നിരക്ക് വരും. ഇതിന് അപ്പർ ലിമിറ്റ് ഇല്ല. നിങ്ങളുടെ ഫയലിംഗുകൾ കൃത്യസമയത്ത് നടത്താറുണ്ടോ?',
 cap_en="Delaying ROC compliance incurs a daily late fee for each form without any maximum cap. Don't accumulate unnecessary compliance burdens. Do you file returns on time?",
 cap_mg='ROC filing vaikiyaal prathidina late fee varum. Deadline mariyaal panipattum. Samayathu file cheyyunno?')

duo('rcd036', 'nri_director', 'B', 'gym', 'വിദേശത്തിരിക്കുന്ന\nഡയറക്ടർമാർ ചെയ്യേണ്ട\nപ്രധാന കാര്യം?', [('A', 'wide', 'ജസ്റ്റിനേ, വിദേശത്തുള്ള ഡയറക്ടർമാർ വർഷത്തിൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'റിയാ, കമ്പനിയിൽ പ്രത്യേകം ബിസിനസ് ഒന്നുമില്ലെങ്കിലും ചെയ്യണമോ?'), ('A', 'A', 'എല്ലാ ഡയറക്ടർമാരും സെപ്റ്റംബർ 30-ന് മുമ്പ് DIR-3 KYC നൽകണം.'), ('V', 'wide', 'ബിസിനസ് ഇല്ലെങ്കിലും KYC പൂർത്തിയാക്കിയിരിക്കണം.')],
 'ഡയറക്ടർ KYC\nസെപ്റ്റംബർ 30-ന് മുമ്പ്', topics.CTAS['roc'][0], theme='faq',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയിലെ എല്ലാ ഡയറക്ടർമാരും സെപ്റ്റംബർ 30-ന് മുമ്പ് DIR-3 KYC പൂർത്തിയാക്കണം. NRI ഡയറക്ടർമാർക്കും ഇത് ബാധകമാണ്. നിങ്ങളുടെ KYC നൽകിയോ?',
 cap_en='Every director holding a DIN must complete DIR-3 KYC by 30th September every year, even for non-resident directors. Have you updated your KYC?',
 cap_mg='Ella director-maarum September 30-nu mumbu DIR-3 KYC cheyyanam. Gulf-il ulla director-maar idhu orthu vekkuka. Details-nu comment cheyyu.')

duo('rct037', 'dormant_company', 'B', 'home', '3 കാര്യം:\nപ്രവർത്തനമില്ലാത്ത\nകമ്പനികൾ ഓർക്കാൻ', [('A', 'wide', 'അരുണേ, കമ്പനിയിൽ ബിസിനസ് ഒന്നുമില്ലെങ്കിലും ഫയലിംഗ് നടത്തണോ?'), ('V', 'V', 'സ്നേഹേ, ഒൻപത് മാസമായി ഒരു ഇടപാടും നടന്നിട്ടില്ല.'), ('A', 'A', 'ബിസിനസ് ഇല്ലെങ്കിലും സെപ്റ്റംബർ 30-ന് മുമ്പ് AGM നടത്തുകയും ഫയൽ ചെയ്യുകയും വേണം.'), ('V', 'wide', 'AOC-4, MGT-7 ഫോമുകൾ കൃത്യമായി നൽകണം.')],
 'ബിസിനസ് ഇല്ലെങ്കിലും\nഫയലിംഗ് നിർബന്ധം', topics.CTAS['roc'][1], theme='tip',
 cap_ml='ബിസിനസ് പ്രവർത്തനങ്ങൾ നടന്നില്ലെങ്കിലും കമ്പനികൾ വർഷം തോറും ഫയലിംഗ് നടത്തണം. സെപ്റ്റംബർ 30-ന് മുമ്പ് AGM-ഉം അതിനുശേഷം AOC-4, MGT-7 ഫോമുകളും സമർപ്പിക്കണം. നിങ്ങളുടെ ഫയലിംഗ് സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Even if your company had zero transactions, annual ROC compliances like AGM, AOC-4, and MGT-7 are mandatory. Avoid severe non-compliance consequences. Got questions on compliance?',
 cap_mg='Business illekilum ROC annual filing nirbandhamanukal. AGM, AOC-4, MGT-7 samayathu file cheyyoo.')


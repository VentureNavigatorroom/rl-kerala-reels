# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd195', 'vendor_deal', 'B', 'rooftop', 'സപ്ലയർ സാധനം വൈകിച്ചാൽ നഷ്ടം ആര്\nവഹിക്കണം?', [('A', 'wide', 'ശ്യാമേ, കരാറിൽ ഡെലിവറി തീയതി കൃത്യമായി പറഞ്ഞിട്ടുണ്ടോ?'), ('V', 'V', 'ആര്യേ, വൈകിയാൽ ഉള്ള പിഴയെക്കുറിച്ച് അതിൽ ഉണ്ടാവണം.'), ('A', 'A', 'ഇത് സപ്ലയറുമായുള്ള തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('V', 'wide', 'വ്യക്തമായ നിബന്ധനകൾ വെച്ച് ഡീൽ ഉറപ്പിക്കുക.')],
 'ഡെലിവറി തീയതി\nകരാറിൽ ഉറപ്പാക്കുക', topics.CTAS['contract'][1], theme='new',
 cap_ml='സപ്ലയർ സാധനങ്ങൾ വൈകിപ്പിച്ചാൽ എന്തുചെയ്യും? കരാറിൽ ഈ വ്യവസ്ഥകൾ ചേർക്കുന്നത് എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='What happens when a vendor delays delivery? Check how to protect your business with clear vendor agreements.',
 cap_mg='Supplier sadhanam vaikippichaal enthucheyyum? Kararil ithu muthalukalil ezhuthuka.')

duo('kct196', 'freelance_service', 'B', 'home', '3 കാര്യം: ഫ്രീലാൻസ് കരാറിൽ എഴുതേണ്ടവ', [('A', 'wide', 'അരുണേ, ജോളിയുടെ വ്യാപ്തി വ്യക്തമായിരിക്കണം.'), ('V', 'V', 'സ്നേഹേ, പണം നൽകുന്ന രീതിയും സമയവും എഴുതുക.'), ('A', 'A', 'എക്സ്ട്രാ വർക്കിനുള്ള വ്യവസ്ഥകളും ഉൾപ്പെടുത്തുക.'), ('V', 'wide', 'ഇത് പിന്നീട് ഉണ്ടാകുന്ന തർക്കങ്ങൾ തടയും.')],
 'ഫ്രീലാൻസ് കരാർ\nകൃത്യമായി തയ്യാറാക്കുക', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസ് സേവനങ്ങൾ നൽകുമ്പോൾ കരാറിൽ ഉൾപ്പെടുത്തേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en='Three key things to include in every freelance service agreement to avoid payment delays and disputes.',
 cap_mg='Freelance service agreement-il urappayum undayirikkenda moonu karyangal ivide parayunnu.')

duo('kcd197', 'unpaid_dues', 'B', 'metro', 'പണം തരാതെ ക്ലയന്റ് മുങ്ങിയാൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'കിരണേ, ചാറ്റിൽ മാത്രം ഡീൽ ഉറപ്പിച്ചാൽ തെളിവ് കുറവാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഒപ്പിട്ട കരാർ ഉണ്ടെങ്കിൽ നിയമപരമായ സഹായം എളുപ്പമാകും.'), ('A', 'A', 'മെസ്സേജുകൾ തെളിവായി ഉപയോഗിക്കാം എങ്കിലും.'), ('V', 'wide', 'ലിഖിത കരാറാണ് എപ്പോഴും കൂടുതൽ സുരക്ഷിതം.')],
 'ലിഖിത കരാർ\nഎപ്പോഴും സുരക്ഷിതം', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ക്ലയന്റ് പണം തരാതെ മുങ്ങുമ്പോൾ ഒപ്പിട്ട കരാർ എത്രത്തോളം സഹായിക്കുമെന്ന് അറിയാമോ? അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='What can you do when payment is delayed without a signed agreement? Why written contracts matter.',
 cap_mg='Client panam tharathe mungumpol ezhithiya karar enthukondu mukhyamanuennu ariyu.')

duo('kcd198', 'client_deal', 'B', 'office', 'ബിസിനസ് കരാറുകളിൽ സ്റ്റാമ്പ് പേപ്പർ\nനിർബന്ധമോ?', [('A', 'wide', 'രാഹുലേ, കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം ചില വ്യവസ്ഥകളുണ്ട്.'), ('V', 'V', 'നേഹ, സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ കോടതിയിൽ തടസ്സപ്പെടാം.'), ('A', 'A', 'ഇ-സ്റ്റാമ്പിംഗ് സംവിധാനം ഇപ്പോൾ ലഭ്യമാണ്.'), ('V', 'wide', 'ഇത് നിയമപരമായി സാധുത ഉറപ്പാക്കാൻ സഹായിക്കും.')],
 'സ്റ്റാമ്പ് പേപ്പർ\nനിയമപരമായി ഉപയോഗിക്കുക', topics.CTAS['contract'][0], theme='new',
 cap_ml='ബിസിനസ് കരാറുകളിൽ സ്റ്റാമ്പ് പേപ്പറിന്റെ പ്രാധാന്യമെന്താണ്? ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why proper stamping matters for business contracts under the Kerala Stamp Act. Send this to a friend starting a business.',
 cap_mg='Business kararil stamp paper-inte pradhanyam enthanu? Ithu oru friend-inu ayachukodukku.')


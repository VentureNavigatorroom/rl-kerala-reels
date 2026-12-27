# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd167', 'dormant_company', 'B', 'office', 'ബിസിനസ് ഇല്ലെങ്കിലും ROC ഫയലിംഗ്\nവേണം', [('A', 'wide', 'രാഹുലേ, ഈ വർഷം കമ്പനിയിൽ ഒരു ഇടപാടും നടന്നിട്ടില്ല.'), ('V', 'V', 'നേഹ, പിന്നെ എന്തിനാണ് ഈ വർഷത്തെ ഫയലിംഗ്?'), ('A', 'A', 'ഇടപാട് ഇല്ലെങ്കിലും വാർഷിക റിപ്പോർട്ടുകൾ നൽകണം.'), ('V', 'wide', 'പ്രവർത്തനം ഇല്ലെങ്കിലും നിയമപരമായ കണക്കുകൾ സമർപ്പിക്കണം.')],
 'ബിസിനസ് പൂട്ടിയിട്ടില്ലെങ്കിൽ\nകണക്കുകൾ നൽകണം', topics.CTAS['roc'][0], theme='faq',
 cap_ml='ബിസിനസ് നടക്കാത്ത കമ്പനികൾക്കും വാർഷിക ഫയലിംഗ് നിർബന്ധമാണ്. പൂജ്യമായാലും കണക്കുകൾ നൽകണം. ഈ നിയമം അറിയാമോ?',
 cap_en='Dormant companies must still file their annual reports with the Registrar of Companies. Did you know this rule?',
 cap_mg='Bussiness nadakkatha companieskkum annual filing nirbandamanu. Poojyamayal kuda kanakku nalkanam.')

duo('rcd169', 'llp_owner', 'B', 'classroom', 'എൽ.എൽ.പിക്ക് ഫോം 11 ഉം ഫോം 8 ഉം', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ സ്ഥാപനം എൽ.എൽ.പി ആണ്.'), ('V', 'V', 'നിമ്മീ, കമ്പനിയെ പോലെ ഇതിനും ഫയലിംഗ് ഉണ്ടോ?'), ('A', 'A', 'മേയ് മുപ്പത്തിനകത്ത് ഫോം പതിനൊന്നും ഒക്ടോബർ മുപ്പത്തിനകത്ത് ഫോം എട്ടും നൽകണം.'), ('V', 'wide', 'വ്യക്തമായ തീയതികളിൽ ഈ ഫോമുകൾ സമർപ്പിക്കണം.')],
 'കൃത്യമായ തീയതികളിൽ\nഫോമുകൾ സമർപ്പിക്കുക', topics.CTAS['roc'][1], theme='faq',
 cap_ml='എൽ.എൽ.പി സ്ഥാപനങ്ങൾക്ക് ബാധകമായ പ്രധാന വാർഷിക ഫോമുകൾ ഏതൊക്കെയാണ്? കാലാവധി തെറ്റിക്കാതെ നൽകുക.',
 cap_en='LLP owners must file Form 11 and Form 8 within the stipulated deadlines every year.',
 cap_mg='LLP sthapanangalkku badhakamaya pradhana varshika formukal etokkeyanu? Kalavadhi thettikathe nalkuka.')

duo('rcd170', 'nri_director', 'B', 'home', 'വിദേശത്ത് ഇരിക്കുന്ന ഡയറക്ടർമാരുടെ\nകെ.വൈ.സി', [('A', 'wide', 'അരുണേ, ഞങ്ങളുടെ കമ്പനിയുടെ ഡയറക്ടർ വിദേശത്താണ്.'), ('V', 'V', 'സ്നേഹേ, അദ്ദേഹവും വാർഷിക കെ.വൈ.സി ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഓരോ ഡയറക്ടറും സെപ്റ്റംബർ മുപ്പത്തിനകം കെ.വൈ.സി പൂർത്തിയാക്കണം.'), ('V', 'wide', 'വിദേശത്താണെങ്കിലും ഈ നിയമം എല്ലാവർക്കും ബാധകമാണ്.')],
 'വിദേശത്തുള്ള ഡയറക്ടർമാരും\nകെ.വൈ.സി ചെയ്യണം', topics.CTAS['roc'][0], theme='new',
 cap_ml='പ്രവാസി ഡയറക്ടർമാർ നിർബന്ധമായും അറിഞ്ഞിരിക്കേണ്ട വാർഷിക കെ.വൈ.സി നിയമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='NRI directors must complete their annual KYC formalities on time. Here is what you need to know.',
 cap_mg='Pravasi directormaru nirbandamayi arinjirikkenda varshika KYC niyamangal entokkeyanu?')

duo('rcd171', 'dormant_company', 'B', 'metro', 'തുടർച്ചയായി മൂന്ന് വർഷം ഫയലിംഗ്\nചെയ്യാതിരുന്നാൽ', [('A', 'wide', 'കിരണേ, കഴിഞ്ഞ മൂന്ന് വർഷമായി കമ്പനിയുടെ കണക്കുകൾ നൽകിയില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഇനി എന്തെങ്കിലും ഗുരുതരമായ പ്രശ്നം വരുമോ?'), ('A', 'A', 'ഡയറക്ടർമാർക്ക് വിലക്ക് വരാം, കമ്പനിയുടെ രജിസ്ട്രേഷൻ റദ്ദാക്കാം.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ നേരിടേണ്ടി വരും.')],
 'തുടർച്ചയായ വീഴ്ചകൾ\nകമ്പനിയെ തകർക്കും', topics.CTAS['roc'][1], theme='crm',
 cap_ml='തുടർച്ചയായി മൂന്ന് വർഷം വാർഷിക രേഖകൾ സമർപ്പിക്കാതിരുന്നാൽ എന്ത് സംഭവിക്കും? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Failing to file returns for three consecutive years can lead to director disqualification and strike-off. Send this to a friend starting a shop.',
 cap_mg='Thudarchയായി moonu varsham varshika rekhakal samarpikkatirunnal enth sambavikkum? Share this with a friend starting a shop.')


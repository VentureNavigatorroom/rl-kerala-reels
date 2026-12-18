# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd038', 'student_interns', 'B', 'office', 'ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ എന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, ഇന്റേൺഷിപ്പ് ലെറ്റർ വെറുതെ ഒരു കഷണം പേപ്പർ അല്ല.'), ('V', 'V', 'നേഹ, അതെന്താ അതിൽ വലിയ കാര്യം?'), ('A', 'A', 'സമയം, സ്റ്റൈപെൻഡ്, പഠന പദ്ധതി, ജോലിയുടെ അവകാശം എല്ലാം വേണം.'), ('V', 'wide', 'കൃത്യമായ കത്തുകൾ നിയമപരമായ പ്രശ്നങ്ങൾ ഒഴിവാക്കും.')],
 'വ്യക്തമായ കരാർ വേണം\nതുടക്കത്തിൽ തന്നെ', topics.CTAS['intern'][0], theme='faq',
 cap_ml='ഇന്റേൺഷിപ്പ് ലെറ്റർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഇത് നിങ്ങളുടെ ബിസിനസിന് സുരക്ഷിതത്വമാണ്.',
 cap_en='Important details to include in an internship letter. Save this for your business.',
 cap_mg='Internship letter-il entokkeyundavanam. Safe aayirikkkaan ithu shradhikkuka.')

duo('ixt043', 'student_interns', 'B', 'home', '3 കാര്യം: ഇന്റേണുകളെ നിയമിക്കുമ്പോൾ!', [('A', 'wide', 'അരുണേ, ഇന്റേണുകളെ എടുക്കുമ്പോൾ മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'സ്നേഹേ, അതൊക്കെ എന്തൊക്കെയാണ് പെട്ടെന്ന് പറഞ്ഞു തരൂ.'), ('A', 'A', 'കരാർ, മെന്ററുടെ മേൽനോട്ടം, സമയപരിധി എന്നിവയാണ് പ്രധാനപ്പെട്ടത്.'), ('V', 'wide', 'ഇവ കൃത്യമായാൽ പിന്നീട് നിയമപ്രശ്നങ്ങൾ വരില്ല.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nബിസിനസ് നടത്തുക', topics.CTAS['intern'][0], theme='tip',
 cap_ml='ഇന്റേണുകളെ നിയമിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Three important things to know when hiring interns.',
 cap_mg='Interns-ne edukkuvane mmoonnu karyangal shradhikkuka.')

duo('ixd044', 'apprentice_trade', 'A', 'office', 'അപ്രന്റിസിനെ എടുക്കുമ്പോൾ കരാർ വേണോ?', [('A', 'wide', 'രാഹുലേ, വാക്കാൽ പറഞ്ഞാണ് നമ്മൾ അപ്രന്റിസിനെ ജോലിക്ക് എടുത്തത്.'), ('V', 'V', 'നേഹ, അങ്ങനെ വാക്കാൽ മാത്രം ചെയ്യുന്നത് നിയമപരമായി ശരിയാണോ?'), ('A', 'A', 'അപ്രന്റിസ്ഷിപ്പ് പോർട്ടൽ വഴി ഔദ്യോഗികമായി കരാർ രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള കരാർ ഇല്ലാതെ അപ്രന്റിസിനെ വെക്കരുത്.')],
 'പോർട്ടൽ രജിസ്ട്രേഷൻ വേണം\nകരാർ നിർബന്ധമാണ്', topics.CTAS['intern'][1], theme='new',
 cap_ml='അപ്രന്റിസ് നിയമനത്തിന് പോർട്ടൽ കരാർ എത്രത്തോളം പ്രധാനമാണ്?',
 cap_en='Why portal contracts are essential for apprentice hiring.',
 cap_mg='Apprentice appointment-nu portal contract ethra pradhaanam aanu.')


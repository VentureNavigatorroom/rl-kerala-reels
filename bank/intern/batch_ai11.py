# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd074', 'student_interns', 'A', 'office', 'ഇന്റേണിന് വെറുതെ ജോലി ചെയ്യിക്കാമോ?', [('A', 'wide', 'രാഹുലേ, നാല് മാസം കഴിഞ്ഞു; ഇന്റേൺ ഇപ്പോഴും ഫുൾടൈം ജോലി ചെയ്യുന്നു.'), ('V', 'V', 'നേഹ, സ്റ്റൈപെൻഡ് ഒന്നും കൊടുക്കുന്നില്ലല്ലോ, പിന്നെന്താ പ്രശ്നം?'), ('A', 'A', 'ഇങ്ങനെ ജോലി ചെയ്താൽ അത് നിയമപരമായി എംപ്ലോയ്മെന്റ് ആയി മാറും.'), ('V', 'wide', 'കൃത്യമായ സ്റ്റൈപെൻഡും ലെറ്ററും ഇല്ലാതെ ജോലി ചെയ്യിക്കരുത്.')],
 'ഇന്റേൺഷിപ്പ് നിയമങ്ങൾ\nപാലിക്കുക ഫ്രീ ലേബർ ഒഴിവാക്കുക', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേണുകളെ വെച്ച് ഫുൾടൈം ജോലി ചെയ്യിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important points to remember when engaging interns full time. Share this with your friends.',
 cap_mg='Interns vech fulltime joli cheyyikkumbo ശ്രദ്ധikkenda karyangal. Share cheyyu.')

duo('ixd077', 'college_letter', 'A', 'classroom', 'കോളേജിൽ നൽകേണ്ട സർട്ടിഫിക്കറ്റ്', [('A', 'wide', 'ആദർശേ, ഇന്റേൺഷിപ്പ് കഴിഞ്ഞു, കോളേജിൽ സർട്ടിഫിക്കറ്റ് കൊടുക്കണം.'), ('V', 'V', 'നിമ്മീ, ഏതൊക്കെ കാര്യങ്ങൾ സർട്ടിഫിക്കറ്റിൽ ഉണ്ടാകണം?'), ('A', 'A', 'പഠിച്ച കാലയളവും ചെയ്ത പ്രവൃത്തികളും കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('V', 'wide', 'മെന്ററുടെ ഒപ്പോടുകൂടിയ കത്ത് കോളേജിൽ സമർപ്പിക്കാം.')],
 'കൃത്യമായ സർട്ടിഫിക്കറ്റ് നൽകുക\nവിജയകരമായി പൂർത്തിയാക്കുക', topics.CTAS['intern'][0], theme='crm',
 cap_ml='കോളേജിൽ സമർപ്പിക്കേണ്ട ഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റിൽ എന്തൊക്കെ ഉണ്ടായിരിക്കണം?',
 cap_en='What should be included in the internship certificate submitted to college?',
 cap_mg='College-il samarpikkenda internship certificate-il enthokke undayirikkanam?')

duo('ixd078', 'intern_ip', 'A', 'home', 'ഇന്റേൺ ഉണ്ടാക്കിയ വർക്കിന്റെ ഉടമസ്ഥത\nആർക്ക്?', [('A', 'wide', 'അരുണേ, ഞങ്ങളുടെ ഇന്റേൺ ചെയ്ത പ്രോജക്ട് അവൻ പുറത്തു കൊടുത്തു.'), ('V', 'V', 'സ്നേഹേ, അവൻ ചെയ്തതല്ലേ, അവന് അതിൽ അവകാശമില്ലേ?'), ('A', 'A', 'ഇല്ല, സ്ഥാപനത്തിൽ ചെയ്യുബോൾ അതിന്റെ ഐപിയും കോൺഫിഡൻഷ്യാലിറ്റിയും കമ്പനിയുടേതാണ്.'), ('V', 'wide', 'ഇത് ആദ്യമേ തന്നെ കത്ത് വഴി ഉറപ്പിച്ചിരിക്കണം.')],
 'ഉടമസ്ഥത ഉറപ്പാക്കുക\nകരാർ കൃത്യമാക്കുക', topics.CTAS['intern'][0], theme='faq',
 cap_ml='ഇന്റേണുകൾ ചെയ്യുന്ന പ്രവൃത്തികളുടെ ഉടമസ്ഥത ആർക്കാണ്? കൂടുതൽ അറിയാൻ വായിക്കൂ.',
 cap_en='Who owns the work done by interns? Read to know more.',
 cap_mg='Interns cheyyunna pravruthikalude udamasthatha arkku aanu? Kooduthal ariyan vayikku.')

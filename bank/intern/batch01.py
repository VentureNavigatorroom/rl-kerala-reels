# intern batch 01 (1 Dec): 2 3D reels. Facts only from topics.FACTS_INTERN.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('ixd001', 'college_letter', 'A', 'office', 'കോളേജ് ചോദിച്ചു:\nഇന്റേൺഷിപ്പ്\nസർട്ടിഫിക്കറ്റ്', [('A', 'wide', 'രാഹുലേ, ഇന്റേൺ പോകുമ്പോൾ കോളേജിന് സർട്ടിഫിക്കറ്റ് വേണമെന്ന്. നമ്മൾ ഒന്നും എഴുതിയിട്ടില്ല.'), ('V', 'V', 'നേഹ, തുടക്കത്തിൽ ഇന്റേൺഷിപ്പ് ലെറ്റർ കൊടുത്തോ?'), ('A', 'A', 'ഇല്ല.'), ('V', 'V', 'തുടക്കത്തിൽ ലെറ്റർ: കാലാവധി, ജോലി, മെന്റർ. അവസാനം സർട്ടിഫിക്കറ്റ്: എന്ത് ചെയ്തു, എത്ര കാലം.'), ('A', 'wide', 'രണ്ടും കോളേജിനും അവർക്കും ഉപകാരം.'), ('V', 'wide', 'ആദ്യം മുതൽ എഴുതൂ.')],
 'ലെറ്റർ ആദ്യം,\nസർട്ടിഫിക്കറ്റ് അവസാനം', topics.CTA_INTERNSHIP, theme='faq',
 cap_ml='പല കോളേജുകളും ഇന്റേൺഷിപ്പ് ലെറ്ററും കമ്പ്ലീഷൻ സർട്ടിഫിക്കറ്റും ചോദിക്കും. തുടക്കത്തിൽ ലെറ്റർ: കാലാവധി, ജോലി, മെന്റർ. അവസാനം സർട്ടിഫിക്കറ്റ്: എന്ത് ചെയ്തു, എത്ര കാലം. നിങ്ങൾ ഇത് കൊടുക്കാറുണ്ടോ?',
 cap_en='Many colleges ask for an internship letter and a completion certificate. At the start: a letter with duration, work and mentor. At the end: a certificate saying what they did and for how long. Do you give these?',
 cap_mg='Pala college-ukalum internship letter-um completion certificate-um chodikkum. Thudakkathil letter: kaalaavadhi, joli, mentor. Avasaanam certificate: enthu cheythu, ethra kaalam. Ningal ithu kodukkaarundo?')

duo('ixd002', 'free_labour_trap', 'B', 'metro', 'ഇന്റേണിനെ\nരാത്രി വരെ\nഇരുത്തി', [('A', 'wide', 'കിരണേ, ലോഞ്ച് അടുത്തു. ഇന്റേണുകളെ രാത്രി വരെ ഇരുത്തി ജോലി ചെയ്യിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, അവർ പഠിക്കാൻ വന്നവരല്ലേ?'), ('A', 'A', 'അതെ, പക്ഷേ ആളില്ല.'), ('V', 'V', 'ആളില്ലെങ്കിൽ സ്റ്റാഫിനെ എടുക്കണം. ഇന്റേൺഷിപ്പ് ലെറ്ററിലെ സമയം പാലിക്കണം. ഇന്റേണുകൾ പഠിക്കാനാണ്.'), ('A', 'wide', 'അവർ നല്ല അനുഭവം പറഞ്ഞാൽ നമുക്കും നല്ലത്.'), ('V', 'wide', 'അതെ.')],
 'ഇന്റേൺ\nപഠിക്കാനാണ്', topics.CTA_INTERNSHIP, theme='faq',
 cap_ml='ആളില്ലാത്തപ്പോൾ ഇന്റേണുകളെക്കൊണ്ട് സ്റ്റാഫിന്റെ ജോലി ചെയ്യിക്കരുത്. ഇന്റേൺഷിപ്പ് ലെറ്ററിലെ സമയവും പഠന പ്ലാനും പാലിക്കൂ. ജോലിക്ക് ആള് വേണമെങ്കിൽ സ്റ്റാഫിനെ എടുക്കൂ. നിങ്ങളുടെ ഇന്റേണുകൾ എന്ത് പഠിക്കുന്നു?',
 cap_en="Don't make interns do staff work when you're short-handed. Stick to the hours and learning plan in the internship letter, and hire staff if you need more hands. What are your interns learning?",
 cap_mg='Aalillaathappol internukalekkondu staff-inte joli cheyyikkaruthu. Internship letter-ile samayavum padana plan-um paalikku. Jolikku aalu venamenkil staff-ine edukku. Ningalude internukal enthu padikkunnu?')

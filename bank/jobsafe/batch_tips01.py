# jobsafe tips 01 (2 Dec, 00:17 slot): tip reels, theme="tip". Facts only from topics.FACTS_JOBSAFE. 1 employer, 1 job seeker.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('jst001', 'employer_fix', 'A', 'home', 'PF അടച്ചോ എന്ന്\nസ്റ്റാഫ്\nചോദിക്കുന്നു', [
 ('V', 'V', 'അനുപമേ, സ്റ്റാഫ് PF അടച്ചോ എന്ന് ഇടയ്ക്കിടെ ചോദിക്കുന്നു.'),
 ('A', 'A', 'ജോബിനേ, എല്ലാ മാസവും ഒരേ തീയതിയിൽ അടച്ച് ശമ്പള സ്ലിപ്പിനൊപ്പം പറയ്. UAN വെച്ച് അവർക്ക് പാസ്ബുക്കിൽ കാണാം.'),
 ('V', 'V', 'UAN എന്നാൽ?'),
 ('A', 'A', 'ഓരോ ജീവനക്കാരന്റെയും സ്ഥിരം PF നമ്പർ. ജോലി മാറിയാലും അത് തന്നെ.'),
 ('V', 'wide', 'ഒരു തീയതി, ചോദ്യം തീരും.'),
 ('A', 'wide', 'വിശ്വാസം കൂടും.')],
 'ഒരു തീയതി,\nചോദ്യം തീരും', topics.CTA_PFCHECK, theme='tip',
 cap_ml='എല്ലാ മാസവും ഒരേ തീയതിയിൽ PF അടച്ച് സ്റ്റാഫിനെ അറിയിക്കുക. UAN (ഓരോരുത്തരുടെയും സ്ഥിരം PF നമ്പർ) വെച്ച് അവർക്ക് EPFO പാസ്ബുക്കിൽ കാണാം. നിങ്ങൾക്ക് ഒരു നിശ്ചിത തീയതി ഉണ്ടോ?',
 cap_en="Deposit PF on the same date every month and tell your staff. With their UAN (each person's permanent PF number) they can see it in the EPFO passbook. Do you have a fixed date?",
 cap_mg='Ella maasavum ore theeyathiyil PF adachu staff-ne ariyikkuka. UAN (ororutharudeyum sthiram PF number) vechu avarkku EPFO passbook-il kaanaam. Ningalkku oru nishchitha theeyathi undo?')

duo('jst002', 'job_seeker', 'B', 'gym', 'PF കാണാനില്ല.\nആരോട്\nപറയും?', [
 ('A', 'wide', 'നിതിനേ, മൂന്ന് മാസത്തെ PF പാസ്ബുക്കിൽ കാണുന്നില്ല.'),
 ('V', 'V', 'സ്നേഹേ, ആദ്യം HR-നോട് മര്യാദയോടെ എഴുതി ചോദിക്ക്. ചിലപ്പോൾ വൈകിയതാകാം.'),
 ('A', 'A', 'എന്നിട്ടും ശരിയായില്ലെങ്കിൽ?'),
 ('V', 'V', 'EPFO-യുടെ ഓൺലൈൻ പരാതി പോർട്ടലിൽ പരാതി കൊടുക്കാം. സ്ലിപ്പുകൾ സൂക്ഷിക്ക്.'),
 ('A', 'wide', 'ആദ്യം ചോദ്യം, പിന്നെ പരാതി.'),
 ('V', 'wide', 'ശരി ക്രമം.')],
 'ആദ്യം ചോദ്യം,\nപിന്നെ പരാതി', topics.CTA_PFCHECK, theme='tip',
 cap_ml='PF പാസ്ബുക്കിൽ മാസങ്ങൾ കാണുന്നില്ലെങ്കിൽ ആദ്യം HR-നോട് എഴുതി ചോദിക്കുക. ശരിയായില്ലെങ്കിൽ EPFO-യുടെ പരാതി പോർട്ടലായ EPFiGMS-ൽ പരാതി നൽകാം. ശമ്പള സ്ലിപ്പുകൾ സൂക്ഷിക്കുക. നിങ്ങൾ പാസ്ബുക്ക് നോക്കാറുണ്ടോ?',
 cap_en="If months are missing in your PF passbook, first ask HR in writing. If it isn't fixed, you can complain on EPFO's grievance portal, EPFiGMS. Keep your pay slips. Do you check your passbook?",
 cap_mg='PF passbook-il maasangal kaanunnillenkil aadyam HR-nodu ezhuthi chodikkuka. Shariyaayillenkil EPFO-yude paraathi portal aaya EPFiGMS-il paraathi nalkaam. Shambala slip-ukal sookshikkuka. Ningal passbook nokkaarundo?')

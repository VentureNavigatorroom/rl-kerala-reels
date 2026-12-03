# intern batch 05 (4 Dec, 04:17 refill): 5 3D reels, SHORT format (3 Dec rule). New situations for CURRICULUM intern angles
# 2 (not free labour / not a stand-in for staff), 5 (certificates only for real work), 6 (learning plan around exams), 9 (stipend
# written: how much, when, how), 11 (mistakes). Facts only from topics.FACTS_INTERN. Never promise jobs or stipend support; no
# prescribed stipend amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

# faq (angle 6): the intern has exams next week but is told to come in every day
duo("ixd019", "student_interns", "A", "classroom", "അടുത്ത ആഴ്ച പരീക്ഷ.\nഇന്റേൺ ഇപ്പോഴും ഓഫീസിൽ", [
 ("A","wide","ആദർശേ, നമ്മുടെ ഇന്റേണിന് അടുത്ത ആഴ്ച പരീക്ഷ. എന്നിട്ടും ദിവസവും വരാൻ പറഞ്ഞു."),
 ("V","V","നിമ്മീ, ഇന്റേൺഷിപ്പ് പഠനമാണ്. ലെറ്ററിലെ സമയം നോക്ക്, പരീക്ഷാ ദിവസങ്ങൾ ഒഴിവാക്ക്."),
 ("A","A","ശരി. ആ ആഴ്ച വീട്ടിലിരുന്ന് ചെയ്യാവുന്ന ഒരു ചെറിയ റീഡിംഗ് മാത്രം."),
 ("V","wide","ഇന്റേൺ ആദ്യം വിദ്യാർത്ഥിയാണ്.")],
 "ഇന്റേൺ ആദ്യം\nവിദ്യാർത്ഥിയാണ്", topics.CTA_INTERNSHIP, theme="faq",
 cap_ml="വിദ്യാർത്ഥി ഇന്റേണിന് പരീക്ഷ വരുമ്പോൾ ഇന്റേൺഷിപ്പ് ലെറ്ററിലെ സമയവും പഠന പ്ലാനും (എന്ത് പഠിക്കും, ആര് പഠിപ്പിക്കും) അതിനനുസരിച്ച് മാറ്റുക. ഇന്റേൺഷിപ്പ് പഠനത്തിനാണ്, കോളേജിനെ മറികടക്കാനല്ല. വിദ്യാർത്ഥി ഇന്റേൺസുള്ള ഒരാൾക്ക് അയക്കൂ.",
 cap_en="When a student intern has exams, adjust the hours in the internship letter and the learning plan (what they will learn and who teaches them). An internship is for learning, not to push college aside. Send this to someone who takes student interns.",
 cap_mg="Vidyaarthi intern-inu pareeksha varumbol internship letter-ile samayavum padana plan-um (enthu padikkum, aaru padippikkum) athinanusarichu maattuka. Internship padanathinaanu, college-ine marikadakkaanalla. Vidyaarthi interns-ulla oraalkku ayakkoo.")

# new (angle 2 + 11): the intern is left alone at the cash counter at lunch
duo("ixd020", "free_labour_trap", "B", "juiceshop", "ഉച്ചയ്ക്ക് ഇന്റേൺ\nഒറ്റയ്ക്ക് ക്യാഷ് കൗണ്ടറിൽ", [
 ("A","wide","നൗഷാദേ, ഉച്ചയ്ക്ക് ഞാൻ പുറത്ത് പോകുമ്പോൾ ഇന്റേണിനെ ക്യാഷ് കൗണ്ടറിൽ ഇരുത്തും."),
 ("V","V","റസിയാ, അത് പഠനമല്ല, സ്റ്റാഫിന്റെ ഉത്തരവാദിത്തമാണ്. കണക്ക് തെറ്റിയാൽ ആര്?"),
 ("A","A","ശരി. കൗണ്ടർ പഠിക്കുന്നത് മെന്റർ കൂടെയുള്ളപ്പോൾ മാത്രം."),
 ("V","wide","പഠിപ്പിക്കാനാണ്, പകരം നിർത്താനല്ല.")],
 "പഠിപ്പിക്കാനാണ്,\nപകരം നിർത്താനല്ല", topics.CTA_INTERNSHIP, theme="new",
 cap_ml="ഇന്റേണിനെ സ്റ്റാഫിന് പകരം ഒറ്റയ്ക്ക് നിർത്തിയാൽ അത് പഠനമല്ല, സൗജന്യ ജോലിയാണ്; തെറ്റ് വന്നാൽ ഇന്റേണിനും കടയ്ക്കും പ്രശ്നം. പുതിയ ജോലികൾ മെന്റർ (ഇന്റേണിനെ പഠിപ്പിക്കാൻ ചുമതലയുള്ള ആൾ) കൂടെയുള്ളപ്പോൾ മാത്രം. നിങ്ങളുടെ ഇന്റേൺ ഒറ്റയ്ക്ക് എന്തൊക്കെ ചെയ്യുന്നു?",
 cap_en="Leaving an intern alone in place of staff is not learning, it is free labour, and a mistake hurts both the intern and the shop. New tasks only with the mentor (the person responsible for teaching the intern) beside them. What does your intern do alone?",
 cap_mg="Intern-ine staff-inu pakaram ottaykku nirtthiyaal athu padanamalla, saujanya joliyaanu; thettu vannaal intern-inum kadaykkum prashnam. Puthiya jolikal mentor (intern-ine padippikkaan chumathalayulla aal) koodeyullappol maathram. Ningalude intern ottaykku enthokke cheyyunnu?")

# faq (angle 5 + 11): a student asks for a certificate without doing the internship
duo("ixd021", "college_letter", "A", "hostel", "\"ഇന്റേൺഷിപ്പ് വേണ്ട,\nസർട്ടിഫിക്കറ്റ് മതി\"", [
 ("A","wide","സഞ്ജൂ, ഒരു കുട്ടി ചോദിക്കുന്നു, വരാതെ ഒരു ഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റ് തരുമോ എന്ന്."),
 ("V","V","അലീനാ, വേണ്ട. സർട്ടിഫിക്കറ്റ് ചെയ്ത ജോലിയുടെ രേഖയാണ്. ചെയ്യാത്തത് എഴുതരുത്."),
 ("A","A","ശരി. വേണമെങ്കിൽ ചെറുതെങ്കിലും ശരിക്കുള്ള ഒരു ഇന്റേൺഷിപ്പ് ചെയ്യട്ടെ."),
 ("V","wide","ഒപ്പിട്ട കടലാസ് സത്യം പറയണം.")],
 "ചെയ്ത ജോലി മാത്രം\nസർട്ടിഫിക്കറ്റിൽ", topics.CTA_INTERNSHIP, theme="faq",
 cap_ml="കോളേജുകൾ പലപ്പോഴും ഇന്റേൺഷിപ്പ് ലെറ്ററും സർട്ടിഫിക്കറ്റും ചോദിക്കും. സർട്ടിഫിക്കറ്റ് ചെയ്ത ജോലിയുടെ രേഖയാണ്: കാലാവധി, ചെയ്ത ജോലി, മെന്റർ. ചെയ്യാത്ത ഇന്റേൺഷിപ്പിന് സർട്ടിഫിക്കറ്റ് കൊടുക്കരുത്; ഒരു ചെറിയ ശരിക്കുള്ള ഇന്റേൺഷിപ്പ് നല്ലത്. ഇങ്ങനെ ഒരു അപേക്ഷ കിട്ടിയിട്ടുണ്ടോ?",
 cap_en="Colleges often ask for an internship letter and certificate. A certificate is a record of real work: the period, the work done, the mentor. Never issue one for an internship that did not happen; a short real internship is better. Have you had a request like this?",
 cap_mg="College-ukal palappozhum internship letter-um certificate-um chodikkum. Certificate cheytha joliyude rekhayaanu: kaalaavadhi, cheytha joli, mentor. Cheyyaattha internship-inu certificate kodukkaruthu; oru cheriya sharikkulla internship nallathu. Ingane oru apeksha kittiyittundo?")

# new (angle 2): an event company runs on interns every three months, with no staff
duo("ixd022", "free_labour_trap", "B", "weddinghall", "ഓരോ മൂന്ന് മാസവും\nപുതിയ ഇന്റേൺസ്. സ്റ്റാഫില്ല", [
 ("A","wide","ശരത്തേ, ഇവന്റ് ടീമിൽ സ്റ്റാഫ് വേണ്ട. ഓരോ മൂന്ന് മാസവും പുതിയ ഇന്റേൺസ് മതി."),
 ("V","V","കാവ്യേ, സ്ഥിരം ഫുൾടൈം പണി ചെയ്യുന്ന 'ഇന്റേൺ' ജോലിക്കാരനായി കണക്കാക്കപ്പെടാം."),
 ("A","A","അപ്പോൾ സ്ഥിരം പണിക്ക് സ്റ്റാഫ്. പഠിക്കാൻ വരുന്നവർക്ക് മാത്രം ഇന്റേൺഷിപ്പ്."),
 ("V","wide","സ്ഥിരം പണിക്ക് സ്ഥിരം ആള്.")],
 "സ്ഥിരം പണിക്ക്\nസ്ഥിരം ആള്", topics.CTA_INTERNSHIP, theme="new",
 cap_ml="ബിസിനസ് മുഴുവൻ ഇന്റേൺസിനെ വെച്ച് ഓടിക്കുന്നത് അപകടമാണ്: ദീർഘകാലം ഫുൾടൈം സ്ഥിരം ജോലി ചെയ്യുന്ന 'ഇന്റേൺ' ജോലിക്കാരനായി കണക്കാക്കപ്പെടാം. സ്ഥിരം പണിക്ക് സ്റ്റാഫിനെ എടുക്കൂ, ന്യായമായ ശമ്പളം കൊടുക്കൂ; ഇന്റേൺഷിപ്പ് പഠനത്തിന്. ഇവന്റ് ബിസിനസ് നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Running a business on interns alone is risky: an 'intern' doing long, full-time, regular work can be treated as an employee. Hire staff for regular work and pay fairly; keep internships for learning. Send this to someone running an events business.",
 cap_mg="Business muzhuvan interns-ine vechu odikkunnathu apakadamaanu: deerghakaalam fulltime sthiram joli cheyyunna 'intern' jolikkaaranaayi kanakkaakkappedaam. Sthiram panikku staff-ine edukkoo, nyaayamaaya shambalam kodukkoo; internship padanathinu. Event business nadathunna oraalkku ayakkoo.")

# new (angle 9): the intern does not know when the stipend comes
duo("ixd023", "student_interns", "A", "garage", "സ്റ്റൈപെൻഡ് എന്ന് കിട്ടും?\nഇന്റേണിന് അറിയില്ല", [
 ("A","wide","ജിതിനേ, ഇന്റേൺ മടിച്ചുമടിച്ച് ചോദിച്ചു, സ്റ്റൈപെൻഡ് എന്നാണ് കിട്ടുക എന്ന്."),
 ("V","V","ഐശ്വര്യേ, ലെറ്ററിൽ സ്റ്റൈപെൻഡ് ഉണ്ട്, തീയതി ഇല്ല. എത്ര, എന്ന്, എങ്ങനെ എന്ന് എഴുത്."),
 ("A","A","ശരി. ബാങ്ക് വഴി, എല്ലാ മാസവും ഒരേ തീയതിക്ക്."),
 ("V","wide","ചോദിക്കേണ്ടി വരരുത്.")],
 "ചോദിക്കും മുമ്പ്\nഎഴുതി വെക്കൂ", topics.CTA_INTERNSHIP, theme="new",
 cap_ml="സ്റ്റൈപെൻഡ് (ഇന്റേണിന് കൊടുക്കുന്ന പഠന സഹായ തുക) ഉണ്ടെങ്കിൽ ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ എത്ര, ഏത് തീയതിക്ക്, എങ്ങനെ (ബാങ്ക് വഴി) എന്ന് എഴുതുക. ഇന്റേൺ മടിച്ച് ചോദിക്കേണ്ടി വരരുത്. നിങ്ങളുടെ ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ ഇത് ഉണ്ടോ?",
 cap_en="If you pay a stipend (the support amount an intern gets), write in the internship letter how much, on which date and how (by bank transfer). An intern should never have to ask awkwardly. Does your internship letter say this?",
 cap_mg="Stipend (intern-inu kodukkunna padana sahaaya thuka) undenkil internship letter-il ethra, ethu theeyathikku, engane (bank vazhi) ennu ezhuthuka. Intern madichu chodikkendi vararuthu. Ningalude internship letter-il ithu undo?")

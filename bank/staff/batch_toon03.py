# staff toon 03 (4 Dec, 08:17 refill, helper B): "സുമയ്യയുടെ ആദ്യ ടീം" eps 7-8, SHORT format (max 4 lines).
# ep7 the unstamped staff agreement (angle 9; the unstamped-agreement fact is from topics.FACTS_CLAUSE); ep8 name what is confidential (angle 4).
# Facts only from topics.FACTS_STAFF / FACTS_CLAUSE. Never promise a clause will be enforced; no stamp duty amounts, salary figures or prices; disputes to a labour-law professional.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "സുമയ്യയുടെ ആദ്യ ടീം"

toon("sax07", "first_hire", "A", {"A": "സുമയ്യ", "B": "ഉമ്മൂമ്മ", "C": "ഷഹാന"}, "\"സ്റ്റാമ്പ് ഇല്ലെങ്കിൽ\nകരാർ വെറും കടലാസ്\"\nശരിയാണോ?", [
 ("A", "ഉമ്മൂമ്മാ, സ്റ്റോർ മാനേജറുടെ കരാർ വെറും പേപ്പറിൽ. അത് വെറും കടലാസാണെന്ന് ഒരാൾ പറഞ്ഞു."),
 ("B", "അസാധു അല്ല മോളേ. പക്ഷേ ഡ്യൂട്ടിയും പിഴയും അടയ്ക്കും വരെ കോടതി അത് തെളിവായി എടുക്കില്ല."),
 ("C", "ഇത്താ, അപ്പോ എന്റെ കരാറും സ്റ്റാമ്പ് ചെയ്യണോ?"),
 ("B", "ഒപ്പിടുമ്പോൾ തന്നെ ശരിയായി സ്റ്റാമ്പ് ചെയ്യുക. കേരളത്തിൽ ഇ-സ്റ്റാമ്പിംഗ് ഉണ്ട്.")],
 dict(title="സ്റ്റാഫ് കരാറും സ്റ്റാമ്പും", rows=[("സ്റ്റാമ്പ് ഇല്ലാത്ത കരാർ", "അസാധു അല്ല"), ("തർക്കം വന്നാൽ", "ഡ്യൂട്ടിയും പിഴയും ആദ്യം"), ("എളുപ്പ വഴി", "ഇ-സ്റ്റാമ്പിംഗ്")], total=("എപ്പോൾ", "ഒപ്പിടുന്ന ദിവസം")),
 ["ഒപ്പിനൊപ്പം സ്റ്റാമ്പും.", "എത്ര ഡ്യൂട്ടി എന്ന് ഒരു വിദഗ്ധനോട് ചോദിക്കുക."],
 "സ്റ്റാമ്പ് ഒപ്പിന്റെ\nകൂടെ തന്നെ", topics.CTA_STAFF, mentor="B", series=SER, ep=7, next="ബൊട്ടീക്കിന്റെ രഹസ്യ ലിസ്റ്റ്", scene="office", theme="faq",
 cap_ml="സ്റ്റാമ്പ് ഇല്ലാത്ത സ്റ്റാഫ് കരാർ അസാധു അല്ല; പക്ഷേ തർക്കം വന്നാൽ ഡ്യൂട്ടിയും പിഴയും അടയ്ക്കും വരെ കോടതി അത് തെളിവായി സ്വീകരിക്കില്ല. ഒപ്പിടുന്ന ദിവസം തന്നെ ശരിയായി സ്റ്റാമ്പ് ചെയ്യുക; കേരളത്തിൽ ഇ-സ്റ്റാമ്പിംഗ് ഉണ്ട്. ഷോപ്സ് ആൻഡ് എസ്റ്റാബ്ലിഷ്മെന്റ് രജിസ്ട്രേഷനും പിഎഫ് / ഇഎസ്ഐ നിയമങ്ങളും വേറെയാണ്. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ സ്റ്റാഫ് കരാർ സ്റ്റാമ്പ് ചെയ്തോ?",
 cap_en="An unstamped staff agreement isn't void, but if there's a dispute a court won't admit it as evidence until the duty and a penalty are paid. Stamp it properly on the day you sign; Kerala offers e-stamping. Shops and Establishments registration and PF / ESI rules apply separately. General information only. Is your staff agreement stamped?",
 cap_mg="Stamp illaattha staff karaar asaadhu alla; pakshe tharkkam vannaal duty-um pizhayum adaykkum vare kodathi athu theliyaayi sweekarikkilla. Oppidunna divasam thanne shariyaayi stamp cheyyuka; Keralatthil e-stamping undu. Shops and Establishments registration-um PF / ESI niyamangalum vereyaanu. Pothuvaaya vivaram maathram. Ningalude staff karaar stamp cheytho?")

toon("sax08", "tech_team", "B", {"A": "സുമയ്യ", "B": "ഉമ്മൂമ്മ", "C": "ഷഹാന"}, "\"കമ്പനി രഹസ്യം\nസൂക്ഷിക്കണം\"\nഏത് രഹസ്യം?", [
 ("A", "ഉമ്മൂമ്മാ, പുതിയ സ്റ്റാഫിന്റെ ലെറ്ററിൽ \"രഹസ്യങ്ങൾ സൂക്ഷിക്കണം\" എന്ന് ഒറ്റ വരി."),
 ("B", "രഹസ്യം പേരെടുത്ത് എഴുത് മോളേ: ഡിസൈൻ സ്കെച്ച്, നെയ്ത്തുകാരുടെ ലിസ്റ്റ്, കസ്റ്റമർ നമ്പർ."),
 ("C", "എത്ര കാലം സൂക്ഷിക്കണം എന്നും എഴുതണോ ഇത്താ?"),
 ("B", "അതും എഴുത്. പോകുമ്പോൾ ഫയലും ഫോണിലെ ലിസ്റ്റും തിരികെ എന്നും ലെറ്ററിൽ വേണം.")],
 dict(title="രഹസ്യ വരി", rows=[("എന്ത്", "പേരെടുത്ത് എഴുതുക"), ("എത്ര കാലം", "എഴുതുക"), ("പോകുമ്പോൾ", "ഫയലും ഡാറ്റയും തിരികെ")], total=("ഒറ്റ വരി", "പോരാ")),
 ["പേരില്ലാത്ത രഹസ്യം കാക്കാൻ പാടാണ്.", "പോയ ശേഷമുള്ള നോൺ-കോംപീറ്റ് അല്ല, രഹസ്യ വരിയാണ് സംരക്ഷണം."],
 "രഹസ്യത്തിന്\nപേര് വേണം", topics.CTA_OFFERLETTER, mentor="B", series=SER, ep=8, next="പോയ സ്റ്റാഫിന്റെ വക്കീൽ നോട്ടീസ്", scene="shop", theme="faq",
 cap_ml="അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ \"കമ്പനി രഹസ്യങ്ങൾ സൂക്ഷിക്കണം\" എന്ന ഒറ്റ വരി പോരാ. ഏതൊക്കെയാണ് രഹസ്യം (ഡിസൈനുകൾ, സപ്ലയർ ലിസ്റ്റ്, കസ്റ്റമർ വിവരങ്ങൾ) എന്ന് പേരെടുത്ത് എഴുതുക, എത്ര കാലം എന്നും പോകുമ്പോൾ ഫയലും ഡാറ്റയും തിരികെ നൽകണം എന്നും ചേർക്കുക. ജോലി കഴിഞ്ഞുള്ള നോൺ-കോംപീറ്റ് പൊതുവെ സാധുവല്ലാത്തതിനാൽ രഹസ്യ വരിയും ഐപി കൈമാറ്റവുമാണ് സംരക്ഷണം. നിങ്ങളുടെ ലെറ്ററിൽ ഇത് എങ്ങനെ?",
 cap_en="One line saying 'keep company secrets' isn't enough in an appointment letter. Name what is confidential (designs, supplier list, customer details), for how long, and that files and data are returned on exit. Post-employment non-competes are generally void, so confidentiality and IP assignment are your protection. How does your letter put it?",
 cap_mg="Appointment letter-il \"company rahasyangal sookshikkanam\" enna otta vari poraa. Ethokkeyaanu rahasyam (design-ukal, supplier list, customer vivarangal) ennu peredutthu ezhuthuka, ethra kaalam ennum pokumbol file-um data-yum thirike nalkanam ennum cherkkuka. Joli kazhinjulla non-compete pothuve saadhuvallaatthathinaal rahasya variyum IP kaimaattavumaanu samrakshanam. Ningalude letter-il ithu engane?")

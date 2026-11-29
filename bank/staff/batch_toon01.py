# staff toon 01 (29 Nov): 2D story series "സുമയ്യയുടെ ആദ്യ ടീം", eps 1-4. Facts only from topics.FACTS_STAFF. Never promise a clause will be enforced; no salary figures, stamp duty amounts or prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_STAFF, CTA_OFFERLETTER = topics.CTA_STAFF, topics.CTA_OFFERLETTER
SER = "സുമയ്യയുടെ ആദ്യ ടീം"

toon("sax01", "first_hire", "A", {"A": "സുമയ്യ", "B": "ഉമ്മൂമ്മ", "C": "ഷഹാന"}, "ആദ്യ ജീവനക്കാരി.\nഓഫർ ഒരു\nവാട്സ്ആപ്പ് മെസേജ്", [
 ("A", "ഉമ്മൂമ്മാ, ബൊട്ടീക്കിലേക്ക് ആദ്യ സ്റ്റാഫിനെ എടുത്തു! ജോയിൻ ചെയ്യാൻ വാട്സ്ആപ്പിൽ ഒരു മെസേജ് അയച്ചു."),
 ("C", "അത് മതിയല്ലോ ഇത്താ. എല്ലാരും അങ്ങനെയല്ലേ ചെയ്യുന്നത്?"),
 ("B", "പോരാ മോളേ. പുതിയ ലേബർ കോഡുകൾ പ്രകാരം ജീവനക്കാർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണം."),
 ("A", "അതിൽ എന്തൊക്കെ എഴുതണം?"),
 ("B", "ജോലി, ശമ്പളം, ജോലി സമയം, ലീവ്, പ്രൊബേഷൻ, നോട്ടീസ് കാലം. തുടക്കത്തിൽ തന്നെ വ്യക്തമായാൽ പിന്നെ തർക്കം കുറയും.")],
 dict(title="ആദ്യ സ്റ്റാഫ്", rows=[("വാട്സ്ആപ്പ് മെസേജ്", "പോരാ"), ("അപ്പോയിന്റ്മെന്റ് ലെറ്റർ", "നിർബന്ധം"), ("ജോലി, ശമ്പളം, നോട്ടീസ്", "എഴുതണം")], total=("ആദ്യ ദിവസം", "ലെറ്റർ കയ്യിൽ")),
 ["ജോയിൻ ചെയ്യുന്ന ദിവസം ലെറ്റർ കൊടുക്കുക.", "ഒരു കോപ്പി ഒപ്പിട്ട് തിരിച്ചുവാങ്ങുക."],
 "മെസേജ് ഓഫർ അല്ല,\nലെറ്റർ വേണം", CTA_OFFERLETTER, mentor="B", series=SER, ep=1, next="ട്രെയിനിംഗ് ബോണ്ട് എഴുതിക്കണോ?", scene="shop", theme="faq",
 cap_ml="ആദ്യ ജീവനക്കാരിക്ക് വാട്സ്ആപ്പ് മെസേജ് പോരാ. ലേബർ കോഡുകൾ പ്രകാരം അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണം: ജോലി, ശമ്പളം, സമയം, ലീവ്, പ്രൊബേഷൻ, നോട്ടീസ് കാലം. നിങ്ങളുടെ സ്റ്റാഫിന് ലെറ്റർ കൊടുത്തോ?",
 cap_en="Sumayya hired her first boutique staff with a WhatsApp message. Under the Labour Codes, employers must give appointment letters: role, pay, hours, leave, probation and notice period. Did your staff get one?",
 cap_mg="Aadya jeevanakkaarikku WhatsApp message poraa. Labour Codes prakaaram appointment letter kodukkanam: joli, shambalam, samayam, leave, probation, notice kaalam. Ningalude staff-inu letter koduttho?")

toon("sax02", "training_bond", "B", {"A": "സുമയ്യ", "B": "ഉമ്മൂമ്മ"}, "\"ഒരു വർഷത്തിനുള്ളിൽ\nപോയാൽ വലിയ\nതുക അടയ്ക്കണം\"", [
 ("A", "ഉമ്മൂമ്മാ, പുതിയ ഡിസൈനറെ ഞാൻ ചെലവേറിയ കോഴ്സിന് അയക്കുന്നു. പോയാൽ വലിയ തുക അടയ്ക്കണം എന്ന് ബോണ്ട് എഴുതാം."),
 ("B", "അങ്ങനെ എഴുതിയ തുക മുഴുവൻ താനേ കിട്ടില്ല മോളേ. കോടതി അനുവദിക്കുന്നത് ന്യായമായ നഷ്ടപരിഹാരം മാത്രം."),
 ("A", "ന്യായമായത് എന്നാൽ?"),
 ("B", "ഉദാഹരണത്തിന് ആ ട്രെയിനിംഗിന് ശരിക്കും ചെലവായ തുക. അതിന്റെ ബില്ലും കണക്കും സൂക്ഷിക്കണം.")],
 dict(title="ട്രെയിനിംഗ് ബോണ്ട്", rows=[("വലിയ തുക എഴുതിയാൽ", "താനേ കിട്ടില്ല"), ("ന്യായമായ നഷ്ടപരിഹാരം", "സെക്ഷൻ 74"), ("യഥാർത്ഥ ചെലവ്", "തെളിവ് വേണം")], total=("ബോണ്ട് എഴുതുമ്പോൾ", "ചെലവ് കാണിക്കൂ")),
 ["ബോണ്ടിൽ ട്രെയിനിംഗിന്റെ യഥാർത്ഥ ചെലവ് എഴുതുക.", "ബില്ലുകൾ സൂക്ഷിക്കുക; ഉറപ്പ് ആരും തരില്ല."],
 "ബോണ്ടിലെ തുക\nഉറപ്പല്ല", CTA_OFFERLETTER, mentor="B", series=SER, ep=2, next="ഫ്രീലാൻസർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്ററോ?", scene="home", theme="faq",
 cap_ml="\"പോയാൽ വലിയ തുക അടയ്ക്കണം\" എന്ന ട്രെയിനിംഗ് ബോണ്ട് മുഴുവൻ താനേ നടപ്പാകില്ല. സെക്ഷൻ 74 പ്രകാരം ന്യായമായ നഷ്ടപരിഹാരം മാത്രം, ഉദാഹരണത്തിന് യഥാർത്ഥ ട്രെയിനിംഗ് ചെലവ്. പൊതു വിവരം മാത്രം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ബോണ്ട് ഉണ്ടോ?",
 cap_en="Sumayya wants a bond: leave within a year and pay a big sum. Training bonds aren't automatically enforceable for the full figure; under Section 74 courts allow only reasonable compensation, such as actual training costs. Keep the bills. General information, not legal advice. Do you use bonds?",
 cap_mg="\"Poyaal valiya thuka adaykkanam\" enna training bond muzhuvan thaane nadappaakilla. Section 74 prakaaram nyaayamaaya nashtaparihaaram maathram, udaaharanathinu yathaartha training chelavu. Pothu vivaram maathram. Ningalude sthaapanathil bond undo?")

toon("sax03", "consultant_intern", "A", {"A": "സുമയ്യ", "B": "ഉമ്മൂമ്മ", "C": "ഷഹാന"}, "ഫ്രീലാൻസ് ഫോട്ടോഗ്രാഫർക്ക്\nഅപ്പോയിന്റ്മെന്റ്\nലെറ്റർ കൊടുത്തു", [
 ("C", "ഇത്താ, ഫ്രീലാൻസ് ഫോട്ടോഗ്രാഫർക്കും സ്റ്റാഫിന്റെ അതേ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്തല്ലോ?"),
 ("A", "ഉമ്മൂമ്മാ, അതിൽ എന്താ കുഴപ്പം? എല്ലാർക്കും ഒരേ പേപ്പർ."),
 ("B", "ഫ്രീലാൻസർ ജീവനക്കാരനല്ല മോളേ. അവർക്ക് വേറെ കൺസൾട്ടന്റ് എഗ്രിമെന്റ് വേണം."),
 ("B", "എന്ത് പണി, എപ്പോൾ പണം, ഫോട്ടോകളുടെ അവകാശം ബൊട്ടീക്കിന് എന്ന് അതിൽ വ്യക്തമായി എഴുതണം.")],
 dict(title="ആർക്ക് ഏത് പേപ്പർ", rows=[("ജീവനക്കാർ", "അപ്പോയിന്റ്മെന്റ് ലെറ്റർ"), ("ഫ്രീലാൻസർ", "കൺസൾട്ടന്റ് എഗ്രിമെന്റ്"), ("ഫോട്ടോ, ഡിസൈൻ അവകാശം", "സ്ഥാപനത്തിന്")], total=("എല്ലാർക്കും ഒരേ പേപ്പർ", "തെറ്റ്")),
 ["ജീവനക്കാരനോ ഫ്രീലാൻസറോ എന്ന് ആദ്യം തീരുമാനിക്കുക.", "ഫ്രീലാൻസർ ഉണ്ടാക്കുന്നതിന്റെ IP എഴുതി വാങ്ങുക."],
 "ജീവനക്കാരനും ഫ്രീലാൻസറും\nഒന്നല്ല", CTA_STAFF, mentor="B", series=SER, ep=3, next="ശമ്പളത്തിൽ അലവൻസ് കൂടിയാൽ?", scene="shop", theme="new",
 cap_ml="ഫ്രീലാൻസർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ അല്ല, കൺസൾട്ടന്റ് എഗ്രിമെന്റ്: എന്ത് പണി, എപ്പോൾ പണം, ഉണ്ടാക്കുന്നതിന്റെ IP സ്ഥാപനത്തിന്. പൊതു വിവരം മാത്രം. നിങ്ങൾ ഫ്രീലാൻസർമാരുമായി എങ്ങനെ എഴുതുന്നു?",
 cap_en="Sumayya gave her freelance photographer the same appointment letter as her staff. Consultants and freelancers need a separate consultant agreement: scope, payment, and IP assignment for the photos to the business. General information, not legal advice. How do you sign freelancers?",
 cap_mg="Freelancer-kku appointment letter alla, consultant agreement: enthu pani, eppol panam, undaakkunnathinte IP sthaapanathinu. Pothu vivaram maathram. Ningal freelancer-maarumaayi engane ezhuthunnu?")

toon("sax04", "first_hire", "B", {"A": "സുമയ്യ", "B": "ഉമ്മൂമ്മ"}, "ബേസിക് ചെറുത്,\nഅലവൻസ് വലുത്.\nPF കുറയുമോ?", [
 ("A", "ഉമ്മൂമ്മാ, ബേസിക് പേ ചെറുതാക്കി ബാക്കി അലവൻസ് ആക്കാം എന്ന് ഒരാൾ പറഞ്ഞു. പിഎഫ് കണക്ക് കുറയുമല്ലോ."),
 ("B", "ഇനി അത് നടക്കില്ല മോളേ. ലേബർ കോഡുകളിൽ അലവൻസുകൾ ശമ്പളത്തിന്റെ പകുതിയിൽ കൂടിയാൽ അധികം വേതനത്തിൽ ചേർക്കും."),
 ("A", "അപ്പോ സാലറി സ്ട്രക്ചർ വീണ്ടും നോക്കണം?"),
 ("B", "അതെ. അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ വേതനം എന്താണെന്ന് വ്യക്തമായി എഴുതണം. കണക്കിന് ഒരു പ്രൊഫഷണലിനെ കാണൂ.")],
 dict(title="വേതന കണക്ക്", rows=[("അലവൻസ് പകുതിയിൽ താഴെ", "പ്രശ്നമില്ല"), ("പകുതിയിൽ കൂടിയാൽ", "അധികം വേതനത്തിൽ"), ("ലെറ്ററിൽ", "വ്യക്തമായി")], total=("ബേസിക് കുറച്ച് കളി", "ഇനി ഇല്ല")),
 ["സാലറി സ്ട്രക്ചർ ലേബർ കോഡ് അനുസരിച്ച് വീണ്ടും നോക്കുക.", "വേതനത്തിൽ എന്തൊക്കെ എന്ന് ലെറ്ററിൽ എഴുതുക."],
 "അലവൻസ് കൂട്ടി\nകണക്ക് കുറയ്ക്കാനാവില്ല", CTA_STAFF, mentor="B", series=SER, ep=4, next="സ്റ്റാഫ് പോകുമ്പോൾ ലാപ്ടോപ്പും ഡാറ്റയും", scene="home", theme="faq",
 cap_ml="ലേബർ കോഡുകൾ പ്രകാരം അലവൻസുകൾ ശമ്പളത്തിന്റെ പകുതിയിൽ കൂടിയാൽ അധികം വേതന കണക്കിൽ തിരിച്ച് ചേർക്കും. ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടുന്ന പഴയ വഴി ഇനി പറ്റില്ല. നിങ്ങളുടെ സാലറി സ്ട്രക്ചർ നോക്കിയോ?",
 cap_en="Someone told Sumayya to keep basic pay small and the rest as allowances. Under the Labour Codes, allowances above 50% of pay are added back for wage calculations, so that old trick no longer works. Define wages clearly in the appointment letter. Have you checked your salary structure?",
 cap_mg="Labour Codes prakaaram allowance-ukal shambalathinte pakuthiyil koodiyaal adhikam vethana kanakkil thiricchu cherkkum. Basic kurachu allowance koottunna pazhaya vazhi ini pattilla. Ningalude salary structure nokkiyo?")

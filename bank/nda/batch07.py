# NDA batch 07 (1 Dec): plain-words explainers and the receiver's side. Facts only from topics.FACTS_NDA.
# No fees, never promise a court outcome. General information, not legal advice. People, firms, towns and numbers invented.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_NDA, CTA_SECRET = topics.CTA_NDA, topics.CTA_SECRET

# explainer: What is an NDA?
duo("ndd046", "freelancer_nda", "A", "office", "ക്ലയന്റ് മെയിൽ:\n\"ആദ്യം NDA ഒപ്പിടൂ\"\nNDA എന്ന് വെച്ചാൽ?", [
 ("A","wide","രാഹുലേ, പുതിയ ക്ലയന്റ് ആദ്യം NDA ഒപ്പിടാൻ പറയുന്നു. ഇത് എന്തിന്റെ ചുരുക്കമാ?"),
 ("V","V","നേഹേ, നോൺ-ഡിസ്ക്ലോഷർ എഗ്രിമെന്റ്. മലയാളത്തിൽ പറഞ്ഞാൽ രഹസ്യം പുറത്ത് പറയില്ല എന്ന എഴുതിയ കരാർ."),
 ("A","A","അപ്പോ വെറും ഒരു വാക്ക് കൊടുക്കൽ ആണോ?"),
 ("V","wide","അല്ല. ശരിയായി എഴുതി സ്റ്റാമ്പ് ചെയ്താൽ കോടതിയിൽ നിൽക്കാവുന്ന കരാർ. രഹസ്യം എന്ത്, എത്ര കാലം, ലംഘിച്ചാൽ എന്ത്."),
 ("A","A","എങ്കിൽ ഒപ്പിടും മുമ്പ് ആ മൂന്നും ഞാൻ വായിക്കും."),
 ("V","V","ഒപ്പ് അഞ്ച് സെക്കന്റ്, വായന അഞ്ച് മിനിറ്റ്.")],
 "NDA = എഴുതിയ\nരഹസ്യ കരാർ", CTA_NDA, theme="faq",
 cap_ml="NDA എന്നാൽ നോൺ-ഡിസ്ക്ലോഷർ എഗ്രിമെന്റ്: രഹസ്യം പുറത്ത് പറയില്ല എന്ന എഴുതിയ കരാർ. ശരിയായി എഴുതി സംസ്ഥാന സ്റ്റാമ്പ് നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്താൽ ഇന്ത്യയിൽ നടപ്പാക്കാവുന്ന കരാർ. നിങ്ങൾ ആദ്യമായി NDA കണ്ടത് എപ്പോൾ?",
 cap_en="NDA means non-disclosure agreement: a written promise to keep information secret. Properly drafted and stamped under the state's stamp law, it is an enforceable contract in India. When did you first see one?",
 cap_mg="NDA ennaal non-disclosure agreement: rahasyam purathu parayilla enna ezhuthiya karaar. Shariyaayi ezhuthi state stamp niyamaprakaaram stamp cheythaal Indiayil nadappaakkaavunna karaar. Ningal aadyamaayi NDA kandathu eppol?")

# explainer: What is an injunction (the remedy)?
duo("ndd047", "agency_client", "B", "library", "NDA-യിൽ ഒരു വാക്ക്:\n\"ഇൻജങ്ഷൻ\"\nഅത് എന്താ?", [
 ("A","wide","അനൂപേ, NDA-യിലെ പരിഹാരം എന്ന ഭാഗത്ത് ഇൻജങ്ഷൻ എന്ന് കാണുന്നു. എന്താ അത്?"),
 ("V","V","ഗ്രീഷ്മേ, രഹസ്യം ചോരാൻ പോകുമ്പോൾ അത് നിർത്താൻ കോടതി ഇടുന്ന ഉത്തരവ്. ഇനി ഉപയോഗിക്കരുത് എന്ന്."),
 ("A","A","അപ്പോ പണം കിട്ടുന്ന കാര്യമല്ല?"),
 ("V","wide","പ്രധാനം തടയലാണ്. രഹസ്യം ഒരിക്കൽ പുറത്തായാൽ തിരിച്ചെടുക്കാൻ പറ്റില്ലല്ലോ. അതുകൊണ്ട് NDA-യിൽ ഇത് എഴുതി വെക്കുന്നു."),
 ("A","A","ഫലം ഉറപ്പാണോ?"),
 ("V","V","ഉറപ്പ് ആർക്കും പറയാനാകില്ല. പക്ഷേ എഴുതിയാൽ ചോദിക്കാൻ ഒരു വഴി ഉണ്ട്.")],
 "ഇൻജങ്ഷൻ =\nചോർച്ച നിർത്താനുള്ള ഉത്തരവ്", CTA_SECRET, theme="faq",
 cap_ml="NDA-യിലെ ഇൻജങ്ഷൻ: രഹസ്യം ഉപയോഗിക്കുന്നത് നിർത്താൻ കോടതി ഇടുന്ന ഉത്തരവ്. NDA-യിൽ പരിഹാരങ്ങൾ എഴുതി വെക്കുന്നത് അതുകൊണ്ടാണ്. ഫലം ആർക്കും ഉറപ്പ് പറയാനാകില്ല. പൊതു വിവരം മാത്രം, നിയമോപദേശമല്ല. ഈ വാക്ക് മുമ്പ് കേട്ടിട്ടുണ്ടോ?",
 cap_en="An injunction in an NDA is a court order to stop someone using your confidential information. That is why NDAs list remedies. No one can promise the outcome. General information, not legal advice. Heard the word before?",
 cap_mg="NDA-yile injunction: rahasyam upayogikkunnathu nirthaan kodathi idunna uthharavu. NDA-yil parihaarangal ezhuthi vekkunnathu athukondaanu. Phalam aarkkum urappu parayaanaakilla. Pothu vivaram maathram, niyamopadeshamalla. Ee vaakku mumpu kettittundo?")

# receiver's side: signing someone else's NDA binds YOU
duo("ndd048", "freelancer_nda", "A", "rooftop", "ക്ലയന്റിന്റെ NDA\nവായിക്കാതെ ഒപ്പിട്ടു.\nഇപ്പോ കുടുങ്ങിയത് ഞാൻ", [
 ("A","wide","ശ്യാമേ, ഒരു ബേക്കറിയുടെ സെയിൽസ് ഡാറ്റ നോക്കാൻ അവരുടെ NDA ഒപ്പിട്ടു. ഇപ്പോ മറ്റൊരു ബേക്കറിയും വിളിക്കുന്നു."),
 ("V","V","ആര്യേ, ആ NDA-യിൽ രഹസ്യം എന്ന് എന്താണ് എഴുതിയിരിക്കുന്നത്? അവരുടെ ഡാറ്റയോ, നിന്റെ രീതിയും കൂടിയോ?"),
 ("A","A","അറിയില്ല. അഞ്ച് പേജ് ഉണ്ടായിരുന്നു, വേഗം ഒപ്പിട്ടു."),
 ("V","wide","ഇന്ന് തന്നെ വായിക്ക്. നിന്റെ സ്വന്തം രീതിയും നീ സ്വതന്ത്രമായി ഉണ്ടാക്കിയതും ഒഴിവാക്കലിൽ ഉണ്ടോ എന്ന് നോക്ക്."),
 ("A","A","അപ്പോ അവരുടെ രഹസ്യം കാക്കും, എന്റെ പണി എന്റേത്."),
 ("V","V","മറ്റൊരാളുടെ NDA നിന്റെ കയ്യിലെ ചങ്ങലയാകരുത്.")],
 "ഒപ്പിടുന്നവനും\nNDA വായിക്കണം", CTA_NDA, theme="faq",
 cap_ml="ക്ലയന്റിന്റെ NDA ഒപ്പിടുമ്പോൾ കടമ നിങ്ങൾക്കാണ്. രഹസ്യം എന്ത് എന്ന നിർവചനവും, ഇതിനകം പൊതുവായതും സ്വതന്ത്രമായി ഉണ്ടാക്കിയതും എന്ന ഒഴിവാക്കലുകളും കാലാവധിയും വായിച്ചിട്ടേ ഒപ്പിടാവൂ. നിങ്ങൾ അവസാനം ഒപ്പിട്ട NDA വായിച്ചിരുന്നോ?",
 cap_en="When you sign a client's NDA, the duty is yours. Read what counts as confidential, the exclusions (already public, independently developed) and the duration before you sign. Did you read the last NDA you signed?",
 cap_mg="Client-inte NDA oppidumbol kadama ningalkkaanu. Rahasyam enthu enna nirvachanavum, ithinakam pothuvaayathum swathanthramaayi undaakkiyathum enna ozhivaakkalukalum kaalaavadhiyum vaayichitte oppidaavoo. Ningal avasaanam oppitta NDA vaayichirunno?")

# pitch: investors often don't sign, so decide what stays out of the deck
duo("ndd049", "founder_pitching", "B", "beach", "പിച്ച് നാളെ.\nഇൻവെസ്റ്റർ NDA ഒപ്പിടില്ല.\nഡെക്കിൽ എന്ത് ഇടും?", [
 ("A","wide","നിഖിലേ, നാളത്തെ ഇൻവെസ്റ്റർ NDA ഒപ്പിടില്ല എന്ന് നേരത്തെ പറഞ്ഞു. എന്റെ മത്സ്യ ട്രാക്കിംഗ് ഫോർമുല ഡെക്കിൽ ഉണ്ട്."),
 ("V","V","ദിവ്യേ, അത് അസാധാരണമല്ല. പല ഇൻവെസ്റ്റർമാരും പിച്ച് ഘട്ടത്തിൽ NDA ഒപ്പിടാറില്ല."),
 ("A","A","അപ്പോ പിച്ച് വേണ്ടെന്ന് വെക്കണോ?"),
 ("V","wide","വേണ്ട. പ്രശ്നം, ഫലം, മാർക്കറ്റ് കാണിക്ക്. ഫോർമുലയുടെ ഉള്ള് പിന്നീട്, ഡ്യൂ ഡിലിജൻസ് ഘട്ടത്തിൽ NDA-യോടെ."),
 ("A","A","എന്ത് ചെയ്യുന്നു എന്ന് ഡെക്കിൽ, എങ്ങനെ എന്നത് പിന്നെ."),
 ("V","V","കറി വിളമ്പാം, കൂട്ട് പറയേണ്ട.")],
 "ഡെക്കിൽ ഫലം,\nഫോർമുല പിന്നീട്", CTA_SECRET, theme="faq",
 cap_ml="പല ഇൻവെസ്റ്റർമാരും പിച്ച് ഘട്ടത്തിൽ NDA ഒപ്പിടാറില്ല. അതുകൊണ്ട് ഡെക്കിൽ പ്രശ്നവും ഫലവും മാർക്കറ്റും, രഹസ്യ ഫോർമുലയുടെ ഉള്ള് പിന്നീട് ഡ്യൂ ഡിലിജൻസ് (വിശദ പരിശോധന) ഘട്ടത്തിൽ NDA-യോടെ. നിങ്ങളുടെ ഡെക്കിൽ എന്താണ് ഒളിപ്പിക്കേണ്ടത്?",
 cap_en="Many investors don't sign NDAs at the pitch stage. Show the problem, results and market in the deck; share the inside of your formula later, at due diligence (the detailed check), under an NDA. What should stay out of your deck?",
 cap_mg="Pala investor-maarum pitch ghattathil NDA oppidaarilla. Athukondu deck-il prashnavum phalavum market-um, rahasya formula-yude ullu pinneedu due diligence (vishada parishodhana) ghattathil NDA-yode. Ningalude deck-il enthaanu olippikkendathu?")

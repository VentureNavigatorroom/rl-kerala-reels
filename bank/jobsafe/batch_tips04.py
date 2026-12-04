# jobsafe tips 04 (4 Dec, 08:17 refill): day quota 2 tips, SHORT format (1 employer / HR, 1 job seeker). CURRICULUM jobsafe
# angles 8 + 3 (exit day checklist for HR) and 6 (job seeker: ask for the training cost behind a bond). Facts only from topics.FACTS_JOBSAFE.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_OFFERCHECK, CTA_PFCHECK = topics.CTA_OFFERCHECK, topics.CTA_PFCHECK

duo("jst007", "employer_fix", "A", "hotellobby", "സ്റ്റാഫിന്റെ അവസാന ദിവസം.\nഎച്ച്ആർ ചെക്ക്\nമൂന്ന്", [
 ("A", "wide", "ജെയ്സണേ, റിസപ്ഷനിസ്റ്റ് വെള്ളിയാഴ്ച പോകുന്നു. നമ്മൾ എന്തൊക്കെ ചെയ്യണം?"),
 ("V", "V", "നീതൂ, ബാക്കി വേതനം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം. അവസാന മാസത്തെ പിഎഫ് അടച്ചോ എന്നും നോക്ക്."),
 ("A", "A", "മൂന്നാമത്?"),
 ("V", "V", "എല്ലാം എഴുതി ഒപ്പിട്ട് ഒരു കോപ്പി അവർക്ക്. നല്ല യാത്രയയപ്പ്, നല്ല പേര്.")],
 "നല്ല യാത്രയയപ്പ്,\nനല്ല പേര്", CTA_PFCHECK, theme="tip",
 cap_ml="ടിപ്പ് (എച്ച്ആർ, അതായത് സ്റ്റാഫ് കാര്യങ്ങൾ നോക്കുന്നവർക്ക്): സ്റ്റാഫിന്റെ അവസാന ദിവസം മൂന്ന് ചെക്ക്. ബാക്കി വേതനം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം (Code on Wages); അവസാന മാസങ്ങളിലെ പിഎഫ് (പ്രോവിഡന്റ് ഫണ്ട്) അടച്ചെന്ന് ഉറപ്പാക്കുക; കണക്ക് എഴുതി ഒപ്പിട്ട് ഒരു കോപ്പി അവർക്ക്. നിങ്ങളുടെ എക്സിറ്റ് ചെക്ക്ലിസ്റ്റിൽ എത്ര എണ്ണം?",
 cap_en="Tip for HR (the people handling staff matters): three checks on an employee's last day. Pending wages within two working days (Code on Wages); make sure the last months' PF (provident fund) is deposited; write the settlement down, sign it and give them a copy. How many items are on your exit checklist?",
 cap_mg="Tip (HR, athaayathu staff kaaryangal nokkunnavarkku): staff-inte avasaana divasam moonnu check. Baakki vethanam randu pravrutthi divasathinakam (Code on Wages); avasaana maasangalile PF (provident fund) adachennu urappaakkuka; kanakku ezhuthi oppittu oru copy avarkku. Ningalude exit checklist-il ethra ennam?")

duo("jst008", "fresher_offer", "B", "railway", "ഓഫറിൽ ബോണ്ട്.\nഒപ്പിടും മുമ്പ്\nഒരു ചോദ്യം", [
 ("A", "wide", "ദിനേശേട്ടാ, ആദ്യ ജോലിയുടെ ഓഫറിൽ ബോണ്ട് ഉണ്ട്. ഒപ്പിടണോ?"),
 ("V", "V", "ഷീബേ, ചോദിക്ക്: എന്ത് ട്രെയിനിംഗ്, അതിന് കമ്പനിക്ക് എത്ര ചെലവ്? എഴുതി തരാൻ പറ."),
 ("A", "A", "തുക ട്രെയിനിംഗ് ചെലവിനേക്കാൾ വലുതാണെങ്കിലോ?"),
 ("V", "V", "ബോണ്ട് സാധാരണ ന്യായമായ ചെലവിന് മാത്രം നിൽക്കും, ശിക്ഷയായി അല്ല. സംശയം വന്നാൽ ചോദിക്ക്.")],
 "ബോണ്ട് ചെലവിനാണ്,\nശിക്ഷയ്ക്കല്ല", CTA_OFFERCHECK, theme="tip",
 cap_ml="ടിപ്പ്: ഓഫറിൽ ട്രെയിനിംഗ് ബോണ്ട് ഉണ്ടെങ്കിൽ ഒപ്പിടും മുമ്പ് ചോദിക്കുക: എന്ത് ട്രെയിനിംഗ്, അതിന്റെ യഥാർത്ഥ ചെലവ് എത്ര, എഴുതി തരാമോ? ബോണ്ടുകൾ സാധാരണ യഥാർത്ഥ ട്രെയിനിംഗ് ചെലവുമായി ബന്ധമുള്ള ന്യായമായ തുകയ്ക്ക് മാത്രമേ നിലനിൽക്കൂ, ശിക്ഷയായി അല്ല. പൊതുവിവരം മാത്രം. നിങ്ങളുടെ ഓഫറിൽ ബോണ്ട് ഉണ്ടോ?",
 cap_en="Tip: if an offer has a training bond, ask before you sign: what training, what does it really cost, and can I have that in writing? Bonds usually hold only for a reasonable amount tied to the real training cost, not as a penalty. General information only. Does your offer have a bond?",
 cap_mg="Tip: offer-il training bond undenkil oppidum mumbu chodikkuka: enthu training, athinte yathaartha chelavu ethra, ezhuthi tharaamo? Bond-ukal saadhaarana yathaartha training chelavumaayi bandhamulla nyaayamaaya thukaykku maathrame nilanilkkoo, shikshayaayi alla. Pothuvivaram maathram. Ningalude offer-il bond undo?")

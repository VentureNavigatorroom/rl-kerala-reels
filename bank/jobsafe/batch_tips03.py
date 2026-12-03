# jobsafe tips 03 (3 Dec, 08:17 run): tip reels, theme="tip". Facts only from topics.FACTS_JOBSAFE. 1 employer, 1 job seeker. No blame, no names of companies.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

# employer: honest employers who look like a scam by accident -> three habits to drop
duo("jst005", "employer_fix", "A", "canteen", "നല്ല കമ്പനി.\nപക്ഷേ ഓഫർ കണ്ടാൽ\nതട്ടിപ്പ് പോലെ", [
 ("A","wide","അമലേ, നല്ലൊരു കുട്ടി നമ്മുടെ ഓഫർ വേണ്ടെന്ന് വെച്ചു. തട്ടിപ്പ് പോലെ തോന്നി എന്ന്."),
 ("V","V","ആതിരേ, മൂന്ന് കാര്യം നോക്ക്. യൂണിഫോമിനോ ട്രെയിനിംഗിനോ പണം ചോദിച്ചോ? ഇന്ന് തന്നെ ഒപ്പിടാൻ തിരക്കിട്ടോ?"),
 ("A","A","ഒറിജിനൽ സർട്ടിഫിക്കറ്റും വാങ്ങി വെച്ചു."),
 ("V","wide","മൂന്നും ജോലി തേടുന്നവർ പേടിക്കുന്ന സൂചനകളാ. പണം ചോദിക്കരുത്, വായിക്കാൻ സമയം കൊടുക്കണം, ഒറിജിനൽ നോക്കി തിരിച്ചു കൊടുക്കണം."),
 ("A","A","വെക്കണമെങ്കിൽ എഴുതിയ രസീത്."),
 ("V","wide","നല്ല കമ്പനി ആണെങ്കിൽ, കാഴ്ചയിലും ആകണം.")],
 "നല്ല കമ്പനി ആണെങ്കിൽ,\nകാഴ്ചയിലും ആകണം", topics.CTA_OFFERCHECK, theme="tip",
 cap_ml="നല്ല ഓഫർ ആയിട്ടും കാൻഡിഡേറ്റ് പിന്മാറിയോ? ജോലി തേടുന്നവർ പേടിക്കുന്ന മൂന്ന് സൂചനകൾ ഒഴിവാക്കുക: ജോലിക്ക് പണം ചോദിക്കൽ, ഇന്ന് തന്നെ ഒപ്പിടാനുള്ള തിരക്ക്, രസീത് ഇല്ലാതെ ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങി വെക്കൽ. നിങ്ങളുടെ ഓഫറിൽ ഇതിൽ ഏതെങ്കിലും ഉണ്ടോ?",
 cap_en="A good candidate walked away from a genuine offer? Drop the three signs job seekers fear: asking money for the job, pressure to sign the same day, and keeping original certificates without a written receipt. Does your hiring process have any of these?",
 cap_mg="Nalla offer aayittum candidate pinmaariyo? Joli thedunnavar pedikkunna moonnu soochanakal ozhivaakkuka: jolikku paisa chodikkal, innu thanne oppidaanulla thirakku, raseethu illaathe original certificate vaangi vekkal. Ningalude offer-il ithil ethenkilum undo?")

# job seeker: leaving a job -> three checks before and after the last day
duo("jst006", "job_seeker", "B", "salon", "ജോലി വിടുന്നു.\nഅവസാന ദിവസത്തിന്\nമുമ്പ് 3 ചെക്ക്", [
 ("V","wide","സോണിയേ, ഈ മാസം അവസാനം ജോലി വിടുകയാ. എന്തൊക്കെ ശ്രദ്ധിക്കണം?"),
 ("A","A","വിനീതേ, ഒന്ന്: അവസാന ശമ്പളവും ബാക്കി തുകയും ജോലി വിട്ട് രണ്ട് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ കിട്ടണം."),
 ("V","V","രണ്ട്?"),
 ("A","wide","അവസാന മാസങ്ങളിലെ PF അടവ് പാസ്ബുക്കിൽ നോക്ക്. മൂന്ന്: ബോണ്ട് തുക ചോദിച്ചാൽ, പരിശീലനച്ചെലവിന്റെ കണക്ക് എഴുതി ചോദിക്ക്."),
 ("V","V","എല്ലാം എഴുതി, മാന്യമായി."),
 ("A","wide","മാന്യമായി പോകാം, കണക്ക് തീർത്ത്.")],
 "മാന്യമായി പോകാം,\nകണക്ക് തീർത്ത്", topics.CTA_PFCHECK, theme="tip",
 cap_ml="ജോലി വിടുന്നുണ്ടോ? മൂന്ന് ചെക്ക്: ബാക്കി ശമ്പളവും തുകയും രണ്ട് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ (കോഡ് ഓൺ വേജസ്); അവസാന മാസങ്ങളിലെ PF അടവ് EPFO പാസ്ബുക്കിൽ; ബോണ്ട് തുക ചോദിച്ചാൽ പരിശീലനച്ചെലവിന്റെ കണക്ക് എഴുതി ചോദിക്കുക. ഇത് അന്തിമ നിയമോപദേശമല്ല. ജോലി വിടുന്ന ഒരു കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="Leaving a job? Three checks: dues paid within two working days (Code on Wages); the last months' PF deposits in your EPFO passbook; if a bond amount is asked, ask in writing how it ties to real training cost. General information, not final legal advice. Send this to a friend who is leaving.",
 cap_mg="Joli vidunnundo? Moonnu check: baakki shambalavum thukayum randu pravruthi divasathinullil (Code on Wages); avasaana maasangalile PF adavu EPFO passbook-il; bond thuka chodichaal parisheelana chelavinte kanakku ezhuthi chodikkuka. Ithu antima niyamopadeshamalla. Joli vidunna oru koottukaaranu ayakkoo.")

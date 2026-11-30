# pg tips 03 (30 Nov): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_PG. No gateway names, fees, recommendations or activation promises.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_GATEWAY, CTA_PAYMENT = topics.CTA_GATEWAY, topics.CTA_PAYMENT

# tip (angle 7): before a video KYC call, three things within reach
duo("pgt004", "proprietor_pg", "B", "kitchen", "വീഡിയോ KYC\nഇന്ന് വൈകിട്ട്.\n3 കാര്യം കയ്യിൽ", [
 ("A", "wide", "രാജേഷേ, ഗേറ്റ്‌വേയുടെ വീഡിയോ KYC കോളിന് മുമ്പ് മൂന്ന് കാര്യം കയ്യിൽ വെക്കുക."),
 ("A", "A", "ഒന്ന്: അപേക്ഷയിൽ കൊടുത്ത ഐഡി രേഖയുടെ ഒറിജിനൽ. രണ്ട്: അപേക്ഷയിൽ പേരുള്ള ആൾ തന്നെ കോളിൽ."),
 ("V", "V", "ബിന്ദൂ, മൂന്ന്: നല്ല വെളിച്ചവും നല്ല നെറ്റും. മുഖവും രേഖയും വ്യക്തമായി കാണണം."),
 ("A", "wide", "ഒറിജിനൽ, അതേ ആൾ, നല്ല വെളിച്ചം. കോൾ ഒറ്റത്തവണയിൽ തീരും.")],
 "ഒറിജിനൽ, അതേ ആൾ,\nനല്ല വെളിച്ചം", CTA_GATEWAY, theme="tip",
 cap_ml="ഗേറ്റ്‌വേയുടെ വീഡിയോ KYC കോളിന് മുമ്പ്: അപേക്ഷയിൽ കൊടുത്ത ഐഡി രേഖയുടെ ഒറിജിനൽ, അപേക്ഷയിൽ പേരുള്ള ആൾ തന്നെ, നല്ല വെളിച്ചവും നെറ്റും. നിങ്ങളുടെ വീഡിയോ KYC എങ്ങനെ ആയിരുന്നു?",
 cap_en="Before a gateway's video KYC call, keep three things ready: the original of the ID you submitted, the same person named in the application on the call, and good light and internet so your face and the document are clear. How did your video KYC go?",
 cap_mg="Gateway-yude video KYC call-inu mumbu: apekshayil kodutha ID rekhayude original, apekshayil perulla aal thanne, nalla velichavum net-um. Ningalude video KYC engane aayirunnu?")

# tip (angle 10): activation delayed or rejected - the three-place name check first
duo("pgt005", "online_seller_pg", "A", "veranda", "ഗേറ്റ്‌വേ അപേക്ഷ\nനിരസിച്ചു. ആദ്യം\nനോക്കേണ്ടത്", [
 ("A", "wide", "ബാലേട്ടാ, ഗേറ്റ്‌വേ അപേക്ഷ വൈകുകയോ നിരസിക്കുകയോ ചെയ്താൽ ആദ്യം പേര് നോക്കുക."),
 ("A", "A", "PAN-ൽ, ബാങ്ക് അക്കൗണ്ടിൽ, രജിസ്ട്രേഷനിൽ: മൂന്നിലും ബിസിനസിന്റെ പേര് ഒരേ പോലെ ആണോ?"),
 ("V", "V", "ശാന്തേ, പിന്നെ സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസിന്റെ പേരിൽ തന്നെ ആണോ എന്നും. കമ്പനിയാണെങ്കിൽ ബോർഡ് തീരുമാനവും."),
 ("A", "wide", "പേര്, അക്കൗണ്ട്, ഒപ്പ്. മിക്ക പ്രശ്നവും ഇതിൽ ഒന്നിലാകും.")],
 "പേര്, അക്കൗണ്ട്,\nഒപ്പ്", CTA_PAYMENT, theme="tip",
 cap_ml="ഗേറ്റ്‌വേ ആക്ടിവേഷൻ വൈകിയോ നിരസിച്ചോ? ആദ്യം നോക്കുക: PAN, ബാങ്ക്, രജിസ്ട്രേഷൻ മൂന്നിലും പേര് ഒരേ പോലെയാണോ, സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസിന്റെ പേരിലാണോ, കമ്പനിക്ക് ബോർഡ് തീരുമാനം ഉണ്ടോ. നിങ്ങളുടെ അപേക്ഷ എവിടെയാണ് കുടുങ്ങിയത്?",
 cap_en="Gateway activation delayed or rejected? Check these first: is the business name the same on PAN, bank and registration; is the settlement account in the business's name; and for a company, is there a board resolution? Where did your application get stuck?",
 cap_mg="Gateway activation vaikiyo nirasicho? Aadyam nokkuka: PAN, bank, registration moonnilum peru ore poleyaano, settlement account business-inte perilaano, company-kku board theerumaanam undo. Ningalude apeksha evideyaanu kudungiyathu?")

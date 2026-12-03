# gtm batch 06 (4 Dec, 04:17 refill): 3 3D reels, SHORT format (3 Dec rule). New situations for CURRICULUM gtm angles 8 (the person
# who uses it is not the person who decides), 1 (go where the first customers already spend time) and a new angle 13 (test the
# price instead of starting at the lowest). Facts only from topics.FACTS_GTM. Good practice: no statistics, never promise sales,
# never our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

# new (angle 8): the clinic receptionist loved the booking software; the doctor who decides never saw it
duo("jmd029", "b2b_service_gtm", "A", "hospital", "റിസപ്ഷനിസ്റ്റിന് ഇഷ്ടമായി.\nഡോക്ടർ കണ്ടിട്ടേയില്ല", [
 ("A","wide","ജോസഫേ, റിസപ്ഷനിസ്റ്റിന് നമ്മുടെ ബുക്കിംഗ് സോഫ്റ്റ്‌വെയർ ഇഷ്ടമായി. മറുപടി ഇല്ല."),
 ("V","V","ലക്ഷ്മീ, തീരുമാനം ഡോക്ടറുടേതല്ലേ? ഉപയോഗിക്കുന്നയാളും വാങ്ങുന്നയാളും രണ്ടാണ്."),
 ("A","A","ശരി. റിസപ്ഷനിസ്റ്റിനോട് ചോദിച്ച് ഡോക്ടറുമായി പത്ത് മിനിറ്റ് ചോദിക്കാം."),
 ("V","wide","ഇഷ്ടപ്പെടുന്നയാളല്ല, ഒപ്പിടുന്നയാൾ.")],
 "ഇഷ്ടപ്പെടുന്നയാളല്ല,\nഒപ്പിടുന്നയാൾ", topics.CTA_FIRSTSALE, theme="new",
 cap_ml="ബിസിനസുകൾക്ക് വിൽക്കുമ്പോൾ ഉപയോഗിക്കുന്നയാളും വാങ്ങാൻ തീരുമാനിക്കുന്നയാളും പലപ്പോഴും രണ്ടാണ്. ഉപയോഗിക്കുന്നയാളുടെ ഇഷ്ടം നല്ല തുടക്കം; എന്നാൽ തീരുമാനിക്കുന്നയാളെ കണ്ടെത്തി അവരുടെ പ്രശ്നത്തിൽ സംസാരിക്കൂ. സ്ഥാപനങ്ങൾക്ക് വിൽക്കുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="When you sell to businesses, the person who uses your product and the person who decides to buy are often different. The user liking it is a good start; then find the decision maker and talk about their problem. Send this to someone selling to businesses.",
 cap_mg="Business-ukalkku vilkkumbol upayogikkunnayaalum vaangaan theerumaanikkunnayaalum palappozhum randaanu. Upayogikkunnayaalude ishtam nalla thudakkam; ennaal theerumaanikkunnayaale kandetthi avarude prashnathil samsaarikkoo. Sthaapanangalkku vilkkunna oraalkku ayakkoo.")

# faq (angle 1): an energy snack for runners, posted only in family groups
duo("jmd030", "d2c_launch", "B", "beach", "ഓട്ടക്കാർക്കുള്ള സ്നാക്ക്.\nപോസ്റ്റ് കുടുംബ ഗ്രൂപ്പിൽ", [
 ("A","wide","നിഖിലേ, ഓട്ടക്കാർക്കുള്ള എനർജി ബാർ ഉണ്ടാക്കി. കുടുംബ ഗ്രൂപ്പുകളിൽ ഇട്ടു. ഓർഡർ കുറവ്."),
 ("V","V","ദിവ്യേ, ഓട്ടക്കാർ എവിടെ? രാവിലെ ബീച്ചിൽ, റണ്ണിംഗ് ക്ലബ്ബുകളിൽ. അവിടെ ചെല്ല്."),
 ("A","A","ശരി. ഈ ഞായറാഴ്ച ഒരു ക്ലബ്ബിന്റെ ഓട്ടം കഴിയുമ്പോൾ സാമ്പിളും ഓർഡർ നമ്പറും."),
 ("V","wide","കസ്റ്റമർ ഉള്ളിടത്ത് ചെല്ലൂ.")],
 "കസ്റ്റമർ ഉള്ളിടത്ത്\nചെല്ലൂ", topics.CTA_GTM, theme="faq",
 cap_ml="ആദ്യ കസ്റ്റമർമാർ ഇപ്പോൾ തന്നെ എവിടെ സമയം ചെലവഴിക്കുന്നു എന്ന് കണ്ടെത്തൂ: ഓട്ടക്കാർക്ക് റണ്ണിംഗ് ക്ലബ്ബുകൾ, അമ്മമാർക്ക് സ്കൂൾ ഗേറ്റ്, കടകൾക്ക് മൊത്തവ്യാപാരി. ഒരു സ്ഥലം, ഒരു ചാനൽ ആദ്യം. നിങ്ങളുടെ കസ്റ്റമർ എവിടെയാണ്?",
 cap_en="Find where your first customers already spend their time: running clubs for runners, the school gate for parents, the wholesaler for shops. One place and one channel first. Where are your customers?",
 cap_mg="Aadya customer-maar ippol thanne evide samayam chelavazhikkunnu ennu kandetthoo: ottakkaarkku running club-ukal, ammamaarkku school gate, kadakalkku motthavyaapaari. Oru sthalam, oru channel aadyam. Ningalude customer evideyaanu?")

# new (angle 13): she launched at the lowest rate out of fear; nobody even asked about the rate
duo("jmd031", "first_customers", "A", "library", "പേടിച്ച് ഏറ്റവും\nകുറഞ്ഞ നിരക്കിൽ ലോഞ്ച്", [
 ("A","wide","അനൂപേ, ക്ലാസ് ഏറ്റവും കുറഞ്ഞ നിരക്കിൽ തുടങ്ങി. ആദ്യ ബാച്ചിൽ ആരും നിരക്ക് ചോദിച്ചില്ല."),
 ("V","V","ഗ്രീഷ്മേ, നിരക്കും ടെസ്റ്റ് ചെയ്യണം. അടുത്ത ബാച്ചിന് കൂടിയ നിരക്ക് പറഞ്ഞ് നോക്ക്."),
 ("A","A","പഴയവർക്ക് പഴയ നിരക്ക്. പുതിയവരോട് പുതിയത്, ആരെങ്കിലും പിന്മാറുന്നുണ്ടോ എന്ന് നോക്കാം."),
 ("V","wide","പേടിയല്ല, ടെസ്റ്റ് നിരക്ക് പറയട്ടെ.")],
 "പേടിയല്ല,\nടെസ്റ്റ് തീരുമാനിക്കട്ടെ", topics.CTA_GTM, theme="new",
 cap_ml="ഗോ-ടു-മാർക്കറ്റ് (ആദ്യ കസ്റ്റമർമാരിൽ എത്താനുള്ള പ്ലാൻ) നിരക്കിൽ: പേടിച്ച് ഏറ്റവും കുറഞ്ഞ നിരക്കിൽ തുടങ്ങരുത്. കസ്റ്റമർക്ക് കിട്ടുന്ന ഗുണവും നിങ്ങളുടെ മാർജിനും നോക്കി നിരക്കിടൂ, അടുത്ത ബാച്ചിൽ ടെസ്റ്റ് ചെയ്യൂ; നിലവിലുള്ളവർക്ക് പഴയ നിരക്ക് തുടരാം. നിങ്ങൾ നിരക്ക് ടെസ്റ്റ് ചെയ്തിട്ടുണ്ടോ?",
 cap_en="On go-to-market (your plan for reaching the first customers) pricing: don't launch at the lowest rate out of fear. Set the rate from the value to the customer and your margin, then test it with the next batch; existing customers can keep their old rate. Have you ever tested your rate?",
 cap_mg="Go-to-market (aadya customer-maaril etthaanulla plan) nirakkil: pedichu ettavum kuranja nirakkil thudangaruthu. Customer-inu kittunna gunavum ningalude margin-um nokki nirakkidoo, adutha batch-il test cheyyoo; nilavilullavarkku pazhaya nirakku thudaraam. Ningal nirakku test cheythittundo?")

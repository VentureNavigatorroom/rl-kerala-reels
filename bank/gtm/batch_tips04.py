# gtm tips 04 (4 Dec, 08:17 refill), theme="tip", SHORT format. CURRICULUM gtm angles 9 (marketplace charges, link price) and
# 11 (referrals as a channel). Facts only from topics.FACTS_GTM / FACTS_PRICE (marketplace charges are a cost). No statistics.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("jmt011", "d2c_launch", "A", "courier", "മാർക്കറ്റ്പ്ലേസിൽ\nലിസ്റ്റ് ചെയ്തു.\nലാഭം എവിടെ?", [
 ("A", "wide", "അരവിന്ദേ, ഓൺലൈൻ മാർക്കറ്റ്പ്ലേസിൽ ഓർഡർ കൂടി. പക്ഷേ കയ്യിൽ ഒന്നും ബാക്കിയില്ല."),
 ("V", "V", "ജയേ, അവരുടെ കമ്മീഷൻ, ഡെലിവറി, തിരിച്ചുവരുന്ന ഓർഡറുകൾ ചെലവിൽ കൂട്ടിയോ?"),
 ("A", "A", "ഇല്ല. ഇന്ന് തന്നെ ഒരു ഓർഡറിന്റെ മുഴുവൻ കണക്ക് എഴുതാം."),
 ("V", "wide", "ഓർഡർ എണ്ണമല്ല, ബാക്കി വരുന്നതാണ് കച്ചവടം.")],
 "ഓർഡർ എണ്ണമല്ല,\nബാക്കി വരുന്നതാണ്", topics.CTA_GTM, theme="tip",
 cap_ml="ടിപ്പ്: ഓൺലൈൻ മാർക്കറ്റ്പ്ലേസിൽ ലിസ്റ്റ് ചെയ്യും മുമ്പ് ഒരു ഓർഡറിന്റെ മുഴുവൻ ചെലവ് എഴുതൂ: അവരുടെ കമ്മീഷൻ, പാക്കിംഗ്, ഡെലിവറി, തിരിച്ചുവരുന്ന ഓർഡറുകൾ, ജിഎസ്ടി. എന്നിട്ടും മാർജിൻ ബാക്കിയുണ്ടെങ്കിൽ മാത്രം ആ ചാനൽ. നിങ്ങൾ ഏത് മാർക്കറ്റ്പ്ലേസിലാണ്?",
 cap_en="Tip: before you list on an online marketplace, write the full cost of one order: their commission, packing, delivery, returns and GST. Use that channel only if a margin is still left. Which marketplace are you on?",
 cap_mg="Tip: online marketplace-il list cheyyum mumbu oru order-inte muzhuvan chelavu ezhuthoo: avarude commission, packing, delivery, thirichuvarunna order-ukal, GST. Ennittum margin baakkiyundenkil maathram aa channel. Ningal ethu marketplace-ilaanu?")

duo("jmt012", "first_customers", "B", "foodcourt", "സന്തോഷമുള്ള കസ്റ്റമർ.\nഒരു ചോദ്യം\nചോദിച്ചോ?", [
 ("A", "wide", "ഡെന്നിസേ, കാറ്ററിംഗ് കഴിഞ്ഞ് കസ്റ്റമർ നന്നായി എന്ന് പറഞ്ഞു. അത്ര മതിയോ?"),
 ("V", "V", "മരിയേ, അന്ന് തന്നെ ചോദിക്ക്: ഇത് വേണ്ടുന്ന ആരെയെങ്കിലും അറിയാമോ?"),
 ("A", "A", "എന്നിട്ട് ആരിലൂടെ വന്നു എന്ന് ഷീറ്റിൽ എഴുതാം."),
 ("V", "wide", "നല്ല വാക്കിന് ശേഷം നല്ല ചോദ്യം.")],
 "നല്ല വാക്കിന് ശേഷം\nനല്ല ചോദ്യം", topics.CTA_FIRSTSALE, theme="tip",
 cap_ml="ടിപ്പ്: ഒരു കസ്റ്റമർ സന്തോഷം പറഞ്ഞ അതേ ദിവസം ചോദിക്കൂ: ഇത് വേണ്ടുന്ന ആരെയെങ്കിലും അറിയാമോ? റെഫറലുകൾ നല്ല ഒരു ചാനലാണ്; ഓരോ പുതിയ കസ്റ്റമറും ആരിലൂടെ വന്നു എന്ന് ഷീറ്റിൽ എഴുതൂ. നിങ്ങളുടെ ആദ്യ കസ്റ്റമർമാർ എങ്ങനെ വന്നു?",
 cap_en="Tip: on the same day a customer says they're happy, ask: do you know anyone who needs this? Referrals are a strong channel; note in a sheet who brought each new customer. How did your first customers find you?",
 cap_mg="Tip: oru customer santhosham paranja athe divasam chodikku: ithu vendunna aareyenkilum ariyaamo? Referral-ukal nalla oru channel aanu; oro puthiya customer-um aariloode vannu ennu sheet-il ezhuthoo. Ningalude aadya customer-maar engane vannu?")

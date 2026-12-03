# PG tips 04 (3 Dec 12:17 refill): duo3d tip scenes. theme="tip". Facts only from topics.FACTS_PG. No gateway named, no fees, never promise activation.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_GATEWAY, CTA_PAYMENT = topics.CTA_GATEWAY, topics.CTA_PAYMENT

duo("pgt006", "proprietor_pg", "B", "home", "ഒറ്റയ്ക്കുള്ള ബിസിനസ്.\nഗേറ്റ്‌വേ KYC-ക്ക്\nഈ 3 പേപ്പർ", [
 ("A","wide","അജിത്തേ, എന്റെ ഹോം ബേക്കിംഗിന് ഓൺലൈൻ പേയ്മെന്റ് വേണം. കമ്പനി ഇല്ല, ഞാൻ മാത്രം."),
 ("V","V","സൗമ്യേ, പ്രൊപ്രൈറ്റർക്കും KYC ഉണ്ട്. KYC എന്നാൽ നിങ്ങൾ ആരെന്ന് ഉറപ്പാക്കുന്ന പരിശോധന."),
 ("V","wide","ഒന്ന്: തിരിച്ചറിയൽ, വിലാസ രേഖ. രണ്ട്: ബിസിനസ് ഉണ്ടെന്ന രേഖ. മൂന്ന്: ബാങ്ക് വിവരങ്ങൾ."),
 ("A","A","മൂന്നിലും പേര് ഒന്നാകണോ?"),
 ("V","V","അതേ. ഒരു അക്ഷരം തെറ്റിയാൽ പോലും ആക്ടിവേഷൻ വൈകാം.")],
 "ഐഡി, ബിസിനസ് രേഖ,\nബാങ്ക്", CTA_GATEWAY, theme="tip",
 cap_ml="പ്രൊപ്രൈറ്റർഷിപ്പിന് (ഉടമയും ബിസിനസും ഒന്ന്) പേയ്മെന്റ് ഗേറ്റ്‌വേ KYC: തിരിച്ചറിയൽ, വിലാസ രേഖ, ബിസിനസ് രേഖ, ബാങ്ക് വിവരങ്ങൾ. പേര് എല്ലായിടത്തും ഒന്നാകണം. ആക്ടിവേഷൻ ആർക്കും ഉറപ്പ് പറയാനാകില്ല. നിങ്ങളുടെ ബിസിനസ് രേഖ ഏതാണ്?",
 cap_en="Payment gateway KYC for a proprietorship (owner and business as one): identity and address proof, a business proof, and bank details, with the same name everywhere. No one can promise activation. Which business proof do you have?",
 cap_mg="Proprietorship-nu (udamayum business-um onnu) payment gateway KYC: identity, address proof, business proof, bank details. Peru ellaayidathum onnaakanam. Activation aarkkum urappu parayaanaakilla. Ningalude business proof ethaanu?")

duo("pgt007", "app_founder_pg", "B", "metro", "ഗേറ്റ്‌വേ ഫോമിൽ\nവെബ്സൈറ്റ് ലിങ്ക്\nചോദിക്കുന്നു", [
 ("A","wide","റോഷനേ, ഗേറ്റ്‌വേ അപേക്ഷയിൽ വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് ലിങ്ക് ചോദിക്കുന്നു. പോളിസി പേജ് ഇല്ല."),
 ("V","V","മീരേ, ചില വലിയ ഗേറ്റ്‌വേകൾ ഇപ്പോൾ തുടക്കത്തിൽ പോളിസി പേജ് ചോദിക്കാറില്ല."),
 ("A","A","അപ്പോ ലിങ്ക് വേണ്ടേ?"),
 ("V","wide","ലിങ്കും ആപ്പ് വിവരവും സാധാരണ ചോദിക്കും. എന്ത് വിൽക്കുന്നു എന്ന് വ്യക്തമായി കാണണം."),
 ("V","V","ലിങ്ക് തുറക്കുന്നുണ്ടോ എന്ന് അയക്കും മുമ്പ് നോക്ക്.")],
 "ലിങ്ക് റെഡി,\nകാര്യം വ്യക്തം", CTA_PAYMENT, theme="tip",
 cap_ml="ചില പ്രധാന ഗേറ്റ്‌വേകൾ ഇപ്പോൾ തുടക്കത്തിൽ വെബ്സൈറ്റ് പോളിസി പേജുകൾ ചോദിക്കാറില്ല, പക്ഷേ വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് വിവരങ്ങൾ സാധാരണ ചോദിക്കും. ലിങ്ക് തുറക്കുന്നുണ്ടോ, എന്ത് വിൽക്കുന്നു എന്ന് കാണുന്നുണ്ടോ എന്ന് നോക്കുക. നിങ്ങളുടെ ലിങ്ക് റെഡിയാണോ?",
 cap_en="Some major gateways no longer ask for website policy pages at onboarding, but website or app details are commonly asked. Check that the link opens and clearly shows what you sell. Is your link ready?",
 cap_mg="Chila pradhaana gateway-kal ippol thudakkathil website policy pages chodikkaarilla, pakshe website allenkil app vivarangal saadhaarana chodikkum. Link thurakkunnundo, enthu vilkkunnu ennu kaanunnundo ennu nokkuka. Ningalude link ready aano?")

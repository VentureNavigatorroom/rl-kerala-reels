# pg tips 04 (3 Dec): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_PG. No gateway names, fees, recommendations or activation promises.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_GATEWAY, CTA_PAYMENT = topics.CTA_GATEWAY, topics.CTA_PAYMENT

# tip: what changed in 2026 for company KYC (MOA/AOA added; policy pages dropped at onboarding at some gateways; site/app details still asked)
duo("pgt008", "new_company_pg", "B", "office", "2026-ൽ ഗേറ്റ്‌വേ KYC:\nഒന്ന് കൂടി,\nഒന്ന് കുറഞ്ഞു", [
 ("A", "wide", "രാഹുലേ, കമ്പനിക്ക് ഗേറ്റ്‌വേ അപേക്ഷിക്കുന്നു. പഴയൊരു ലിസ്റ്റ് നോക്കി രേഖകൾ ഒരുക്കി. പോരേ?"),
 ("V", "V", "നേഹേ, 2026 ജനുവരി മുതൽ ചില ഗേറ്റ്‌വേകൾ ഒന്ന് കൂടി ചോദിക്കുന്നു: MOA-യും AOA-യും. കമ്പനിയുടെ സ്ഥാപക രേഖയും ഉള്ളിലെ നിയമങ്ങളും."),
 ("A", "A", "കുറഞ്ഞതോ?"),
 ("V", "V", "ചില വലിയ ഗേറ്റ്‌വേകൾ തുടക്കത്തിൽ പോളിസി പേജുകൾ ചോദിക്കുന്നില്ല. പക്ഷേ വെബ്സൈറ്റിന്റെയോ ആപ്പിന്റെയോ വിവരം സാധാരണ ചോദിക്കും."),
 ("A", "wide", "അപ്പോൾ പഴയ ലിസ്റ്റ് മാറ്റിവെച്ച്, അപേക്ഷിക്കുന്ന ഗേറ്റ്‌വേയുടെ ഇപ്പോഴത്തെ ലിസ്റ്റ് നോക്കാം."),
 ("V", "wide", "പഴയ ലിസ്റ്റ്, പുതിയ കാത്തിരിപ്പ്.")],
 "പഴയ ലിസ്റ്റ്,\nപുതിയ കാത്തിരിപ്പ്", CTA_GATEWAY, theme="tip",
 cap_ml="2026-ൽ കമ്പനിയുടെ ഗേറ്റ്‌വേ KYC-യിൽ മാറ്റം: ജനുവരി മുതൽ ചില ഗേറ്റ്‌വേകൾ MOA-യും AOA-യും (സ്ഥാപക രേഖയും ഉള്ളിലെ നിയമങ്ങളും) കൂടി ചോദിക്കുന്നു. ചില വലിയ ഗേറ്റ്‌വേകൾ തുടക്കത്തിൽ പോളിസി പേജുകൾ ചോദിക്കുന്നില്ല, പക്ഷേ വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് വിവരം സാധാരണ ചോദിക്കും. നിങ്ങൾ നോക്കിയത് ഏത് വർഷത്തെ ലിസ്റ്റ്?",
 cap_en="Company gateway KYC changed in 2026: from January some gateways also ask for the MOA and AOA (the company's founding document and internal rules). Some major gateways no longer need website policy pages at onboarding, but website or app details are commonly asked. How old is the checklist you used?",
 cap_mg="2026-il companyude gateway KYC-yil maattam: January muthal chila gateway-kal MOA-yum AOA-yum koodi chodikkunnu. Chila valiya gateway-kal thudakkatthil policy pages chodikkunnilla, pakshe website allenkil app vivaram saadhaarana chodikkum. Ningal nokkiyathu ethu varshatthe list?")

# tip: quick count for the UBO declaration - who holds above 10%, read from the share record, not memory
duo("pgt009", "app_founder_pg", "B", "metro", "ഗേറ്റ്‌വേ ഫോം:\n\"10%-ൽ കൂടുതൽ\nആർക്കൊക്കെ?\"", [
 ("A", "wide", "കിരണേ, ഗേറ്റ്‌വേ ഫോമിൽ UBO ഡിക്ലറേഷൻ. നമ്മുടെ ആപ്പ് കമ്പനിയിൽ ആരുടെയൊക്കെ പേര് വേണം?"),
 ("V", "V", "അഞ്ജലീ, UBO എന്നാൽ ബിസിനസിന്റെ യഥാർത്ഥ ഉടമ. ഷെയർ രേഖ എടുത്ത് 10%-ൽ കൂടുതൽ ഉള്ളവരെ എണ്ണുക."),
 ("A", "A", "ഞാൻ 47%, നീ 45%, ആദ്യ ഇൻവെസ്റ്റർ 8%."),
 ("V", "V", "അപ്പോൾ നമ്മൾ രണ്ടുപേർ. 8% ഉള്ളയാൾ 10%-ന് താഴെയാണ്. ഷെയർ രേഖയിലെ അതേ അക്കങ്ങൾ ഫോമിലും."),
 ("A", "wide", "ഓർമ്മയിൽ നിന്ന് എഴുതാതെ, രേഖ നോക്കി എഴുതാം."),
 ("V", "wide", "ശതമാനം ഓർമ്മയിൽ നിന്നല്ല, രേഖയിൽ നിന്ന്.")],
 "ശതമാനം ഓർമ്മയിൽ നിന്നല്ല,\nരേഖയിൽ നിന്ന്", CTA_PAYMENT, theme="tip",
 cap_ml="ഗേറ്റ്‌വേയുടെ UBO ഡിക്ലറേഷൻ (യഥാർത്ഥ ഉടമകളുടെ വിവരം): കമ്പനിയിൽ 10%-ൽ കൂടുതൽ ഷെയറുള്ളവരെയാണ് ചോദിക്കുന്നത്. ഓർമ്മയിൽ നിന്നല്ല, ഷെയർ രേഖ നോക്കി എണ്ണൂ; അതേ അക്കങ്ങൾ ഫോമിലും. നിങ്ങളുടെ കമ്പനിയിൽ എത്ര പേർ?",
 cap_en="A gateway's UBO (ultimate beneficial owner) declaration asks about holders above 10% of the company. Count them from the share record, not from memory, and put the same figures on the form. How many are there in your company?",
 cap_mg="Gateway-yude UBO declaration: companyil 10%-il kooduthal share ullavareyaanu chodikkunnathu. Ormmayil ninnalla, share rekha nokki ennoo; athe akkangal form-ilum. Ningalude companyil ethra per?")

# sweat toon 02 (3 Dec, 08:17 run): "ഡെന്നിസിന്റെ ഷെയർ ഡീൽ" eps 5-6 (accounts and IP in the company's name; advisor equity). Facts only from topics.FACTS_SWEAT.
# Never say an agency can get sweat equity, never "no tax", no standard %, no company value, no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "ഡെന്നിസിന്റെ ഷെയർ ഡീൽ"

toon("swx05", "dev_for_equity", "B", {"A": "ഡെന്നിസ്", "B": "അമ്മൂമ്മ", "C": "മരിയ"}, "ആപ്പ് ലൈവ് ആയി.\nസ്റ്റോർ അക്കൗണ്ട്\nഡെവലപ്പറുടെ പേരിൽ", [
 ("C", "ഡെന്നിസേ, ആപ്പ് സ്റ്റോറിലും പ്ലേ സ്റ്റോറിലും ലൈവ്! പക്ഷേ രണ്ട് അക്കൗണ്ടും നമ്മുടെ ഡെവലപ്പറുടെ സ്വന്തം പേരിലാ."),
 ("A", "അമ്മൂമ്മേ, അവന് ഷെയറും കൊടുത്തല്ലോ. പിന്നെന്ത് പ്രശ്നം?"),
 ("B", "മോനേ, നാളെ അവൻ പിണങ്ങി പോയാൽ ആപ്പും കോഡും ഡൊമെയ്നും ക്ലൗഡും അവന്റെ കൈയിൽ. ഇൻവെസ്റ്റർ ആദ്യം ചോദിക്കുന്നതും ഇതാ."),
 ("A", "അപ്പോ എന്ത് ചെയ്യണം?"),
 ("B", "എല്ലാ അക്കൗണ്ടും കമ്പനിയുടെ പേരിൽ, നീ അഡ്മിൻ. ചെയ്ത എല്ലാ പണിയുടെയും ഐപി കമ്പനിക്ക് എന്ന് ഇപ്പോൾ തന്നെ എഴുതി ഒപ്പിടണം.")],
 dict(title="ആരുടെ പേരിൽ?", rows=[("കോഡ്, ഗിറ്റ്ഹബ്", "കമ്പനി"), ("ആപ്പ് സ്റ്റോർ, പ്ലേ സ്റ്റോർ", "കമ്പനി"), ("ഡൊമെയ്ൻ, ക്ലൗഡ്", "കമ്പനി"), ("അഡ്മിൻ", "ഫൗണ്ടർ")], total=("ഐപി", "കമ്പനിക്ക് എഴുതി കൈമാറണം")),
 ["ഷെയർ കൊടുക്കും മുമ്പ് അക്കൗണ്ടുകൾ കമ്പനിയുടെ പേരിലാക്കുക.", "ഐപി കൈമാറ്റം വാക്കിലല്ല, ഒപ്പിട്ട കടലാസിൽ."],
 "ആപ്പ് നിന്റേത്,\nഅക്കൗണ്ട് അവന്റേതോ?", topics.CTA_DEVSHARE, mentor="B", series=SER, ep=5, next="അഡ്വൈസർക്ക് എത്ര ഷെയർ?", scene="office", theme="faq",
 cap_ml="ആപ്പ് ലൈവ്, പക്ഷേ ആപ്പ് സ്റ്റോർ, പ്ലേ സ്റ്റോർ, ഗിറ്റ്ഹബ്, ഡൊമെയ്ൻ, ക്ലൗഡ് അക്കൗണ്ടുകൾ ഡെവലപ്പറുടെ പേരിലാണോ? എല്ലാം കമ്പനിയുടെ പേരിൽ, ഫൗണ്ടർ അഡ്മിൻ ആയി; ചെയ്ത പണിയുടെ ഐപി (ബൗദ്ധിക സ്വത്ത്) കമ്പനിക്ക് എഴുതി കൈമാറുക. ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസിൽ ഇത് നോക്കും. നിങ്ങളുടെ അക്കൗണ്ടുകൾ ആരുടെ പേരിലാ?",
 cap_en="App is live, but are the App Store, Play Store, GitHub, domain and cloud accounts in the developer's name? Move them all to the company's name with the founder as admin, and get a signed assignment of all IP (intellectual property) to the company. Investors check this in due diligence. Whose name are your accounts in?",
 cap_mg="App live, pakshe App Store, Play Store, GitHub, domain, cloud accounts developer-ude peril aano? Ellaam company-yude peril, founder admin aayi; cheytha paniyude IP company-kku ezhuthi kaimaaruka. Investor due diligence-il ithu nokkum. Ningalude accounts aarude peril aa?")

toon("swx06", "advisor_equity", "A", {"A": "ഡെന്നിസ്", "B": "അമ്മൂമ്മ", "C": "മരിയ"}, "ഒരു കോഫി മീറ്റിംഗ്.\n\"അഡ്വൈസർ ആവാം,\nഷെയർ തരണം\"", [
 ("C", "ഡെന്നിസേ, ആ സീനിയർ സാർ അഡ്വൈസർ ആവാം എന്ന്. പക്ഷേ ആദ്യം തന്നെ ഷെയർ വേണം എന്ന്."),
 ("A", "അമ്മൂമ്മേ, ഒരു കോഫി മീറ്റിംഗ് കഴിഞ്ഞതേ ഉള്ളൂ. എത്ര കൊടുക്കണം? സാധാരണ എത്രയാ?"),
 ("B", "സാധാരണ എന്നൊരു ശതമാനം ഇല്ല മോനേ. പക്ഷേ ഒരു പരിധി നീ തന്നെ വെക്കണം."),
 ("A", "ഒറ്റയടിക്ക് കൊടുക്കണോ?"),
 ("B", "വേണ്ട. സഹായിക്കുന്ന കാലത്ത് മാത്രം കുറേശ്ശേ വെസ്റ്റിംഗ്, നിർത്തിയാൽ ബാക്കി ഇല്ല. കിട്ടുന്നയാൾക്ക് ടാക്സ് വരാമെന്നും പറയണം.")],
 dict(title="അഡ്വൈസർ ഷെയർ", rows=[("പരിധി", "ഫൗണ്ടർ മുൻകൂട്ടി വെക്കുന്നു"), ("വെസ്റ്റിംഗ്", "സഹായിക്കുന്ന കാലത്ത് മാത്രം"), ("നിർത്തിയാൽ", "ബാക്കി ഇല്ല"), ("ടാക്സ്", "കിട്ടുന്നയാൾക്ക് വരാം")], total=("എഴുത്ത്", "ഒപ്പിട്ട കരാർ")),
 ["കോഫിക്ക് ഷെയർ ഇല്ല, സഹായത്തിന് മാത്രം.", "പോയവരുടെ കൈയിലെ ഷെയർ ഇൻവെസ്റ്ററെ പേടിപ്പിക്കും."],
 "കോഫിക്ക് ഷെയർ ഇല്ല,\nസഹായത്തിന് മാത്രം", topics.CTA_SWEAT, mentor="B", series=SER, ep=6, next="പോയവന്റെ കൈയിലെ ഷെയർ", scene="teashop", theme="faq",
 cap_ml="അഡ്വൈസർ ആദ്യം തന്നെ ഷെയർ ചോദിച്ചോ? \"സാധാരണ\" എന്നൊരു ശതമാനം ഇല്ല; അഡ്വൈസർ ഷെയറിന് ഒരു പരിധി വെക്കുക, സഹായിക്കുന്ന കാലത്ത് മാത്രം വെസ്റ്റ് ചെയ്യുന്ന രീതി, നിർത്തിയാൽ ബാക്കി ഇല്ല. ഷെയർ കിട്ടുന്നയാൾക്ക് ടാക്സ് വരാം. നിങ്ങളുടെ അഡ്വൈസർമാർക്ക് എഴുതിയ കരാറുണ്ടോ?",
 cap_en="An advisor asked for shares upfront? There is no 'standard' percentage; cap advisor equity, let it vest only while they actually help, and stop it if they stop. The person receiving shares can be taxed. Do your advisors have a signed agreement?",
 cap_mg="Advisor aadyam thanne share chodicho? 'Saadhaarana' ennoru shathamaanam illa; advisor share-inu oru paridhi vekkuka, sahaayikkunna kaalathu maathram vest cheyyunna reethi, nirthiyaal baakki illa. Share kittunnayaalkku tax varaam. Ningalude advisors-inu ezhuthiya karaarundo?")

# Toon batch 04 for tm (1 Dec, 04:17 run), episodes 8-9 of "ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്" (season 2). Facts only from topics.FACTS_TM.
# Never fees, never a promise of registration.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("tmx08", "food_brand", "B", {"A": "ദിവ്യ", "B": "അമ്മൂമ്മ", "C": "നിഖിൽ"}, "കേക്കിന് ട്രേഡ്മാർക്ക്\nഉണ്ട്. ഇനി അതേ\nപേരിൽ കഫേ", [
 ("C", "ദിവ്യേ, കേക്ക് ബ്രാൻഡിന് ട്രേഡ്മാർക്ക് ഉണ്ടല്ലോ. അതേ പേരിൽ കഫേ തുടങ്ങിയാൽ അതും സേഫ്."),
 ("A", "അമ്മൂമ്മേ, കഫേയ്ക്കും അതേ സംരക്ഷണം കിട്ടുമോ?"),
 ("B", "ട്രേഡ്മാർക്ക് ക്ലാസ് തിരിച്ചാണ്. 45 ക്ലാസുണ്ട്. കേക്ക് സാധനങ്ങളുടെ ക്ലാസ്, കഫേ സേവനങ്ങളുടെ ക്ലാസ്."),
 ("A", "അപ്പോ കഫേയ്ക്ക് വേറെ ഫയൽ ചെയ്യണോ?"),
 ("B", "അതെ. നീ ചെയ്യുന്ന ബിസിനസിന്റെ ക്ലാസിൽ. കഫേ ബോർഡ് വെക്കും മുമ്പ് ഫയൽ ചെയ്യുന്നതാണ് നല്ലത്.")],
 dict(title="ഒരു പേര്, പല ക്ലാസ്", rows=[("കേക്ക് (സാധനം)", "ഫയൽ ചെയ്തു"), ("കഫേ (സേവനം)", "വേറെ ഫയൽ വേണം"), ("ആകെ ക്ലാസുകൾ", "45")], total=("പുതിയ ബിസിനസ്", "പുതിയ ക്ലാസ് നോക്കുക")),
 ["പുതിയ ഉൽപ്പന്നമോ സേവനമോ തുടങ്ങുമ്പോൾ ക്ലാസ് നോക്കുക.", "ബോർഡിന് മുമ്പ് ഫയലിംഗ്."],
 "ഒരു പേര്,\nപല ക്ലാസ്", topics.CTA_BRAND, mentor="B", series="ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്", ep=8, next="ഇൻസ്റ്റ ഹാൻഡിൽ", scene="shop", theme="faq",
 cap_ml="ട്രേഡ്മാർക്ക് സംരക്ഷണം ക്ലാസ് തിരിച്ചാണ്. കേക്കിന് ഫയൽ ചെയ്ത പേര് കഫേ സേവനത്തെ സ്വയം സംരക്ഷിക്കില്ല; ആ ക്ലാസിലും ഫയൽ ചെയ്യണം. പുതിയ ബിസിനസ് തുടങ്ങുകയാണോ?",
 cap_en="Trademark protection works class by class. A name filed for cakes doesn't automatically protect a cafe service; file in that class too. Starting something new?",
 cap_mg="Trademark samrakshanam class thirichaanu. Cake-inu file cheytha peru cafe sevanathe swayam samrakshikkilla; aa class-ilum file cheyyanam. Puthiya business thudangukayaano?")

toon("tmx09", "d2c_brand", "B", {"A": "ദിവ്യ", "B": "അമ്മൂമ്മ", "C": "നിഖിൽ"}, "ഇൻസ്റ്റ ഹാൻഡിൽ\nകിട്ടി, ഡൊമെയ്നും.\nഇനി പേര് നമ്മുടേത്?", [
 ("C", "ദിവ്യേ, പുതിയ ബ്രൗണി ബ്രാൻഡിന് ഇൻസ്റ്റ ഹാൻഡിലും വെബ്സൈറ്റ് അഡ്രസും കിട്ടി. ഇനി ആ പേര് നമ്മുടേത്!"),
 ("A", "അമ്മൂമ്മേ, അത് മതിയോ?"),
 ("B", "ഹാൻഡിലും അഡ്രസും വാടകക്കെട്ടിടം പോലെ. പേരിന്റെ നിയമപരമായ അവകാശം ട്രേഡ്മാർക്ക് ആണ്."),
 ("A", "അപ്പോ ഫയൽ ചെയ്താൽ?"),
 ("B", "ഫയൽ ചെയ്താൽ ടിഎം ചിഹ്നം ഇടാം. രജിസ്ട്രേഷൻ കിട്ടിയാൽ മാത്രം ആർ ചിഹ്നം.")],
 dict(title="പേര് ആരുടേത്?", rows=[("ഇൻസ്റ്റ ഹാൻഡിൽ", "അവകാശമല്ല"), ("വെബ്സൈറ്റ് അഡ്രസ്", "അവകാശമല്ല"), ("ട്രേഡ്മാർക്ക്", "നിയമ അവകാശം")], total=("ഫയലിംഗ്", "ആദ്യ പടി")),
 ["ഹാൻഡിൽ എടുക്കുന്ന ദിവസം തന്നെ ട്രേഡ്മാർക്ക് സെർച്ച് ചെയ്യുക.", "ടിഎം ഫയലിംഗിന് ശേഷം, ആർ രജിസ്ട്രേഷന് ശേഷം."],
 "ഹാൻഡിൽ വാടക,\nട്രേഡ്മാർക്ക് ആധാരം", topics.CTA_TRADEMARK, mentor="B", series="ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്", ep=9, next="ഫ്രാഞ്ചൈസി ചോദ്യം", scene="shop", theme="faq",
 cap_ml="ഇൻസ്റ്റ ഹാൻഡിലും വെബ്സൈറ്റ് അഡ്രസും കിട്ടിയാൽ പേരിന്റെ നിയമ അവകാശം ആകില്ല. അതിന് ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യണം; ഫയൽ ചെയ്താൽ TM, രജിസ്ട്രേഷന് ശേഷം മാത്രം R. നിങ്ങളുടെ ബ്രാൻഡ് ഫയൽ ചെയ്തോ?",
 cap_en="Getting the Instagram handle and website address doesn't give you legal rights to a name. For that, file a trademark: TM after filing, R only after registration. Have you filed your brand?",
 cap_mg="Insta handle-um website address-um kittiyaal perinte niyama avakaasham aakilla. Athinu trademark file cheyyanam; file cheythaal TM, registration-nu shesham maathram R. Ningalude brand file cheytho?")

# Toon batch 04 for nda (1 Dec, 04:17 run), episodes 8-9 of "ഹന്നയുടെ ഡിസൈൻ ഏജൻസി" (season 2). Facts only from topics.FACTS_NDA.
# General information, not legal advice; no stamp duty amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("ndx08", "agency_client", "B", {"A": "ഹന്ന", "B": "അപ്പൂപ്പൻ", "C": "ആൽബിൻ"}, "എൻഡിഎ ഒപ്പിട്ടു.\nസ്റ്റാമ്പ് പേപ്പർ?\nഅത് പഴയ കാലം", [
 ("C", "ഹന്നേ, പുതിയ ക്ലയന്റുമായി എൻഡിഎ ഈമെയിലിൽ ഒപ്പിട്ടു. സ്റ്റാമ്പ് ഒക്കെ പഴയ കാലത്തെ കാര്യമല്ലേ?"),
 ("A", "അപ്പൂപ്പാ, എൻഡിഎക്ക് സ്റ്റാമ്പ് വേണോ?"),
 ("B", "എൻഡിഎ എന്നാൽ രഹസ്യം കാക്കാനുള്ള കരാർ. നന്നായി എഴുതി, സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്താലാണ് ബലം."),
 ("A", "സ്റ്റാമ്പ് ഇല്ലെങ്കിൽ?"),
 ("B", "തർക്കം വന്നാൽ ആദ്യം അത് ശരിയാക്കേണ്ടി വരും. ഒപ്പിടുമ്പോൾ തന്നെ ചെയ്യുന്നതാണ് എളുപ്പം.")],
 dict(title="ബലമുള്ള എൻഡിഎ", rows=[("നന്നായി എഴുതിയത്", "വേണം"), ("സ്റ്റാമ്പ് നിയമപ്രകാരം", "വേണം"), ("രണ്ട് പേരുടെയും ഒപ്പ്", "വേണം")], total=("ഈമെയിൽ ഒപ്പ് മാത്രം", "പകുതി പണി")),
 ["കരാർ ഒപ്പിടുന്ന ദിവസം തന്നെ സ്റ്റാമ്പിംഗ് നോക്കുക.", "കേരളത്തിലെ നിയമം അറിയുന്ന ഒരാളെ കാണിക്കുക."],
 "ഒപ്പ് മാത്രം പോരാ,\nസ്റ്റാമ്പും നോക്ക്", topics.CTA_NDA, mentor="B", series="ഹന്നയുടെ ഡിസൈൻ ഏജൻസി", ep=8, next="പൊതുവായ വിവരം", scene="office", theme="faq",
 cap_ml="എൻഡിഎ (രഹസ്യം കാക്കാനുള്ള കരാർ) ഇന്ത്യയിൽ നടപ്പാക്കാവുന്ന കരാറാണ്, നന്നായി എഴുതി സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്താൽ. ഈമെയിൽ ഒപ്പ് മാത്രം പോരാ. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ എൻഡിഎ സ്റ്റാമ്പ് ചെയ്തോ?",
 cap_en="An NDA is an enforceable contract in India if it is properly drafted and stamped as per the state's stamp law. An email signature alone isn't enough. General information only. Is your NDA stamped?",
 cap_mg="NDA (rahasyam kaakkaanulla karaar) India-yil nadappaakkaavunna karaaraanu, nannaayi ezhuthi sthaanathe stamp niyamaprakaaram stamp cheythaal. Email oppu maathram poraa. Pothuvaaya vivaram maathram. Ningalude NDA stamp cheytho?")

toon("ndx09", "freelancer_nda", "B", {"A": "ഹന്ന", "B": "അപ്പൂപ്പൻ", "C": "ആൽബിൻ"}, "\"എൻഡിഎ ഉണ്ട്.\nഇനി ഈ ഐഡിയ\nആരും തൊടരുത്\"", [
 ("C", "ഹന്നേ, ഫ്രീലാൻസർ എൻഡിഎ ഒപ്പിട്ടു. ഇനി നമ്മുടെ മിനിമൽ ലോഗോ സ്റ്റൈൽ ലോകത്ത് ആരും ഉപയോഗിക്കില്ല!"),
 ("A", "അപ്പൂപ്പാ, ശരിയാണോ?"),
 ("B", "ഇല്ല. എല്ലാവർക്കും അറിയാവുന്ന പൊതുവായ കാര്യം എൻഡിഎക്ക് കാക്കാനാവില്ല. മിനിമൽ സ്റ്റൈൽ എല്ലാരുടേതുമാണ്."),
 ("A", "അപ്പോ എന്ത് കാക്കും?"),
 ("B", "നമ്മുടെ ക്ലയന്റ് ലിസ്റ്റ്, നിരക്ക് കണക്കുകൾ, പുറത്ത് വരാത്ത ഡിസൈനുകൾ. സ്വന്തമായി വികസിപ്പിച്ചതും ഒഴിവാണ്.")],
 dict(title="എൻഡിഎ കാക്കുന്നത്", rows=[("പുറത്ത് വരാത്ത ഡിസൈൻ", "കാക്കും"), ("ക്ലയന്റ് ലിസ്റ്റ്", "കാക്കും"), ("പൊതുവായ സ്റ്റൈൽ", "കാക്കില്ല")], total=("എല്ലാരും അറിയുന്നത്", "രഹസ്യമല്ല")),
 ["രഹസ്യം എന്തെന്ന് കരാറിൽ വ്യക്തമായി എഴുതുക.", "ഒഴിവുകളും എത്ര കാലം എന്നതും എഴുതുക."],
 "പൊതുവായത്\nരഹസ്യമാക്കാനാവില്ല", topics.CTA_SECRET, mentor="B", series="ഹന്നയുടെ ഡിസൈൻ ഏജൻസി", ep=9, next="എത്ര കാലം", scene="office", theme="faq",
 cap_ml="എൻഡിഎക്ക് എല്ലാവർക്കും അറിയാവുന്ന പൊതുവായ കാര്യം കാക്കാനാവില്ല. നല്ല എൻഡിഎ രഹസ്യം എന്തെന്ന് വ്യക്തമായി പറയും, ഒഴിവുകൾ (പൊതുവായത്, സ്വന്തമായി വികസിപ്പിച്ചത്) എഴുതും, എത്ര കാലം എന്നും. നിങ്ങളുടെ എൻഡിഎയിൽ ഇതുണ്ടോ?",
 cap_en="An NDA cannot protect what is already public. A good NDA defines what is confidential, lists the exclusions (already public, independently developed) and the duration. Does yours?",
 cap_mg="NDA-kku ellaavarkkum ariyaavunna pothuvaaya kaaryam kaakkaanaavilla. Nalla NDA rahasyam enthennu vyakthamaayi parayum, ozhivukal ezhuthum, ethra kaalam ennum. Ningalude NDA-yil ithundo?")

# Toon batch 05 for tm (3 Dec), episode 10 of "ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്" (season 2): the franchise enquirer who filed a look-alike name.
# Facts only from topics.FACTS_TM. Never fees, never a promise of registration or of an opposition's result.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("tmx10", "copied_brand", "B", {"A": "ദിവ്യ", "B": "അമ്മൂമ്മ", "C": "നിഖിൽ"}, "ഫ്രാഞ്ചൈസി ചോദിച്ചു,\nഒപ്പിട്ടില്ല. ജേണലിൽ\nഅതുപോലൊരു പേര്", [
 ("C", "ദിവ്യേ, ഫ്രാഞ്ചൈസി ചോദിച്ച് വന്ന ആ ആൾ ഒപ്പിട്ടില്ലല്ലോ. ഇപ്പോ ജേണലിൽ നമ്മുടേത് പോലൊരു കേക്ക് ബ്രാൻഡ്, അയാളുടെ പേരിൽ!"),
 ("A", "അമ്മൂമ്മേ, ഈ ജേണൽ എന്താ? ഇനി നമുക്ക് എന്തെങ്കിലും ചെയ്യാൻ പറ്റുമോ?"),
 ("B", "ട്രേഡ് മാർക്ക്സ് രജിസ്ട്രി പ്രസിദ്ധീകരിക്കുന്ന ബ്രാൻഡുകളുടെ ഔദ്യോഗിക ലിസ്റ്റ് മോളേ. വന്ന് നാല് മാസത്തിനുള്ളിൽ എതിർപ്പ് കൊടുക്കാം."),
 ("C", "നാല് മാസമോ? എങ്കിൽ ക്രിസ്മസ് ഓർഡർ കഴിഞ്ഞ് സമാധാനമായി നോക്കാം."),
 ("B", "അങ്ങനെ നീട്ടിയാൽ വാതിൽ അടയും. പ്രസിദ്ധീകരിച്ച തീയതി ഇന്ന് കുറിക്ക്. രേഖകളുമായി ട്രേഡ്മാർക്ക് അറിയുന്ന ഒരാളെ ഈ ആഴ്ച കാണ്."),
 ("A", "ഇനി ആര് ബ്രാൻഡ് ചോദിച്ച് വന്നാലും, ഇടയ്ക്കിടെ ജേണലും ഒന്ന് തിരയും.")],
 dict(title="സമാന പേര് ജേണലിൽ", rows=[("പ്രസിദ്ധീകരിച്ച തീയതി", "ഇന്ന് കുറിക്കുക"), ("എതിർപ്പ്", "4 മാസത്തിനുള്ളിൽ"), ("നമ്മുടെ രേഖകൾ", "ഇന്നേ റെഡി")], total=("ഫലം", "രജിസ്ട്രി തീരുമാനിക്കും")),
 ["നാല് മാസം ഒരു വാതിലാണ്, അത് താനേ അടയും.", "ബ്രാൻഡ് ചോദിച്ച് വന്നവരുടെ പേര് ജേണലിൽ ഇടയ്ക്ക് തിരയുക."],
 "4 മാസം കഴിഞ്ഞാൽ\nവാതിൽ അടയും", topics.CTA_BRAND, mentor="B", series="ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്", ep=10, next="ബേക്കറി ആപ്പിനും അതേ പേര്?", scene="shop", theme="new",
 cap_ml="നിങ്ങളുടെ ബ്രാൻഡ് പോലൊരു പേര് ട്രേഡ് മാർക്ക്സ് ജേണലിൽ (രജിസ്ട്രി പ്രസിദ്ധീകരിക്കുന്ന ബ്രാൻഡുകളുടെ ഔദ്യോഗിക ലിസ്റ്റ്) കണ്ടോ? പ്രസിദ്ധീകരിച്ച് 4 മാസത്തിനുള്ളിൽ ആർക്കും എതിർപ്പ് (ഓപ്പോസിഷൻ) കൊടുക്കാം; അത് കഴിഞ്ഞാൽ ആ വഴി അടയും. തീരുമാനം രജിസ്ട്രിയുടേത്. ബ്രാൻഡുള്ള കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="A man who asked Divya for a franchise never signed, and months later a look-alike cake brand in his name appeared in the Trade Marks Journal (the Registry's official list of published brands). Anyone can oppose within 4 months of publication; after that the window closes. The Registry decides. Have you checked the journal for your brand?",
 cap_mg="Ningalude brand pole oru peru Trade Marks Journalil kando? Prasiddheekariccha 4 maasatthinullil aarkkum ethirppu (opposition) kodukkaam; athu kazhinjaal aa vazhi adayum. Theerumaanam registryudethu. Brand ulla koottukaaranu ayakkoo.")

# Toon batch 05 for nda (3 Dec), episode 10 of "ഹന്നയുടെ ഡിസൈൻ ഏജൻസി" (season 2): the NDA's duration ran out while the project went on.
# Facts only from topics.FACTS_NDA. General information, not legal advice; no stamp duty amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("ndx10", "agency_client", "B", {"A": "ഹന്ന", "B": "അപ്പൂപ്പൻ", "C": "ആൽബിൻ"}, "എൻഡിഎ ഒരു വർഷം.\nപ്രോജക്ട് ഇപ്പോൾ\nരണ്ടാം വർഷം", [
 ("C", "ഹന്നേ, ക്ലയന്റിന്റെ പുതിയ ലോഞ്ച് പ്ലാൻ ഇന്നലെ കിട്ടി. നമ്മുടെ പുതിയ ഡ്രാഫ്റ്റുകളും അയച്ചു. എൻഡിഎ ഉണ്ടല്ലോ, പേടിക്കണ്ട."),
 ("A", "അപ്പൂപ്പാ, ആ എൻഡിഎ ഒപ്പിട്ടത് കഴിഞ്ഞ വർഷം. കാലാവധി ഒരു വർഷം എന്നാ എഴുതിയത്."),
 ("B", "അപ്പോ കാലാവധി കഴിഞ്ഞു മോളേ. രഹസ്യം കാക്കാനുള്ള ഈ കരാർ തീർന്നാൽ ആ കടമയും അതിൽ എഴുതിയ പോലെ തീരാം."),
 ("C", "പ്രോജക്ട് ജീവനോടെ, എൻഡിഎ മാത്രം റിട്ടയർ ചെയ്തോ?"),
 ("B", "അതാണ് പറ്റിയത്. ഇനി എന്തെങ്കിലും പങ്കുവെക്കും മുമ്പ് പുതുക്കുക. ജോലി തീർന്ന ശേഷവും എത്ര കാലം രഹസ്യം വേണം എന്ന് എഴുതുക."),
 ("A", "ഇനി ഒപ്പിട്ട ദിവസവും തീരുന്ന ദിവസവും കലണ്ടറിൽ. തീരും മുമ്പ് ഒരു ഓർമ്മപ്പെടുത്തലും.")],
 dict(title="എൻഡിഎയുടെ കാലാവധി", rows=[("ഒപ്പിട്ട ദിവസം", "കലണ്ടറിൽ"), ("തീരുന്ന ദിവസം", "കലണ്ടറിൽ"), ("പുതിയ വിവരം", "പുതുക്കിയ ശേഷം മാത്രം")], total=("കാലാവധി കഴിഞ്ഞാൽ", "സംരക്ഷണം ഉറപ്പില്ല")),
 ["പ്രോജക്ടിന്റെ നീളമല്ല, രഹസ്യത്തിന്റെ ആയുസ്സാണ് കാലാവധി.", "ഇത് പൊതുവായ വിവരം; നിങ്ങളുടെ കരാർ അറിയുന്ന ഒരാളെ കാണിക്കുക."],
 "പ്രോജക്ട് നീണ്ടാൽ\nഎൻഡിഎയും നീട്ടുക", topics.CTA_NDA, mentor="B", series="ഹന്നയുടെ ഡിസൈൻ ഏജൻസി", ep=10, next="സപ്ലയർ ഫാക്ടറി കാണാൻ വരുന്നു", scene="office", theme="faq",
 cap_ml="എൻഡിഎ (രഹസ്യം കാക്കാനുള്ള കരാർ) ഒരു വർഷത്തേക്ക് ഒപ്പിട്ടു, പ്രോജക്ട് രണ്ടാം വർഷത്തിലും നടക്കുന്നു? കാലാവധി കഴിഞ്ഞ് പങ്കുവെച്ചതിന് സംരക്ഷണം ഉറപ്പില്ല. പുതിയ വിവരം കൊടുക്കും മുമ്പ് പുതുക്കുക, ജോലി കഴിഞ്ഞും എത്ര കാലം രഹസ്യം വേണം എന്ന് എഴുതുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ എൻഡിഎ എന്ന് തീരും?",
 cap_en="Hanna's agency signed a one-year NDA (non-disclosure agreement) and kept sharing drafts in the project's second year. Once the duration ends, the duty to keep secrets can end as written. Renew before sharing anything new, and write how long secrecy lasts after the work ends. General information, not legal advice. When does your NDA end?",
 cap_mg="NDA (rahasyam kaakkaanulla karaar) oru varshatthekku oppittu, project randaam varshatthilum nadakkunnu? Kaalaavadhi kazhinju pankuvecchathinu samrakshanam urappilla. Puthiya vivaram kodukkum mumpu puthukkuka, joli kazhinjum ethra kaalam rahasyam venam ennu ezhuthuka. Pothuvaaya vivaram maathram. Ningalude NDA ennu theerum?")

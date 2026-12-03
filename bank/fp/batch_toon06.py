# fp toon 06 (4 Dec): series "കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര", ep 11 (ep 10 teased "ഇൻവെസ്റ്റർക്ക് അയച്ച അക്കം മാറി"): the projection sent to an investor is no longer true; tell them first, with the changed assumptions.
# Facts only from topics.FACTS_FP. No fees. SHORT REELS rule: hook <= 7 words, 4 lines under 90 chars.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTION, CTA_FORECAST = topics.CTA_PROJECTION, topics.CTA_FORECAST
SER = "കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര"

toon("fpx11", "investor_pitch", "B", {"A": "കിരൺ", "B": "അമ്മൂമ്മ", "C": "അനഘ"}, "ഇൻവെസ്റ്റർക്ക് അയച്ച\nനമ്പർ മാറി.\nമിണ്ടണോ?", [
 ("C", "കിരണേ, ഇൻവെസ്റ്റർക്ക് അയച്ച പ്രൊജക്ഷൻ ഇനി ശരിയല്ല. അവർ ചോദിക്കും വരെ മിണ്ടണ്ട."),
 ("A", "അമ്മൂമ്മേ, മിണ്ടാതിരിക്കുന്നതല്ലേ സുരക്ഷിതം?"),
 ("B", "അവർ തനിയെ കണ്ടുപിടിച്ചാൽ എല്ലാ നമ്പറും സംശയിക്കും. പുതിയ നമ്പറും കാരണവും നീ തന്നെ അയക്ക്."),
 ("A", "ഊഹങ്ങളുടെ ഷീറ്റും കൂടെ വെക്കാം: എന്ത് മാറി, എന്തുകൊണ്ട്.")],
 dict(title="നമ്പർ മാറിയാൽ", rows=[("പഴയ പ്രൊജക്ഷൻ", "മാറിയെന്ന് പറയുക"), ("പുതിയ നമ്പർ", "ശരിക്കുള്ള വിൽപ്പനയോടെ"), ("ഊഹങ്ങളുടെ ഷീറ്റ്", "എന്ത് മാറി, എന്തുകൊണ്ട്")], total=("വിശ്വാസം", "നേരത്തെ പറഞ്ഞാൽ")),
 ["മോശം വാർത്ത അവർ കണ്ടുപിടിക്കും മുമ്പ് നീ പറയുക.", "ഓരോ പുതിയ നമ്പറിനും ഒരു വരി കാരണം എഴുതുക."],
 "നേരത്തെ പറഞ്ഞ മാറ്റം\nവിശ്വാസം കൂട്ടും", CTA_PROJECTION, mentor="B", series=SER, ep=11, next="അടുത്ത സീസൺ", scene="home", theme="new",
 cap_ml="കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര, എപ്പിസോഡ് 11: ഇൻവെസ്റ്റർക്ക് അയച്ച പ്രൊജക്ഷൻ വിൽപ്പന പതുക്കെയായതോടെ ഇനി ശരിയല്ല. മിണ്ടാതിരിക്കുന്നതിന് പകരം പുതിയ നമ്പറും മാറിയ ഊഹങ്ങളും (എഴുതിയ അസംപ്ഷൻസ്) കിരൺ തന്നെ അയക്കുന്നു. ശരിക്കുള്ള വിൽപ്പനയോട് ചേരാത്ത നമ്പറുകൾ വിശ്വാസം കളയും. നിങ്ങളുടെ അവസാന പ്രൊജക്ഷൻ ഇപ്പോഴും ശരിയാണോ?",
 cap_en="Kiran's Funding Journey, episode 11: the projection Kiran sent an investor is no longer true, because sales came slower. Instead of waiting to be asked, he sends the new numbers with the written assumptions that changed. Numbers that don't match real sales lose trust. Is your last projection still true?",
 cap_mg="Kiraninte funding yaathra, episode 11: investor-kku ayacha projection vilpana pathukkeyaayathode ini shariyalla. Mindaathirikkunnathinu pakaram puthiya number-um maariya oohangalum (ezhuthiya assumptions) Kiran thanne ayakkunnu. Shariykkulla vilpanayodu cheraattha number-ukal vishvaasam kalayum. Ningalude avasaana projection ippozhum shariyaano?")

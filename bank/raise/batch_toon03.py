# raise toon 03 (4 Dec, 04:17 refill): "അനഘയുടെ ആദ്യ റൗണ്ട്" ep 7, SHORT format (4 dialogue lines). One ask everywhere: the deck and
# the founder must say the same figure; staged raises show each stage's milestone. Facts only from topics.FACTS_RAISE.
# Never promise funding, an investor, a valuation, a return or a timeline; no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PRESEED, CTA_RAISE = topics.CTA_PRESEED, topics.CTA_RAISE
SER = "അനഘയുടെ ആദ്യ റൗണ്ട്"
CAST = {"A": ("അനഘ", "young_woman"), "B": ("അമ്മൂമ്മ", "ammachi"), "C": ("ഗോകുൽ", "young_man")}

toon("rzx07", "preseed_mvp", "B", CAST, "ഡെക്കിൽ ഒരു തുക.\nമീറ്റിംഗിൽ വേറൊന്ന്", [
 ("C", "അനഘേ, ഡെക്കിൽ ഒരു തുക. മീറ്റിംഗിൽ നീ പേടിച്ച് അതിന്റെ പകുതി പറഞ്ഞു."),
 ("A", "അമ്മൂമ്മേ, കുറച്ച് ചോദിച്ചാൽ എളുപ്പം കിട്ടില്ലേ?"),
 ("B", "രണ്ട് തുക കേട്ടാൽ വിശ്വാസം പോകും. ഘട്ടമായാണെങ്കിൽ ഓരോ ഘട്ടവും ഡെക്കിൽ എഴുത്."),
 ("A", "ശരി. ഒരു തുക: എന്തിന്, എന്ന് വരെ, അത് എന്ത് തെളിയിക്കും.")],
 {"title": "ഒരു ആസ്ക്", "rows": [("ഡെക്ക്", "ഒരേ തുക"), ("മീറ്റിംഗ്", "ഒരേ തുക"), ("ഘട്ടമായെങ്കിൽ", "ഓരോ മൈൽസ്റ്റോണും")], "total": ("വിശ്വാസം", "ഒരു സംഖ്യയിൽ")},
 ["ചോദിക്കുന്ന തുക എല്ലായിടത്തും ഒന്ന്.", "ഓരോ തുകയ്ക്കും ഒരു മൈൽസ്റ്റോൺ."], "ഒരു തുക,\nഎല്ലായിടത്തും", CTA_RAISE,
 mentor="B", series=SER, ep=7, next="ഇൻവെസ്റ്റർ ചോദിച്ചു: എത്ര കസ്റ്റമർ?", scene="office", theme="faq",
 cap_ml="അനഘയുടെ ആദ്യ റൗണ്ട്, എപ്പിസോഡ് 7: പിച്ച് ഡെക്കിൽ (ഇൻവെസ്റ്റർമാർക്ക് കാണിക്കുന്ന ചെറിയ സ്ലൈഡ് അവതരണം) ഒരു തുകയും മീറ്റിംഗിൽ അതിലും കുറഞ്ഞ തുകയും പറഞ്ഞാൽ ഇൻവെസ്റ്റർക്ക് വിശ്വാസം കുറയും. ചോദിക്കുന്ന തുക എല്ലായിടത്തും ഒന്ന്: എന്തിന്, എന്ന് വരെ, അടുത്ത റൗണ്ടിന് എന്ത് തെളിയിക്കും. ഘട്ടമായി എടുക്കുന്നെങ്കിൽ ഓരോ ഘട്ടത്തിന്റെയും മൈൽസ്റ്റോൺ ഡെക്കിൽ. ഫണ്ട് റെയ്സ് ചെയ്യുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Anagha's First Round, episode 7: if the pitch deck (the short slide presentation for investors) says one figure and the founder says a smaller one in the meeting, investors lose trust. One ask everywhere: for what, by when, and what it proves for the next round. If you raise in stages, show each stage's milestone in the deck. Send this to someone raising funds.",
 cap_mg="Anaghayude aadya round, episode 7: pitch deck-il (investor-maarkku kaanikkunna cheriya slide avatharanam) oru thukayum meeting-il athilum kuranja thukayum paranjaal investor-kku vishwaasam kurayum. Chodikkunna thuka ellaayidathum onnu: enthinu, ennu vare, adutha round-inu enthu theliyikkum. Ghattamaayi edukkunnenkil oro ghattathinteyum milestone deck-il. Fund raise cheyyunna oraalkku ayakkoo.")

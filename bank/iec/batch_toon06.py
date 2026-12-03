# iec toon 06 (4 Dec): import series "സാറയുടെ ആദ്യ ഇറക്കുമതി", ep 5 (ep 4 teased "അടുത്ത സീസൺ"): two importers, one GST-registered and one not; IGST paid at customs is credit only with GST registration (CURRICULUM iec add-on angle 9).
# Facts only from topics.FACTS_IEC (IMPORT CLEARANCE). No duty rates, no fees, no promised clearance times. SHORT REELS rule: hook <= 7 words, 4 lines under 90 chars.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_IEC, CTA_EXPORT = topics.CTA_IEC, topics.CTA_EXPORT
SER = "സാറയുടെ ആദ്യ ഇറക്കുമതി"

toon("iei05", "first_import", "B", {"A": "സാറ", "B": "അമ്മൂമ്മ", "C": "ആര്യ"}, "കസ്റ്റംസിൽ അടച്ച GST.\nസാറയ്ക്ക് ക്രെഡിറ്റ്,\nആര്യയ്ക്ക് ഇല്ല", [
 ("C", "സാറേ, കസ്റ്റംസിൽ ഡ്യൂട്ടിയുടെ കൂടെ IGST-യും അടച്ചു. അതും വെറും ചെലവല്ലേ?"),
 ("A", "എനിക്ക് അത് ക്രെഡിറ്റായി കിട്ടി. അമ്മൂമ്മേ, ആര്യയ്ക്ക് എന്താ കിട്ടാത്തത്?"),
 ("B", "IGST എന്നാൽ ഇറക്കുമതിക്കുള്ള GST. ക്രെഡിറ്റ് GST രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് മാത്രം."),
 ("C", "എനിക്ക് GST ഇല്ല. അടുത്ത ഓർഡറിന് മുമ്പ് അതാണ് ആദ്യ പണി!")],
 dict(title="കസ്റ്റംസിലെ IGST", rows=[("എന്താണ്", "ഇറക്കുമതിക്കുള്ള GST"), ("GST രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ", "ക്രെഡിറ്റ് എടുക്കാം"), ("ഇല്ലെങ്കിൽ", "ചെലവായി തന്നെ")], total=("ഓർഡറിന് മുമ്പ്", "GST രജിസ്ട്രേഷൻ നോക്കുക")),
 ["ആകെ ചെലവ് കണക്കാക്കുമ്പോൾ IGST ക്രെഡിറ്റ് കിട്ടുമോ എന്നും നോക്കുക.", "ബിൽ ഓഫ് എൻട്രിയും GST രേഖകളും ഒരുമിച്ച് സൂക്ഷിക്കുക."],
 "GST ഇല്ലെങ്കിൽ\nക്രെഡിറ്റും ഇല്ല", CTA_IEC, mentor="B", series=SER, ep=5, next="റീട്ടെയിൽ പായ്ക്കറ്റിലെ ലേബൽ", scene="office", theme="faq",
 cap_ml="സാറയുടെ ആദ്യ ഇറക്കുമതി, എപ്പിസോഡ് 5: ഇറക്കുമതിയിൽ കസ്റ്റംസിൽ അടയ്ക്കുന്ന IGST (ഇറക്കുമതിക്കുള്ള GST) GST രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് ക്രെഡിറ്റായി എടുക്കാം; രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ അത് ചെലവായി തന്നെ നിൽക്കും. ഓർഡർ ചെയ്യും മുമ്പ് ആകെ ചെലവിൽ ഇതും കണക്കാക്കൂ. നിങ്ങൾക്ക് GST രജിസ്ട്രേഷൻ ഉണ്ടോ?",
 cap_en="Sara's First Import, episode 5: two friends imported, both paid IGST (the GST on imports) at customs, but only Sara could claim it as credit, because only she is GST-registered. Without registration it stays a cost. Count this in your landed cost before you order. Are you GST-registered?",
 cap_mg="Saarayude aadya irakkumathi, episode 5: customs-il adaykkunna IGST (irakkumathikkulla GST) GST registration ullavarkku credit aayi edukkaam; registration illenkil athu chelavaayi thanne nilkkum. Order cheyyum mumbu aake chelavil ithum kanakkaakku. Ningalkku GST registration undo?")

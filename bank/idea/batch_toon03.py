# Idea validation toon 03 (4 Dec): series "വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്", ep 7 (ep 6 teased "ആദ്യ ജോലിക്കാരനെ എടുക്കണോ?"): before the first hire, find the harder side, customers or reliable suppliers (CURRICULUM idea angle 6).
# Facts only from topics.FACTS_IDEA. Never promise demand, sales, funding or results; no prices. SHORT REELS rule: hook <= 7 words, 4 lines under 90 chars.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_VALIDATE, CTA_IDEA = topics.CTA_VALIDATE, topics.CTA_IDEA
SER = "വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്"

toon("ivx07", "marketplace_idea", "B", {"A": "വിഷ്ണു", "B": "അപ്പൂപ്പൻ", "C": "മീര"}, "ഓർഡർ കൂടി.\nആദ്യം ഒരു\nസെയിൽസ് ആളെ?", [
 ("A", "അപ്പൂപ്പാ, ഓർഡർ ഇനിയും കൂട്ടാൻ ഒരു സെയിൽസ് ആളെ എടുക്കാൻ പോകുന്നു."),
 ("C", "പക്ഷേ കഴിഞ്ഞ മാസം അഞ്ച് ഓർഡർ റദ്ദായത് സപ്ലയർ വൈകിയിട്ടല്ലേ?"),
 ("B", "അപ്പോ പ്രയാസം കസ്റ്റമറല്ല, സപ്ലയറാണ്. ആളെ എടുക്കും മുമ്പ് പൊട്ടുന്ന ഭാഗം നോക്ക്."),
 ("A", "ആദ്യം ഉറപ്പുള്ള രണ്ട് സപ്ലയർ. സെയിൽസ് ആൾ അത് കഴിഞ്ഞ്.")],
 dict(title="ആളെ എടുക്കും മുമ്പ്", rows=[("ഓർഡർ റദ്ദായ കാരണം", "എണ്ണി നോക്കുക"), ("കസ്റ്റമർ കുറവെങ്കിൽ", "സെയിൽസ് ആലോചിക്കാം"), ("സപ്ലയർ വൈകുന്നെങ്കിൽ", "ആദ്യം സപ്ലൈ ശരിയാക്കുക")], total=("ആദ്യ ജോലിക്കാരൻ", "പൊട്ടുന്ന ഭാഗത്ത്")),
 ["പ്രശ്നം എവിടെ എന്ന് അക്കം നോക്കി തീരുമാനിക്കുക.", "ഉറപ്പുള്ള സപ്ലയർ ഇല്ലാതെ കൂടുതൽ ഓർഡർ പിടിക്കരുത്."],
 "പൊട്ടുന്നിടത്ത്\nആദ്യം ആൾ", CTA_IDEA, mentor="B", series=SER, ep=7, next="അടുത്ത സീസൺ", scene="shop", theme="new",
 cap_ml="വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്, എപ്പിസോഡ് 7: ഓർഡർ കൂട്ടാൻ സെയിൽസ് ആളെ എടുക്കും മുമ്പ് വിഷ്ണു കണ്ടത്: റദ്ദായ ഓർഡറുകൾ സപ്ലയർ വൈകിയതുകൊണ്ടായിരുന്നു. കസ്റ്റമറെ കിട്ടലാണോ ഉറപ്പുള്ള സപ്ലയറെ കിട്ടലാണോ പ്രയാസം എന്ന് ആദ്യം കണ്ടെത്തുക; ആദ്യ ജോലിക്കാരൻ ആ ഭാഗത്തേക്ക്. നിങ്ങളുടെ ബിസിനസിൽ ഏത് ഭാഗമാണ് പൊട്ടുന്നത്?",
 cap_en="Vishnu's Gift Box, episode 7: before hiring a salesperson to bring more orders, Vishnu sees that last month's cancelled orders came from a late supplier. Find out first whether customers or reliable suppliers are the harder side; the first hire goes where it breaks. Which side breaks in your business?",
 cap_mg="Vishnuvinte gift box, episode 7: order koottaan sales aale edukkum mumbu Vishnu kandathu: raddaaya order-ukal supplier vaikiyathukondaayirunnu. Customer-e kittalaano urappulla supplier-e kittalaano prayaasam ennu aadyam kandetthuka; aadya joli-kkaaran aa bhaagathekku. Ningalude business-il ethu bhaagamaanu pottunnathu?")

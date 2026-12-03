# Toon batch 05 for inv (3 Dec, 08:17 run), episodes 10-11 of "അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്" (season 2: the paperwork after the money).
# Facts only from topics.FACTS_INV. No fees, no promised funding.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("vx10", "founder_raising", "B", {"A": "അരുൺ", "B": "അപ്പൂപ്പൻ", "C": "ശരണ്യ"}, "എസ്എച്ച്എ ഒപ്പിട്ടു.\nആർട്ടിക്കിൾസ് പഴയത്.\nആരുടെ നിയമം ജയിക്കും?", [
 ("C", "അരുണേ, ഏഞ്ചലിന്റെ എസ്എച്ച്എ എല്ലാരും ഒപ്പിട്ടു. ടാഗ്-അലോംഗ്, ബോർഡ് സീറ്റ്, എല്ലാം അതിലുണ്ട്. ഇനി സമാധാനം."),
 ("A", "അപ്പൂപ്പാ, കമ്പനിയുടെ ആർട്ടിക്കിൾസ് രജിസ്റ്റർ ചെയ്തപ്പോഴുള്ളത് തന്നെയാ. അത് മാറ്റണോ?"),
 ("B", "മാറ്റണം. ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷൻ കമ്പനിയുടെ സ്വന്തം നിയമപുസ്തകമാണ്."),
 ("C", "എസ്എച്ച്എ ഒപ്പിട്ടത് പോരേ?"),
 ("B", "എസ്എച്ച്എയിലെ അവകാശങ്ങൾ കമ്പനിയെ കെട്ടണമെങ്കിൽ ആർട്ടിക്കിൾസിലും അതേപോലെ എഴുതിച്ചേർക്കണം.")],
 dict(title="എസ്എച്ച്എ അവകാശങ്ങൾ", rows=[("എസ്എച്ച്എ", "ഷെയർഹോൾഡർമാർ തമ്മിലുള്ള കരാർ"), ("ആർട്ടിക്കിൾസ്", "കമ്പനിയുടെ നിയമപുസ്തകം"), ("രണ്ടും ഒരുപോലെ", "അവകാശം ഉറപ്പ്")], total=("ആർട്ടിക്കിൾസ് മാറ്റാതെ", "തർക്കത്തിൽ ദുർബലം")),
 ["ഒപ്പിട്ട ഓരോ അവകാശവും ആർട്ടിക്കിൾസിൽ ഉണ്ടോ എന്ന് വരി വരിയായി നോക്കുക.", "കരാർ ഒരിടത്ത്, നിയമം വേറൊരിടത്ത് എന്നത് പിന്നീടുള്ള വഴക്കിന്റെ തുടക്കം."],
 "എസ്എച്ച്എ വാക്ക്,\nആർട്ടിക്കിൾസ് നിയമം", topics.CTA_INVEST, mentor="B", series="അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്", ep=10, next="ഒപ്പിട്ട ദിവസം മുതൽ", scene="office", theme="faq",
 cap_ml="ഇൻവെസ്റ്ററുമായി SHA (ഷെയർഹോൾഡർമാർ തമ്മിലുള്ള കരാർ) ഒപ്പിട്ടോ? ടാഗ്-അലോംഗ്, ബോർഡ് സീറ്റ്, ട്രാൻസ്ഫർ നിയന്ത്രണം പോലുള്ള അവകാശങ്ങൾ കമ്പനിയെ കെട്ടണമെങ്കിൽ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിലും എഴുതിച്ചേർക്കണം. നിങ്ങളുടെ ആർട്ടിക്കിൾസ് SHA-യുമായി ഒത്തുനോക്കിയോ?",
 cap_en="Signed an SHA (the agreement between shareholders) with your angel? Rights like tag-along, a board seat or transfer limits bind the company only once the Articles of Association are amended to match. Have you matched your Articles to the SHA?",
 cap_mg="Investor-umaayi SHA (shareholders thammilulla karaar) oppitto? Tag-along, board seat, transfer limits pole ulla avakaashangal company-ye kettanamenkil Articles of Association-ilum ezhuthicherkkanam. Ningalude Articles SHA-yumaayi othunokkiyo?")

toon("vx11", "angel", "B", {"A": "അരുൺ", "B": "അപ്പൂപ്പൻ", "C": "ശരണ്യ"}, "ഡീൽ നടന്നില്ല.\nഎന്നിട്ടും ലോയറുടെ ബിൽ\nനമ്മുടെ തലയിൽ", [
 ("C", "അരുണേ, രണ്ടാമത്തെ ഇൻവെസ്റ്റർ പിന്മാറി. ടേം ഷീറ്റ് ബാധകമല്ലല്ലോ, പിന്നെന്തിന് അവരുടെ ലോയറുടെ ബിൽ നമുക്ക്?"),
 ("A", "അപ്പൂപ്പാ, ടേം ഷീറ്റിലെ ഒരു വരിയും ബാധകമല്ല എന്നല്ലേ എല്ലാരും പറഞ്ഞത്?"),
 ("B", "മിക്കതും ബാധകമല്ല. പക്ഷേ ചില വരികൾ ഒപ്പിട്ട ദിവസം മുതൽ ബാധകം."),
 ("A", "ഏതൊക്കെ?"),
 ("B", "രഹസ്യസ്വഭാവം, മറ്റ് ഇൻവെസ്റ്റർമാരെ കാണില്ല എന്ന വാക്ക്, ചെലവ് ആര് വഹിക്കും, ഏത് നിയമം ബാധകം. ഡീൽ പൊളിഞ്ഞാലും ഇവ നിൽക്കും.")],
 dict(title="ടേം ഷീറ്റിൽ ബാധകമായവ", rows=[("രഹസ്യസ്വഭാവം", "ഒപ്പിട്ട ദിവസം മുതൽ"), ("എക്സ്ക്ലൂസിവിറ്റി", "ഒപ്പിട്ട ദിവസം മുതൽ"), ("ചെലവ്, ഏത് നിയമം", "ഒപ്പിട്ട ദിവസം മുതൽ")], total=("ബാക്കി വ്യവസ്ഥകൾ", "മിക്കതും ബാധകമല്ല")),
 ["ഒപ്പിടും മുമ്പ് ചെലവ് എന്ന വരി രണ്ടുവട്ടം വായിക്കുക.", "ബാധകമല്ലാത്ത കടലാസിലും ബാധകമായ വരികൾ ഒളിച്ചിരിക്കും."],
 "ബാധകമല്ലാത്ത കടലാസിലും\nബാധകമായ വരികൾ", topics.CTA_TERMSHEET, mentor="B", series="അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്", ep=11, next="പ്രവാസി ഏഞ്ചൽ", scene="office", theme="faq",
 cap_ml="ഡീൽ നടന്നില്ലെങ്കിലും ടേം ഷീറ്റിലെ ചില വരികൾ ബാധകമാണ്: രഹസ്യസ്വഭാവം, എക്സ്ക്ലൂസിവിറ്റി (മറ്റ് ഇൻവെസ്റ്റർമാരെ കാണില്ല എന്ന വാക്ക്), ചെലവ് ആര് വഹിക്കും, ഏത് നിയമം. ഒപ്പിടും മുമ്പ് ചെലവ് വരി വായിച്ചോ?",
 cap_en="Even if the deal falls through, some term sheet lines bind from signing: confidentiality, exclusivity (no-shop), who bears the costs and the governing law. Did you read the costs line before signing?",
 cap_mg="Deal nadannillenkilum term sheet-ile chila varikal baadhakam aanu: confidentiality, exclusivity (vere investors-ine kaanilla enna vaakku), costs aaru vahikkum, ethu niyamam. Oppidum munpu costs vari vaayicho?")

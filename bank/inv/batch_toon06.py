# Toon batch 06 for inv (3 Dec), episode 12 of "അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്" (season 2): the pravasi angel who is not taking the money back abroad.
# Facts only from topics.FACTS_INV. No fees, no promised funding.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("vx12", "nri_investor", "B", {"A": "അരുൺ", "B": "അപ്പൂപ്പൻ", "C": "ശരണ്യ"}, "മസ്കറ്റിലെ ഏഞ്ചൽ:\n\"ലാഭം നാട്ടിൽ മതി\"\nഎന്നിട്ടും RBI ഫോമിന് ഓട്ടം", [
 ("C", "അരുണേ, മസ്കറ്റിലെ ഏഞ്ചൽ പണം ഇടുന്നു. പ്രവാസി അല്ലേ, റിസർവ് ബാങ്കിന് എഫ്സി-ജിപിആർ റിപ്പോർട്ട് വേണം. ഓടണം!"),
 ("A", "അപ്പൂപ്പാ, പ്രവാസിയുടെ പണം ആയാൽ എല്ലാത്തിനും ആ ഫോം വേണ്ടേ?"),
 ("B", "ആദ്യം ഒരു ചോദ്യം മോനേ: അവന്റെ പണവും ലാഭവും പിന്നീട് വിദേശത്തേക്ക് തിരിച്ച് കൊണ്ടുപോകുമോ?"),
 ("C", "ഇല്ലെന്നാ പറഞ്ഞത്. ഗൾഫ് മതിയാക്കി നാട്ടിൽ കൂടാനാ പ്ലാൻ. ഇനി ചായയും പത്രവും മാത്രം."),
 ("B", "എങ്കിൽ നോൺ-റീപാട്രിയേഷൻ, അതായത് തിരിച്ചു കൊണ്ടുപോകാത്ത നിക്ഷേപം. നാട്ടിലെ നിക്ഷേപം പോലെ കാണും; എഫ്സി-ജിപിആർ വേണ്ട."),
 ("A", "ബാക്കി ചിറ്റപ്പന്റെ പണം പോലെ തന്നെ: അവന്റെ സ്വന്തം അക്കൗണ്ടിൽ നിന്ന്, പ്രത്യേക അക്കൗണ്ടിലേക്ക്, ഷെയർ കൊടുത്ത് പാസ്-3.")],
 dict(title="പ്രവാസി ഏഞ്ചൽ", rows=[("തിരിച്ചു കൊണ്ടുപോകും", "എഫ്സി-ജിപിആർ വേണം"), ("തിരിച്ചു കൊണ്ടുപോകില്ല", "നാട്ടിലെ നിക്ഷേപം പോലെ"), ("രണ്ടിലും", "സ്വന്തം അക്കൗണ്ട്, പാസ്-3")], total=("ആദ്യ ചോദ്യം", "പണം എങ്ങോട്ട് പോകും?")),
 ["പ്രവാസി ആണോ എന്നല്ല, പണം എങ്ങോട്ട് പോകും എന്നാണ് ആദ്യ ചോദ്യം.", "ഫോം കുറഞ്ഞാലും ഷെയർ കൊടുക്കാനുള്ള പടികൾ കുറയില്ല."],
 "പ്രവാസിയുടെ പണം:\nആദ്യം അതിന്റെ വഴി ചോദിക്ക്", topics.CTA_INVEST, mentor="B", series="അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്", ep=12, next="ഫൗണ്ടർ വെസ്റ്റിംഗ്", scene="home", theme="faq",
 cap_ml="പ്രവാസി നിക്ഷേപിക്കുമ്പോൾ എല്ലാത്തിനും RBI (റിസർവ് ബാങ്ക്) ഫോം വേണോ? പണം തിരിച്ചു കൊണ്ടുപോകാത്ത നോൺ-റീപാട്രിയേഷൻ നിക്ഷേപം നാട്ടിലെ നിക്ഷേപം പോലെ കാണും, FC-GPR (റിസർവ് ബാങ്കിനുള്ള റിപ്പോർട്ട്) വേണ്ട. പക്ഷേ സ്വന്തം അക്കൗണ്ടിൽ നിന്ന് പ്രത്യേക അക്കൗണ്ടിലേക്ക് പണം, PAS-3 (ഷെയർ കൊടുത്തത് അറിയിക്കുന്ന ഫോം) എല്ലാം അതേപോലെ. നിങ്ങളുടെ ഇൻവെസ്റ്റർ ഏത് വഴി?",
 cap_en="Arun's angel in Muscat is moving back home and won't take his money abroad. NRI investment on a non-repatriation basis is treated as domestic: no FC-GPR filing with the RBI. Everything else stays: money from his own account into a separate account, and PAS-3 (the filing reporting the share allotment). Repatriation or non-repatriation: which is yours?",
 cap_mg="Pravaasi nikshepikkumpol ellaatthinum RBI form veno? Panam thiricchu kondupokaattha non-repatriation nikshepam naattile nikshepam pole kaanum, FC-GPR venda. Pakshe swantham accountil ninnu prathyeka accountilekku panam, PAS-3 ellaam athepole. Ningalude investor ethu vazhi?")

# deck toon 02 (2 Dec, 12:17 slot): series "ഫെബിന്റെ ഡെക്ക് ഡയറി", eps 5-6. Facts only from topics.FACTS_DECK. Never promise funding, an investor, selection or a grant; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PITCHDECK, CTA_DECK = topics.CTA_PITCHDECK, topics.CTA_DECK
SER = "ഫെബിന്റെ ഡെക്ക് ഡയറി"

toon("dkx05", "first_raise_deck", "A", {"A": "ഫെബിൻ", "B": "അമ്മാവൻ"}, "\"3,000 പേർ\nരജിസ്റ്റർ ചെയ്തു!\"\nപണം തന്നത് 12 പേർ", [
 ("A", "അമ്മാവാ, ട്രാക്ഷൻ സ്ലൈഡിൽ മൂവായിരം രജിസ്ട്രേഷൻ എന്ന് വലുതായി ഇടാം. നല്ല അക്കമല്ലേ?"),
 ("B", "അതിൽ എത്ര പേർ പണം തന്നു മോനേ?"),
 ("A", "പന്ത്രണ്ട് പേർ. അതിൽ ഏഴ് പേർ രണ്ടാമതും വാങ്ങി."),
 ("B", "ആ ഏഴാണ് നിന്റെ ശരിക്കുള്ള ട്രാക്ഷൻ. പണം തരുന്നവരും തിരിച്ചുവരുന്നവരും. രജിസ്ട്രേഷൻ താഴെ ചെറുതായി."),
 ("A", "ചെറിയ സത്യം, വലിയ കള്ളത്തേക്കാൾ ഭാരമുള്ളത്.")],
 dict(title="ട്രാക്ഷൻ സ്ലൈഡ്", rows=[("പണം തന്നവർ", "മുകളിൽ"), ("വീണ്ടും വാങ്ങിയവർ", "അതിനടുത്ത്"), ("രജിസ്ട്രേഷൻ", "താഴെ ചെറുതായി")], total=("പൊക്കിയ അക്കം", "വിശ്വാസം പോകും")),
 ["പണം തരുന്നവനാണ് ഏറ്റവും നല്ല തെളിവ്.", "ഡെക്കിലെ അക്കം ഡാറ്റ റൂമിലും ഒന്നാകണം."],
 "പണം തന്നവരെ\nആദ്യം എണ്ണുക", CTA_DECK, mentor="B", series=SER, ep=5, next="പഴയ ഡെക്ക് അയച്ചുപോയാൽ?", scene="office", theme="faq",
 cap_ml="ട്രാക്ഷൻ സ്ലൈഡിൽ ഏറ്റവും ഭാരമുള്ളത് പണം തന്ന കസ്റ്റമർമാരും വീണ്ടും വാങ്ങിയവരുമാണ്; രജിസ്ട്രേഷനും ഡൗൺലോഡും പിന്നീട്. ഡെക്കിലെ അക്കങ്ങൾ പ്രൊജക്ഷനിലും ഡാറ്റ റൂമിലും ഒന്നാകണം. നിങ്ങളുടെ ട്രാക്ഷൻ എന്താണ്?",
 cap_en="Febin wanted 3,000 sign-ups on his traction slide, but only 12 had paid and 7 bought again. Paying and repeat customers are the real traction; sign-ups go lower and smaller. Deck numbers must match the projections and the data room. What is your traction?",
 cap_mg="Traction slideil ettavum bhaaramullathu panam thanna customermaarum veendum vaangiyavarumaanu; registrationum downloadum pinneedu. Deckile akkangal projectionilum data roomilum onnaakanam. Ningalude traction enthaanu?")

toon("dkx06", "first_raise_deck", "B", {"A": "ഫെബിൻ", "B": "അമ്മാവൻ", "C": "ആൽബിൻ"}, "ഇൻവെസ്റ്റർ:\n\"നിങ്ങളുടെ ഡെക്കിൽ\nരണ്ട് അക്കം കണ്ടല്ലോ\"", [
 ("C", "ഫെബിനേ, കഴിഞ്ഞ മാസം ഞാൻ ഒരു ഇൻവെസ്റ്റർക്ക് പഴയ ഡെക്ക് അയച്ചു. നീ ഇന്നലെ പുതിയത് അയച്ചു."),
 ("A", "അമ്മാവാ, രണ്ടിലും കസ്റ്റമർമാരുടെ എണ്ണം വേറെ. അവർ അത് ചോദിച്ചു."),
 ("B", "ഒരേ കമ്പനിക്ക് രണ്ട് കഥ കണ്ടാൽ വിശ്വാസം കുറയും. ഇനി ഒരു ഫയൽ മാത്രം, ഒരാൾ നോക്കിനടത്തണം."),
 ("A", "ഫയലിന്റെ പേരിൽ തീയതി ഇടാം. പഴയതെല്ലാം മാറ്റിവെക്കാം."),
 ("B", "അവരോട് നേരിട്ട് പറ: ഏത് അക്കം പുതിയത്, എന്തുകൊണ്ട് മാറി. ഒളിക്കരുത്.")],
 dict(title="ഡെക്ക് ഫയൽ", rows=[("ഏറ്റവും പുതിയത്", "ഒന്ന് മാത്രം"), ("ഫയലിന്റെ പേര്", "തീയതിയോടെ"), ("അക്കം മാറിയാൽ", "കാരണം പറയുക")], total=("രണ്ട് കഥ", "വിശ്വാസം പോകും")),
 ["ഒരു കമ്പനി, ഒരു ഡെക്ക്, ഒരു കണക്ക്.", "തെറ്റ് പറ്റിയാൽ ആദ്യം നീ തന്നെ പറയുക."],
 "ഒരു കമ്പനി,\nഒരു ഡെക്ക്", CTA_PITCHDECK, mentor="B", series=SER, ep=6, next="ആസ്ക് സ്ലൈഡിലെ തുക എവിടെ നിന്ന്?", scene="home", theme="crm",
 cap_ml="രണ്ട് സ്ഥാപകർ രണ്ട് പതിപ്പ് ഡെക്ക് അയച്ചാൽ ഇൻവെസ്റ്റർ രണ്ട് അക്കം കാണും, വിശ്വാസം കുറയും. ഏറ്റവും പുതിയ ഒരു ഫയൽ മാത്രം, പേരിൽ തീയതി, അക്കം മാറിയാൽ കാരണം നേരിട്ട് പറയുക. നിങ്ങളുടെ ടീമിൽ ഡെക്ക് ആരാണ് നോക്കുന്നത്?",
 cap_en="Two co-founders sent two versions of the deck and the investor saw two different customer numbers. Keep one latest file with the date in its name, one person in charge, and if a number changed, say why up front. Who owns the deck in your team?",
 cap_mg="Randu sthaapakar randu pathippu deck ayacchaal investor randu akkam kaanum, vishwaasam kurayum. Ettavum puthiya oru file maathram, peril theeyathi, akkam maariyaal kaaranam neritt parayuka. Ningalude teamil deck aaraanu nokkunnathu?")

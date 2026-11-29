# deck toon 01 (30 Nov): 2D story series "ഫെബിന്റെ ഡെക്ക് ഡയറി", eps 1-4. Facts only from topics.FACTS_DECK. Never promise funding, an investor, selection or a grant; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PITCHDECK, CTA_DECK = topics.CTA_PITCHDECK, topics.CTA_DECK
SER = "ഫെബിന്റെ ഡെക്ക് ഡയറി"

toon("dkx01", "grant_deck", "A", {"A": "ഫെബിൻ", "B": "അമ്മാവൻ"}, "\"ഇൻവെസ്റ്റർ ഡെക്ക്\nതന്നെ ഗ്രാന്റിനും\nഅയക്കാം!\"", [
 ("A", "അമ്മാവാ, ഇൻകുബേറ്റർ അപേക്ഷയ്ക്ക് ഇൻവെസ്റ്റർ ഡെക്ക് തന്നെ അയച്ചാൽ പോരേ?"),
 ("B", "ഓരോ ആവശ്യത്തിനും വേറെ ഡെക്ക് മോനേ. കെസം, അതായത് കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ പോലുള്ള പ്രോഗ്രാമുകൾ നോക്കുന്നത് വേറെയാണ്."),
 ("A", "എന്താണ് അവർ നോക്കുന്നത്?"),
 ("B", "ഐഡിയ, ഇപ്പോൾ ഏത് ഘട്ടത്തിൽ, ടീം, കിട്ടുന്ന പണം എങ്ങനെ ഉപയോഗിക്കും. ഈ നാലും വ്യക്തമാകണം."),
 ("A", "അപ്പോ പണം എന്തിനെന്ന് ഒരു സ്ലൈഡിൽ എഴുതാം.")],
 dict(title="ഗ്രാന്റ് / ഇൻകുബേറ്റർ ഡെക്ക്", rows=[("ഐഡിയ", "ലളിതമായി"), ("ഘട്ടം", "ഇപ്പോൾ എവിടെ"), ("ടീം", "ആരൊക്കെ"), ("പണത്തിന്റെ ഉപയോഗം", "വ്യക്തമായി")], total=("തിരഞ്ഞെടുപ്പ്", "പ്രോഗ്രാം തീരുമാനിക്കും")),
 ["വായിക്കുന്നയാൾ നോക്കുന്നത് ഡെക്കിൽ ആദ്യം കാണണം.", "ഒരു ഡെക്ക് എല്ലാവർക്കും പറ്റില്ല."],
 "ആർക്കാണോ,\nഅവർക്കുള്ള ഡെക്ക്", CTA_DECK, mentor="B", series=SER, ep=1, next="ബാങ്കിന് ഡെക്ക് വേണോ?", scene="home", theme="faq",
 cap_ml="ഗ്രാന്റിനോ ഇൻകുബേറ്ററിനോ ഉള്ള ഡെക്ക് ഇൻവെസ്റ്റർ ഡെക്കിന്റെ കോപ്പിയല്ല. കെസം (കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ) പോലുള്ള പ്രോഗ്രാമുകൾ ഐഡിയ, ഘട്ടം, ടീം, പണത്തിന്റെ ഉപയോഗം നോക്കും. നിങ്ങൾ ഏത് പ്രോഗ്രാമിന് അപേക്ഷിക്കുന്നു?",
 cap_en="Febin wanted to send his investor deck to an incubator. Grant and incubator programmes such as KSUM, the Kerala Startup Mission, look at the idea, the stage, the team and how the money will be used. Selection is always the programme's call. Which programme are you applying to?",
 cap_mg="Grant-ino incubator-ino ulla deck investor deck-inte copy alla. KSUM (Kerala Startup Mission) polulla programme-ukal idea, stage, team, panatthinte upayogam nokkum. Ningal ethu programme-inu apekshikkunnu?")

toon("dkx02", "bank_deck", "B", {"A": "ഫെബിൻ", "B": "അമ്മാവൻ"}, "ബാങ്ക് മാനേജർ:\n\"വളർച്ച കൊള്ളാം.\nതിരിച്ചടവ് എവിടെ?\"", [
 ("A", "അമ്മാവാ, ബാങ്കിൽ ഇൻവെസ്റ്റർ ഡെക്ക് കാണിച്ചു. മാനേജർ ചോദിച്ചത് തിരിച്ചടവിനെ കുറിച്ച് മാത്രം."),
 ("B", "ബാങ്ക് ഇൻവെസ്റ്റർ അല്ല മോനേ. അവർക്ക് അറിയേണ്ടത് ലോൺ തിരിച്ചടയ്ക്കാൻ പറ്റുമോ എന്നാണ്."),
 ("A", "അപ്പോ ഡെക്കിൽ എന്ത് മാറ്റണം?"),
 ("B", "തിരിച്ചടയ്ക്കാനുള്ള കഴിവ്, മാസം തോറുമുള്ള പണത്തിന്റെ വരവും പോക്കും, പിന്നെ ഈട്. ഇതാണ് ലെൻഡർ ഡെക്ക്."),
 ("A", "വലിയ സ്വപ്നം അല്ല, പണത്തിന്റെ ഒഴുക്ക് കാണിക്കണം.")],
 dict(title="ബാങ്ക് / ലെൻഡർ ഡെക്ക്", rows=[("തിരിച്ചടവ് ശേഷി", "ആദ്യം"), ("ക്യാഷ് ഫ്ലോ", "പണത്തിന്റെ വരവും പോക്കും"), ("ഈട്", "എന്തുണ്ട്")], total=("ലോൺ തീരുമാനം", "ബാങ്കിന്റേത്")),
 ["ബാങ്ക് ചോദിക്കുന്നത് തിരിച്ചടവ്; ഇൻവെസ്റ്റർ ചോദിക്കുന്നത് വളർച്ച.", "കേൾക്കുന്നയാളുടെ ചോദ്യത്തിന് ഡെക്ക് ഉത്തരം പറയണം."],
 "ബാങ്കിന് വേണ്ടത്\nതിരിച്ചടവിന്റെ കഥ", CTA_DECK, mentor="B", series=SER, ep=2, next="ക്ലയന്റിന് ഇൻവെസ്റ്റർ സ്ലൈഡ് കാണിച്ചാൽ?", scene="office", theme="faq",
 cap_ml="ബാങ്കിനുള്ള ഡെക്ക് ഇൻവെസ്റ്റർ ഡെക്കല്ല. തിരിച്ചടയ്ക്കാനുള്ള കഴിവ്, ക്യാഷ് ഫ്ലോ (പണത്തിന്റെ വരവും പോക്കും), ഈട് എന്നിവ കാണിക്കുക. ലോൺ തീരുമാനം എപ്പോഴും ബാങ്കിന്റേത്. നിങ്ങളുടെ ഡെക്കിൽ തിരിച്ചടവ് സ്ലൈഡ് ഉണ്ടോ?",
 cap_en="Febin showed his investor deck at the bank and the manager only asked about repayment. A lender deck shows repayment ability, cash flows (money coming in and going out) and security. The bank always decides. Does your deck have a repayment slide?",
 cap_mg="Bank-inulla deck investor deck alla. Thiricchadaykkaanulla kazhivu, cash flow (panatthinte varavum pokkum), eedu enniva kaanikkuka. Loan theerumaanam eppozhum bank-inte. Ningalude deck-il repayment slide undo?")

toon("dkx03", "sales_deck", "A", {"A": "ഫെബിൻ", "B": "അമ്മാവൻ", "C": "സനൽ"}, "ക്ലയന്റ് മീറ്റിംഗിൽ\n\"മാർക്കറ്റ് സൈസ്\"\nസ്ലൈഡ് കാണിച്ചു", [
 ("C", "ഫെബിനേ, നിന്റെ മാർക്കറ്റും ഇൻവെസ്റ്റർ ആസ്കും എനിക്കെന്തിനാ? എന്റെ ഹോട്ടലിന് എന്ത് ഗുണം?"),
 ("A", "അമ്മാവാ, സനൽ ചേട്ടൻ ഇടയ്ക്ക് ഫോൺ നോക്കാൻ തുടങ്ങി."),
 ("B", "ക്ലയന്റിന് വേണ്ടത് സെയിൽസ് ഡെക്ക് മോനേ. ആദ്യം അവരുടെ പ്രശ്നം, പിന്നെ നിന്റെ പരിഹാരം."),
 ("A", "പിന്നെ?"),
 ("B", "തെളിവ്, അതായത് ആർക്ക് ഇത് ചെയ്തു കൊടുത്തു. പിന്നെ എങ്ങനെ ജോലി നടക്കും എന്ന പ്രോസസ്.")],
 dict(title="ക്ലയന്റിനുള്ള സെയിൽസ് ഡെക്ക്", rows=[("അവരുടെ പ്രശ്നം", "ആദ്യ സ്ലൈഡ്"), ("നിന്റെ പരിഹാരം", "ലളിതമായി"), ("തെളിവ്", "ചെയ്ത ജോലി"), ("പ്രോസസ്", "എങ്ങനെ നടക്കും")], total=("ഇൻവെസ്റ്റർ സ്ലൈഡുകൾ", "മാറ്റി വെക്കുക")),
 ["ക്ലയന്റിന്റെ ഡെക്കിൽ നായകൻ ക്ലയന്റ് തന്നെ.", "അവരുടെ പ്രശ്നം കൊണ്ട് തുടങ്ങുക."],
 "ക്ലയന്റിന്റെ ഡെക്കിൽ\nനായകൻ ക്ലയന്റ്", CTA_DECK, mentor="B", series=SER, ep=3, next="മീറ്റിംഗിന് മുമ്പ് ഒറ്റ പേജ്?", scene="shop", theme="crm",
 cap_ml="ക്ലയന്റിനെ കാണുമ്പോൾ ഇൻവെസ്റ്റർ ഡെക്ക് അല്ല, സെയിൽസ് ഡെക്ക്: അവരുടെ പ്രശ്നം, നിങ്ങളുടെ പരിഹാരം, തെളിവ്, ജോലി നടക്കുന്ന രീതി. നിങ്ങളുടെ ആദ്യ സ്ലൈഡ് ആരെ കുറിച്ചാണ്?",
 cap_en="Febin showed a hotel owner his market-size slide and lost him. A sales deck for clients starts with their problem, then your solution, proof of work done, and how the process runs. Who is your first slide about?",
 cap_mg="Client-ine kaanumpol investor deck alla, sales deck: avarude prashnam, ningalude parihaaram, thelivu, joli nadakkunna reethi. Ningalude aadya slide aare kurichaanu?")

toon("dkx04", "first_raise_deck", "B", {"A": "ഫെബിൻ", "B": "അമ്മാവൻ"}, "\"മീറ്റിംഗിന് മുമ്പ്\nഒരു പേജ്\nഅയക്കൂ\"", [
 ("A", "അമ്മാവാ, ഒരു ഇൻവെസ്റ്റർ മീറ്റിംഗിന് മുമ്പ് ഒറ്റ പേജ് ചോദിച്ചു. മുഴുവൻ ഡെക്കും അയച്ചാലോ?"),
 ("B", "അവർ ചോദിച്ചത് വൺ-പേജർ മോനേ. ബിസിനസിന്റെ ചുരുക്കം ഒരു പേജിൽ."),
 ("A", "അതിൽ എന്തൊക്കെ?"),
 ("B", "പ്രശ്നം, പരിഹാരം, ഇതുവരെയുള്ള ട്രാക്ഷൻ, ടീം, എത്ര വേണം. സംഖ്യകൾ ഡെക്കിലേതു തന്നെ."),
 ("A", "ഒരു പേജ് വായിച്ച് ബാക്കി ചോദിക്കാൻ തോന്നണം, അല്ലേ?")],
 dict(title="വൺ-പേജർ", rows=[("പ്രശ്നവും പരിഹാരവും", "രണ്ട് വരി"), ("ട്രാക്ഷൻ", "സത്യമായത്"), ("ടീം", "ചുരുക്കം"), ("ആസ്ക്", "എത്ര, എന്തിന്")], total=("സംഖ്യകൾ", "ഡെക്കിലേത് തന്നെ")),
 ["ഒരു പേജ് ചോദിച്ചാൽ ഒരു പേജ് കൊടുക്കുക.", "പേജിലെ സംഖ്യ ഡെക്കിലും പ്രൊജക്ഷനിലും ഒന്നാകണം."],
 "ഒരു പേജ്,\nബാക്കി ചോദിക്കാൻ തോന്നണം", CTA_PITCHDECK, mentor="B", series=SER, ep=4, next="ട്രാക്ഷൻ സ്ലൈഡിൽ എന്ത് എണ്ണാം?", scene="teashop", theme="faq",
 cap_ml="വൺ-പേജർ എന്നാൽ മീറ്റിംഗിന് മുമ്പ് അയക്കുന്ന ഒരു പേജ് ചുരുക്കം: പ്രശ്നം, പരിഹാരം, ട്രാക്ഷൻ, ടീം, ആസ്ക്. സംഖ്യകൾ ഡെക്കിലേതു തന്നെ. നിങ്ങൾക്ക് ഒരു പേജ് റെഡിയാണോ?",
 cap_en="An investor asked Febin for one page before the meeting. A one-pager is a single-page summary: problem, solution, traction, team and the ask, with the same numbers as the deck. Is yours ready?",
 cap_mg="One-pager ennaal meeting-inu mumpu ayakkunna oru page churukkam: problem, solution, traction, team, ask. Sankhyakal deck-ilethu thanne. Ningalkku oru page ready-aano?")

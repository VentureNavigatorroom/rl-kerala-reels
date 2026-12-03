# deck batch 05 (3 Dec, 08:17 run, session A): second pass over CURRICULUM deck angles 8 (sales deck), 7 (bank deck), 6 (grant deck)
# and 1 (the deck is read before the meeting) in new 3D situations. Facts only from topics.FACTS_DECK.
# Never promise funding, an investor, selection, a grant or any result; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_PITCHDECK, CTA_DECK = topics.CTA_PITCHDECK, topics.CTA_DECK

# faq (angle 8): a corporate-lunch caterer opens her sales deck with ten slides about herself
duo("dkd118", "sales_deck", "A", "foodcourt", "ആദ്യ പത്ത് സ്ലൈഡ്\nഞങ്ങളുടെ ചരിത്രം.\nHR മാനേജർ ഫോൺ എടുത്തു", [
 ("A","wide","ഡെന്നിസേ, ഓഫീസ് ഊണിന്റെ സെയിൽസ് ഡെക്ക് കാണിച്ചു. ആദ്യ പത്ത് സ്ലൈഡ് ഞങ്ങൾ തുടങ്ങിയ കഥ. HR മാനേജർ ഫോൺ നോക്കി ഇരുന്നു."),
 ("V","V","മരിയേ, സെയിൽസ് ഡെക്കിൽ ആദ്യം അവരുടെ പ്രശ്നം. നിന്റെ കഥ അവസാനം മതി."),
 ("A","A","അവരുടെ പ്രശ്നം എന്താന്ന് ഞാൻ എങ്ങനെ അറിയും?"),
 ("V","wide","ചോദിക്ക്. സമയത്ത് ഊണ് എത്താത്തത്, എല്ലാ ദിവസവും ഒരേ കറി. പിന്നെ നിന്റെ പരിഹാരം, തെളിവ്, ഓർഡർ മുതൽ ഡെലിവറി വരെയുള്ള രീതി."),
 ("A","A","അപ്പോ ഡെക്ക് എന്നെക്കുറിച്ചല്ല, അവരെക്കുറിച്ച്."),
 ("V","wide","നിന്റെ കഥ കേൾക്കാൻ, ആദ്യം അവരുടെ പ്രശ്നം പറയണം.")],
 "ആദ്യം അവരുടെ പ്രശ്നം,\nപിന്നെ നിന്റെ കഥ", CTA_DECK, theme="faq",
 cap_ml="സെയിൽസ് ഡെക്ക് തുടങ്ങുന്നത് നിങ്ങളുടെ കമ്പനിയുടെ ചരിത്രത്തിലാണോ? ക്ലയന്റിനുള്ള ഡെക്കിൽ ആദ്യം അവരുടെ പ്രശ്നം, പിന്നെ നിങ്ങളുടെ പരിഹാരം, തെളിവ്, ജോലി ചെയ്യുന്ന രീതി. നിങ്ങളുടെ ഡെക്കിന്റെ ആദ്യ സ്ലൈഡ് എന്താ?",
 cap_en="Does your sales deck open with your company's history? A deck for clients starts with their problem, then your solution, proof and how you work. What's on your first slide?",
 cap_mg="Sales deck thudangunnathu ningalude company-yude charithrathilaano? Client-inulla deck-il aadyam avarude prashnam, pinne ningalude parihaaram, thelivu, joli cheyyunna reethi. Ningalude deck-inte aadya slide enthaa?")

# faq (angle 7): a bakery owner shows the bank manager his investor deck with market-size slides
duo("dkd119", "bank_deck", "B", "bank", "ബാങ്ക് മാനേജർക്ക്\n\"മാർക്കറ്റ് വലുതാ\"\nസ്ലൈഡുകൾ", [
 ("V","wide","ശ്രുതീ, ബേക്കറി വലുതാക്കാൻ ലോണിന് ഇൻവെസ്റ്റർ ഡെക്ക് തന്നെ കാണിച്ചു. മാർക്കറ്റ് എത്ര വലുതാ എന്ന് അഞ്ച് സ്ലൈഡ്."),
 ("A","A","മനോജേ, ബാങ്ക് നോക്കുന്നത് മാർക്കറ്റിന്റെ വലിപ്പമല്ല. തിരിച്ചടയ്ക്കാൻ കഴിയുമോ എന്നാ."),
 ("V","V","അപ്പോ എന്ത് കാണിക്കണം?"),
 ("A","wide","ഇപ്പോഴത്തെ പണവരവും പോക്കും, ലോൺ കഴിഞ്ഞുള്ള പണമൊഴുക്ക്, തിരിച്ചടവ് ശേഷി, ഈടായി എന്തുണ്ട്. പ്രോജക്റ്റ് റിപ്പോർട്ടുമായി ഒത്തുപോകണം."),
 ("V","V","ഇൻവെസ്റ്റർക്ക് സ്വപ്നം, ബാങ്കിന് തിരിച്ചടവ്."),
 ("A","wide","ഓരോ വാതിലിനും അതിന്റെ ഡെക്ക്.")],
 "ഓരോ വാതിലിനും\nഅതിന്റെ ഡെക്ക്", CTA_PITCHDECK, theme="faq",
 cap_ml="ലോണിന് ബാങ്കിൽ ഇൻവെസ്റ്റർ ഡെക്ക് കാണിച്ചോ? ബാങ്ക് ഡെക്കിൽ തിരിച്ചടവ് ശേഷി, പണമൊഴുക്ക് (കാഷ് ഫ്ലോ), ഈട് എന്നിവ; നമ്പറുകൾ പ്രോജക്റ്റ് റിപ്പോർട്ടുമായി ഒത്തുപോകണം. നിങ്ങൾ ഇപ്പോൾ ഏത് വാതിലിലാ: ബാങ്കോ ഇൻവെസ്റ്ററോ?",
 cap_en="Showed the bank your investor deck for a loan? A bank deck shows repayment ability, cash flows and security, and its numbers must match the project report. Which door are you knocking on: bank or investor?",
 cap_mg="Loan-inu bank-il investor deck kaanicho? Bank deck-il thirichadavu sheshi, cash flow, eedu enniva; numbers project report-umaayi othupokanam. Ningal ippol ethu vaathililaa: bank-o investor-o?")

# faq (angle 6): a student team's grant deck is all vision and no line on how the money will be used
duo("dkd120", "grant_deck", "A", "classroom", "ഗ്രാന്റ് ഡെക്കിൽ\nസ്വപ്നം പത്ത് സ്ലൈഡ്.\nപണം എന്തിന്? ഒന്നുമില്ല", [
 ("A","wide","ആദർശേ, ഇൻകുബേറ്റർ ഗ്രാന്റിന് ഡെക്ക് റെഡി. ലോകം മാറ്റുന്ന വിഷൻ, പത്ത് സ്ലൈഡ്."),
 ("V","V","നിമ്മീ, കിട്ടുന്ന പണം എന്തിന് ചെലവാക്കും എന്ന സ്ലൈഡ് എവിടെ?"),
 ("A","A","അത് കിട്ടിയിട്ട് തീരുമാനിക്കാം എന്ന് വിചാരിച്ചു."),
 ("V","wide","കെഎസ്‌യുഎം പോലുള്ള പരിപാടികൾ നോക്കുന്നത് ഐഡിയ, ഘട്ടം, ടീം, പണം എങ്ങനെ ഉപയോഗിക്കും എന്നാ. വിഷൻ ഒരു സ്ലൈഡ് മതി."),
 ("A","A","അപ്പോ പ്രോട്ടോടൈപ്പ്, ടെസ്റ്റിംഗ്, ആദ്യ യൂസർമാർ: ഓരോന്നിനും എത്ര, എപ്പോൾ."),
 ("V","wide","ഗ്രാന്റ് ഡെക്കിൽ സ്വപ്നം ഒരു സ്ലൈഡ്, പ്ലാൻ ബാക്കി.")],
 "സ്വപ്നം ഒരു സ്ലൈഡ്,\nപ്ലാൻ ബാക്കി", CTA_PITCHDECK, theme="faq",
 cap_ml="ഗ്രാന്റ് അല്ലെങ്കിൽ ഇൻകുബേറ്റർ ഡെക്കിൽ വിഷൻ മാത്രമാണോ? KSUM (കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ) പോലുള്ള പരിപാടികൾ നോക്കുന്നത് ഐഡിയ, ഘട്ടം, ടീം, പണം എങ്ങനെ ഉപയോഗിക്കും എന്നാണ്. സെലക്ഷൻ ഉറപ്പില്ല; പക്ഷേ ഉപയോഗ പ്ലാൻ ഇല്ലാത്ത ഡെക്ക് ദുർബലം. നിങ്ങളുടെ ഡെക്കിൽ പണത്തിന്റെ സ്ലൈഡ് ഉണ്ടോ?",
 cap_en="Is your grant or incubator deck all vision? Programmes like KSUM (Kerala Startup Mission) look at the idea, stage, team and how the money will be used. Selection is never certain, but a deck with no use-of-money plan is weak. Does yours have that slide?",
 cap_mg="Grant allenkil incubator deck-il vision maathramaano? KSUM (Kerala Startup Mission) pole ulla paripaadikal nokkunnathu idea, ghattam, team, panam engane upayogikkum ennaanu. Selection urappilla; pakshe upayoga plan illaatha deck durbalam. Ningalude deck-il panathinte slide undo?")

# new (angle 1): an investor reads the deck before the meeting; the slides only make sense with the founder talking
duo("dkd121", "first_raise_deck", "B", "cafe", "മീറ്റിംഗ് ക്യാൻസൽ.\n\"ഡെക്ക് വായിച്ചു,\nമനസ്സിലായില്ല\"", [
 ("V","wide","ആൽവിനേ, ഇൻവെസ്റ്റർ മീറ്റിംഗ് ക്യാൻസൽ ആക്കി. ഡെക്ക് വായിച്ചു, മനസ്സിലായില്ല എന്ന്. ഞാൻ നേരിൽ പറഞ്ഞിരുന്നെങ്കിൽ..."),
 ("A","A","റോഷനേ, മിക്ക ഇൻവെസ്റ്റർമാരും ആദ്യം ഡെക്ക് മാത്രം കാണും. നീ അടുത്തില്ല. സ്ലൈഡിൽ ഒറ്റ വാക്കും ചിത്രവും മാത്രമാണോ?"),
 ("V","V","അതെ. ബാക്കി ഞാൻ സംസാരിക്കും എന്ന് കരുതി."),
 ("A","wide","അയയ്ക്കുന്ന ഡെക്ക് തനിയെ കഥ പറയണം. ഓരോ സ്ലൈഡിനും ഒരു വാചകം തലക്കെട്ടായി: പ്രശ്നം, പരിഹാരം, തെളിവ്."),
 ("V","V","ആദ്യ മൂന്ന് സ്ലൈഡിൽ കഥ പിടികിട്ടണം."),
 ("A","wide","നീ ഇല്ലാത്ത മുറിയിലും, ഡെക്ക് സംസാരിക്കണം.")],
 "നീ ഇല്ലാത്ത മുറിയിലും,\nഡെക്ക് സംസാരിക്കണം", CTA_DECK, theme="new",
 cap_ml="ഇൻവെസ്റ്റർ ഡെക്ക് വായിച്ചിട്ട് മീറ്റിംഗ് വേണ്ടെന്ന് വെച്ചോ? മിക്കപ്പോഴും ഇൻവെസ്റ്റർമാർ നിങ്ങളെ കാണും മുമ്പ് ഡെക്ക് കാണും; അയയ്ക്കുന്ന ഡെക്ക് തനിയെ കഥ പറയണം. ഓരോ സ്ലൈഡിനും ഒരു വാചകത്തിൽ തലക്കെട്ട്, ആദ്യ സ്ലൈഡുകളിൽ തന്നെ കഥ. നിങ്ങളുടെ ഡെക്ക് നിങ്ങളില്ലാതെ മനസ്സിലാകുമോ?",
 cap_en="An investor read your deck and cancelled the meeting? Investors often see the deck before they meet you, so the deck you send must tell the story on its own: a one-sentence headline on each slide and the story clear in the first few slides. Would your deck make sense without you?",
 cap_mg="Investor deck vaayichittu meeting vendennu vecho? Mikkappozhum investors ningale kaanum munpu deck kaanum; ayaykkunna deck thaniye katha parayanam. Oro slide-inum oru vaachakathil thalakkettu, aadya slides-il thanne katha. Ningalude deck ningalillaathe manassilaakumo?")

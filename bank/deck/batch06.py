# deck batch 06 (4 Dec): SHORT format (3 Dec rule: 4 dialogue lines). CURRICULUM deck angles with the fewest ids, in new 3D situations:
# 2 (the one-line pitch), 4 (pre-seed deck vs a Series A template), 11 (one-pager and deck numbers match), 14 (the ask is the same
# everywhere, STORY_THEMES C30). Facts only from topics.FACTS_DECK and FACTS_RAISE (stages, one ask everywhere).
# Never promise funding, an investor, selection, a grant or any result; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_PITCHDECK, CTA_DECK = topics.CTA_PITCHDECK, topics.CTA_DECK

# faq (angle 2): an investor in a lift asks "what do you do?" and gets a feature list
duo("dkd122", "demo_day", "A", "metro", "ലിഫ്റ്റിൽ ഇൻവെസ്റ്റർ.\n30 സെക്കൻഡ്.\nഞാൻ ഫീച്ചർ ലിസ്റ്റ്", [
 ("A","wide","വിവേകേ, ലിഫ്റ്റിൽ ഇൻവെസ്റ്റർ ചോദിച്ചു: എന്താ ചെയ്യുന്നേ? ഞാൻ ഫീച്ചറുകൾ പറഞ്ഞുതുടങ്ങി."),
 ("V","V","അഞ്ജനേ, ഒറ്റ വരി മതി: ആർക്ക്, എന്ത് പ്രശ്നം, നിന്റെ പരിഹാരം. ബാക്കി ഡെക്ക് പറയും."),
 ("A","A","ഹോം നഴ്സിനെ തേടുന്ന വീട്ടുകാർക്ക്, വെരിഫൈ ചെയ്ത നഴ്സിനെ കണ്ടെത്താൻ ഒരു ആപ്പ്. അങ്ങനെയോ?"),
 ("V","wide","ഫീച്ചർ ലിസ്റ്റല്ല, ഒറ്റ വരി.")],
 "ഫീച്ചർ ലിസ്റ്റല്ല,\nഒറ്റ വരി", CTA_PITCHDECK, theme="faq", names=("അഞ്ജന", "വിവേക്"),
 cap_ml="'എന്താ ചെയ്യുന്നേ?' എന്ന ചോദ്യത്തിന് ഒറ്റ വരി ഉത്തരം: ആർക്ക്, എന്ത് പ്രശ്നം, നിങ്ങളുടെ പരിഹാരം. ഫീച്ചറുകൾ പിന്നെ. ഇൻവെസ്റ്റർമാർ മിക്കപ്പോഴും ഡെക്ക് മീറ്റിംഗിന് മുമ്പ് കാണും, അതുകൊണ്ട് ഡെക്കും ഈ വരിയിൽ തുടങ്ങട്ടെ. നിങ്ങളുടെ ഒറ്റ വരി എന്താണ്?",
 cap_en="Answer 'what do you do?' in one line: who, what problem, your solution. Features come later. Investors often see the deck before meeting you, so let the deck open with this line too. What is your one line?",
 cap_mg="'Enthaa cheyyunne?' enna chodyathinu otta vari uttharam: aarkku, enthu prashnam, ningalude parihaaram. Features pinne. Investor-maar mikkappozhum deck meeting-inu mumbu kaanum, athukondu deck-um ee variyil thudangatte. Ningalude otta vari enthaanu?")

# faq (angle 4): a pre-seed hardware founder downloads a Series A template and leaves the revenue slides empty
duo("dkd123", "first_raise_deck", "B", "library", "സീരീസ് എ ടെംപ്ലേറ്റ്.\nകൈയിൽ\nപ്രോട്ടോടൈപ്പ് മാത്രം", [
 ("A","wide","സഞ്ജൂ, ആനയെ അകറ്റുന്ന സെൻസറിന് സീരീസ് എ ടെംപ്ലേറ്റ്. വരുമാന ഗ്രാഫ് ഒഴിഞ്ഞു കിടക്കുന്നു."),
 ("V","V","ഗായത്രീ, നീ പ്രീ-സീഡിൽ: ഐഡിയയിൽ നിന്ന് ആദ്യ ഉൽപ്പന്നത്തിലേക്ക്. സീരീസ് എ വരുമാനം വളരുമ്പോൾ."),
 ("A","A","അപ്പോ എന്റെ ഡെക്കിൽ പ്രോട്ടോടൈപ്പ്, കർഷകരുടെ പ്രതികരണം, അടുത്ത നാഴികക്കല്ല്."),
 ("V","wide","ഡെക്ക് നിന്റെ ഘട്ടം പറയട്ടെ.")],
 "നിന്റെ ഘട്ടം,\nനിന്റെ ഡെക്ക്", CTA_DECK, theme="faq", names=("ഗായത്രി", "സഞ്ജു"),
 cap_ml="പ്രീ-സീഡ് (ഐഡിയ അല്ലെങ്കിൽ പ്രോട്ടോടൈപ്പ് മുതൽ ആദ്യ ഉൽപ്പന്നം, എംവിപി, വരെ), സീഡ് (ആദ്യ ഉപയോക്താക്കളോ വരുമാനമോ), സീരീസ് എ (വളരുന്ന വരുമാനമുള്ള ആവർത്തിക്കാവുന്ന മോഡൽ): ഓരോ ഘട്ടത്തിന്റെയും ഡെക്ക് വേറെയാണ്. ഇല്ലാത്ത വരുമാനത്തിന് ഒഴിഞ്ഞ ഗ്രാഫ് വേണ്ട; ഉള്ളത് കാണിക്കുക, അടുത്ത നാഴികക്കല്ലും. നിങ്ങൾ ഏത് ഘട്ടത്തിലാണ്?",
 cap_en="Pre-seed (idea or prototype up to the first product, the MVP or minimum viable product), seed (early users or revenue) and Series A (a repeatable model with growing revenue) each need a different deck. Don't keep empty revenue charts; show what you have and the next milestone. Which stage are you at?",
 cap_mg="Pre-seed (idea allenkil prototype muthal aadya ulppannam, MVP, vare), seed (aadya upayokthaakkalo varumaanamo), Series A (valarunna varumaanamulla aavarthikkaavunna model): oro ghattathinteyum deck vereyaanu. Illaattha varumaanathinu ozhinja graph venda; ullathu kaanikkuka, aduttha naazhikakkallum. Ningal ethu ghattathilaanu?")

# new (angle 11): the one-page summary says 40 shops, the deck says 25
duo("dkd124", "first_raise_deck", "A", "office", "സമ്മറിയിൽ 40 കട.\nഡെക്കിൽ 25.\nഏത് ശരി?", [
 ("A","wide","ജോബീ, ഒരു പേജ് സമ്മറിയിൽ 40 കടകളിൽ വിൽക്കുന്നു എന്ന്. ഡെക്കിൽ 25. പഴയ സമ്മറിയാണ് പോയത്."),
 ("V","V","നീതൂ, ഇൻവെസ്റ്റർ രണ്ടും വായിക്കും. സമ്മറിയും ഡെക്കും പ്രൊജക്ഷനും ഒരേ നമ്പർ പറയണം."),
 ("A","A","ഇനി ഒരു നമ്പർ മാറിയാൽ മൂന്നിടത്തും ഒരുമിച്ച് മാറ്റും."),
 ("V","wide","ഒരു സത്യം, ഒരു നമ്പർ.")],
 "ഒരു സത്യം,\nഒരു നമ്പർ", CTA_PITCHDECK, theme="new", names=("നീതു", "ജോബി"),
 cap_ml="മീറ്റിംഗിന് മുമ്പ് അയക്കുന്ന ഒരു പേജ് സമ്മറി, പിച്ച് ഡെക്ക്, ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ, ഡാറ്റ റൂം: എല്ലാത്തിലും ഒരേ നമ്പർ വേണം. ഒരു നമ്പർ മാറിയാൽ എല്ലായിടത്തും ഒരുമിച്ച് മാറ്റുക. നിങ്ങളുടെ രേഖകൾ ഒത്തുനോക്കിയോ?",
 cap_en="The one-page summary you send before a meeting, the pitch deck, the financial projections and the data room must all show the same numbers. When one number changes, update it everywhere at once. Have you cross-checked yours?",
 cap_mg="Meeting-inu mumbu ayakkunna oru page summary, pitch deck, financial projection, data room: ellaathilum ore number venam. Oru number maariyaal ellaayidathum orumichu maattuka. Ningalude rekhakal othunokkiyo?")

# crm (angle 14, STORY_THEMES C30): the deck asks for one figure, the nervous founder says a smaller one on the call
duo("dkd125", "first_raise_deck", "B", "beach", "ഡെക്കിൽ 50 ലക്ഷം.\nകോളിൽ ഞാൻ\nപറഞ്ഞു 30", [
 ("A","wide","റോഷനേ, ഡെക്കിൽ 50 ലക്ഷം. കോളിൽ പേടിച്ച് 30 മതി എന്നായി. ഇൻവെസ്റ്റർ നെറ്റി ചുളിച്ചു."),
 ("V","V","ഐശ്വര്യേ, ചോദിക്കുന്ന തുക എല്ലായിടത്തും ഒന്നാകണം. രണ്ട് സംഖ്യ കേട്ടാൽ വിശ്വാസം കുറയും."),
 ("A","A","ഘട്ടം ഘട്ടമായി എടുക്കാനാണെങ്കിൽ, ഓരോ ഘട്ടവും എന്ത് നേടും എന്ന് ഡെക്കിൽ എഴുതാം."),
 ("V","wide","ഡെക്ക് പറഞ്ഞത് തന്നെ നീയും പറയണം.")],
 "ഡെക്കിലെ സംഖ്യ,\nനാവിലും അതേ", CTA_PITCHDECK, theme="crm", names=("ഐശ്വര്യ", "റോഷൻ"),
 cap_ml="ആസ്ക് (ഇൻവെസ്റ്ററോട് ചോദിക്കുന്ന തുക) ഡെക്കിലും കോളിലും ഒന്നാകണം; ഡെക്കിൽ ഒന്നും വാക്കിൽ വേറൊന്നും കേട്ടാൽ ഇൻവെസ്റ്റർക്ക് വിശ്വാസം കുറയും. ഘട്ടം ഘട്ടമായി എടുക്കുന്നെങ്കിൽ ഓരോ ഘട്ടത്തിന്റെയും നാഴികക്കല്ല് ഡെക്കിൽ കാണിക്കുക. നിങ്ങളുടെ ആസ്ക് എല്ലായിടത്തും ഒന്നാണോ?",
 cap_en="The ask (the amount you request from investors) must be the same in the deck and on the call; one figure on the slide and another in your words loses trust. If you raise in stages, show each stage's milestone in the deck. Is your ask the same everywhere?",
 cap_mg="Ask (investor-odu chodikkunna thuka) deck-ilum call-ilum onnaakanam; deck-il onnum vaakkil veronnum kettaal investor-kku vishvaasam kurayum. Ghattam ghattamaayi edukkunnenkil oro ghattathinteyum naazhikakkallu deck-il kaanikkuka. Ningalude ask ellaayidathum onnaano?")

# clause batch 04 (4 Dec, 08:17 refill, helper B): 4 3D reels, SHORT format (3 Dec rule). Next uncovered CURRICULUM clause angles:
# 14c founder vesting + leaver, 14d reserved matters / vetoes, 14e ROFR timelines, 15b lease deposit refund + yearly escalation.
# Facts only from topics.FACTS_CLAUSE. General information, not legal advice; never "court-proof", no stamp duty or interest figures, never a dispute outcome.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CC, CR = topics.CTA_CLAUSE, topics.CTA_REDFLAG

# new (angle 14c): the investor's agreement asks the founder's own shares to vest
duo("cld020", "term_sheet", "A", "hostel", "സ്വന്തം ഷെയറിനും\nവെസ്റ്റിംഗ്?\nഇൻവെസ്റ്റർ പറഞ്ഞു", [
 ("A", "wide", "ആദിലേ, ഇൻവെസ്റ്റർ പറയുന്നു എന്റെ സ്വന്തം ഷെയറും കുറേശ്ശേ വെസ്റ്റ് ആകണം എന്ന്!"),
 ("V", "V", "ശ്വേതേ, അതാണ് ഫൗണ്ടർ വെസ്റ്റിംഗ്. നീ കൂടെ നിൽക്കുന്നതിനനുസരിച്ച് ഷെയർ സ്വന്തമാകും."),
 ("A", "A", "എന്നെ പുറത്താക്കിയാലോ?"),
 ("V", "wide", "അതിനാണ് ഗുഡ് ലീവർ, ബാഡ് ലീവർ വരി. പോകുന്ന കാരണം നോക്കി ഷെയർ. അത് വായിച്ചിട്ട് ഒപ്പിട്.")],
 "വെസ്റ്റിംഗ് ശരി,\nലീവർ വരി വായിക്കൂ", CR, theme="faq", names=("ശ്വേത", "ആദിൽ"),
 cap_ml="ഫൗണ്ടർ വെസ്റ്റിംഗ് എന്നാൽ ഫൗണ്ടറുടെ സ്വന്തം ഷെയറും കമ്പനിയിൽ തുടരുന്നതിനനുസരിച്ച് കുറേശ്ശേ സ്വന്തമാകുന്ന വ്യവസ്ഥ; പല ഇൻവെസ്റ്റർ കരാറുകളിലും ഇത് കാണും. ഗുഡ് ലീവർ, ബാഡ് ലീവർ വരി (പോകുന്ന കാരണം അനുസരിച്ച് ഷെയറിന് എന്ത് സംഭവിക്കും) ഒപ്പിടും മുമ്പ് വായിക്കുക. പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ടേം ഷീറ്റിൽ ഇതുണ്ടോ?",
 cap_en="Founder vesting means even the founder's own shares are earned gradually while they stay with the company; many investor agreements include it. Before signing, read the good leaver / bad leaver lines: what happens to your shares depends on why you leave. General information, not legal advice. Is this in your term sheet?",
 cap_mg="Founder vesting ennaal founder-inte swantham share-um company-il thudarunnathinanusarichu kuresse swanthamaakunna vyavastha; pala investor karaarukalilum ithu kaanum. Good leaver, bad leaver vari (pokunna kaaranam anusarichu share-inu enthu sambhavikkum) oppidum mumbu vaayikkuka. Pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude term sheet-il ithundo?")

# new (angle 14d): a long veto list in the shareholders' agreement, even for hiring staff
duo("cld021", "term_sheet", "B", "bank", "ഒരു സ്റ്റാഫിനെ എടുക്കാനും\nഇൻവെസ്റ്ററുടെ സമ്മതം?", [
 ("A", "wide", "ഹാരിസേ, കരാറിൽ ഒരു ലിസ്റ്റ്: സ്റ്റാഫിനെ എടുക്കാൻ പോലും ഇൻവെസ്റ്ററുടെ സമ്മതം വേണം!"),
 ("V", "V", "ദേവികേ, അതാണ് റിസർവ്ഡ് മാറ്റേഴ്സ്: ഇൻവെസ്റ്റർക്ക് വീറ്റോ, അതായത് തടയാൻ അവകാശം."),
 ("A", "A", "ദിവസവും ഉള്ള കാര്യങ്ങൾക്കും?"),
 ("V", "wide", "വീറ്റോ വലിയ തീരുമാനങ്ങൾക്ക് മാത്രമാക്കാൻ ചോദിക്ക്. കമ്പനി നടത്തുന്നത് നീയാണ്.")],
 "വീറ്റോ വലിയതിന്,\nനടത്തിപ്പ് നിനക്ക്", CR, theme="new", names=("ദേവിക", "ഹാരിസ്"),
 cap_ml="റിസർവ്ഡ് മാറ്റേഴ്സ് എന്നാൽ ഇൻവെസ്റ്ററുടെ സമ്മതമില്ലാതെ കമ്പനിക്ക് എടുക്കാൻ പറ്റാത്ത തീരുമാനങ്ങളുടെ ലിസ്റ്റ്; ഇൻവെസ്റ്റർക്ക് അവയിൽ വീറ്റോ (തടയാനുള്ള അവകാശം) ഉണ്ട്. ലിസ്റ്റ് വളരെ നീണ്ടതാണെങ്കിൽ ദിവസേനയുള്ള നടത്തിപ്പ് പോലും കുടുങ്ങും; വലിയ തീരുമാനങ്ങളിലേക്ക് ചുരുക്കാൻ ചർച്ച ചെയ്യുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ ലിസ്റ്റിൽ എത്ര കാര്യങ്ങൾ?",
 cap_en="Reserved matters are the decisions a company can't take without the investor's consent; the investor holds a veto (a right to block) over them. If the list is very long, even day-to-day running gets stuck, so negotiate it down to the big decisions. General information only. How long is your list?",
 cap_mg="Reserved matters ennaal investor-ude sammathamillaathe company-kku edukkaan pattaattha theerumaanangalude list; investor-kku avayil veto (thadayaanulla avakaasham) undu. List valare neendathaanenkil divaseneyulla nadatthippu polum kudungum; valiya theerumaanangalilekku churukkaan charcha cheyyuka. Pothuvaaya vivaram maathram. Ningalude list-il ethra kaaryangal?")

# new (angle 14e): a co-founder found a buyer for some shares, but the first-refusal clause has no time limit
duo("cld022", "term_sheet", "A", "park", "ഷെയർ വാങ്ങാൻ ആളുണ്ട്.\nആറ് മാസമായി\nകാത്തിരിപ്പ്", [
 ("V", "wide", "നിളേ, എന്റെ ഷെയർ വാങ്ങാൻ ഒരാൾ റെഡി. ഇൻവെസ്റ്റർ ആറ് മാസമായി മറുപടി തരുന്നില്ല."),
 ("A", "A", "ഗോകുലേ, റൈറ്റ് ഓഫ് ഫസ്റ്റ് റെഫ്യൂസൽ: പുറത്ത് വിൽക്കും മുമ്പ് ഉള്ളവർക്ക് ആദ്യ അവകാശം."),
 ("V", "V", "പക്ഷേ അതിൽ സമയപരിധി ഇല്ല!"),
 ("A", "wide", "അതാണ് കുരുക്ക്. തീരുമാനിക്കാൻ ഒരു നിശ്ചിത സമയം എഴുതണം; അത് കഴിഞ്ഞാൽ നിനക്ക് വിൽക്കാം.")],
 "ആദ്യ അവകാശം ശരി,\nഅനന്ത കാത്തിരിപ്പ് വേണ്ട", CR, theme="faq", names=("നിള", "ഗോകുൽ"),
 cap_ml="റൈറ്റ് ഓഫ് ഫസ്റ്റ് റെഫ്യൂസൽ (ROFR) എന്നാൽ ഒരു ഷെയർഹോൾഡർ പുറത്തുള്ളവർക്ക് വിൽക്കും മുമ്പ് ഇപ്പോഴുള്ളവർക്ക് ആദ്യം വാങ്ങാനുള്ള അവകാശം. അതിൽ മറുപടിക്ക് ഒരു നിശ്ചിത സമയപരിധി ഇല്ലെങ്കിൽ വിൽപന മാസങ്ങളോളം കുടുങ്ങാം. പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ കരാറിൽ സമയപരിധി ഉണ്ടോ?",
 cap_en="A right of first refusal (ROFR) means that before a shareholder sells to an outsider, the existing holders get the first chance to buy. Without a fixed deadline to answer, a sale can be stuck for months. General information, not legal advice. Does your agreement set a deadline?",
 cap_mg="Right of first refusal (ROFR) ennaal oru shareholder puratthullavarkku vilkkum mumbu nilavilullavarkku aadyam vaangaanulla avakaasham. Athil marupadikku oru nishchitha samayaparidhi illenkil vilpana maasangalolam kudungaam. Pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude karaaril samayaparidhi undo?")

# new (angle 15b): a pharmacy left its shop; the deposit is held back and the yearly rent rise had no limit
duo("cld023", "lease_franchise", "B", "pharmacy", "കട ഒഴിഞ്ഞു.\nഡെപ്പോസിറ്റ് ഇപ്പോഴും\nഉടമയുടെ കയ്യിൽ", [
 ("A", "wide", "ഷഫീഖേ, ഫാർമസി ഒഴിഞ്ഞിട്ട് മൂന്ന് മാസം. ഡെപ്പോസിറ്റ് പെയിന്റിംഗിന് പിടിക്കും എന്ന് ഉടമ."),
 ("V", "V", "അനഘേ, എപ്പോൾ തിരികെ, എന്തിനൊക്കെ പിടിക്കാം എന്ന് ലീസിൽ എഴുതാത്തതാണ് പ്രശ്നം."),
 ("A", "A", "വാടക എല്ലാ വർഷവും കൂട്ടും എന്നും ഉണ്ടായിരുന്നു. എത്ര എന്നില്ല."),
 ("V", "wide", "അടുത്ത ലീസിൽ മൂന്നും എഴുത്: തിരികെ തരുന്ന ദിവസം, പിടിക്കാവുന്നവ, വർദ്ധന എത്ര.")],
 "ഒഴിയുന്ന ദിവസത്തെ കാര്യം\nഒപ്പിടുമ്പോൾ", CC, theme="faq", names=("അനഘ", "ഷഫീഖ്"),
 cap_ml="കട ലീസിൽ ഒപ്പിടും മുമ്പ് മൂന്ന് കാര്യം എഴുതി വാങ്ങുക: ഡെപ്പോസിറ്റ് തിരികെ തരുന്ന ദിവസം, അതിൽ നിന്ന് എന്തിനൊക്കെ പിടിക്കാം, വർഷം തോറുമുള്ള വാടക വർദ്ധന എത്ര. ലോക്ക്-ഇൻ കാലവും നോക്കുക. പൊതുവായ വിവരം മാത്രം. കട വാടകയ്ക്ക് എടുക്കുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Before signing a shop lease, get three things in writing: the date the deposit comes back, what can be deducted from it, and how much the yearly rent rise is. Check the lock-in period too. General information only. Send this to someone about to rent a shop.",
 cap_mg="Kada lease-il oppidum mumbu moonnu kaaryam ezhuthi vaanguka: deposit thirike tharunna divasam, athil ninnu enthinokke pidikkaam, varsham thorumulla vaadaka varddhana ethra. Lock-in kaalavum nokkuka. Pothuvaaya vivaram maathram. Kada vaadakaykku edukkunna oraalkku ayakkoo.")

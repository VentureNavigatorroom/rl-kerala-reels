# nri batch 06 (30 Nov, 12:17 slot): 3D duo reels, curriculum angles 4, 8, 9 (explainers first). Facts only from topics.FACTS_NRI.
# Never promise a loan or subsidy; never say when a subsidy is released; banks decide. Invented names and places.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_PRAVASI, CTA_NORKA = topics.CTA_PRAVASI, topics.CTA_NORKA

# new (explainer): "What is FC-GPR?" a Gulf roommate is putting money into his brother's company in Kerala
duo("pvd018", "nri_investing", "B", "gulfroom", "ഇക്കാക്കയുടെ കമ്പനിക്ക്\nദുബായിൽ നിന്ന് പൈസ.\nഷെയർ കിട്ടി. പിന്നെ?", [
 ("V","wide","നസീറേ, നാട്ടിലെ അനിയന്റെ കമ്പനിയിൽ ഞാൻ പൈസ ഇട്ടു. അവർ എനിക്ക് ഷെയർ തന്നു. ഇനി ഒന്നും ചെയ്യാനില്ലല്ലോ?"),
 ("A","A","ഷംസൂ, നീ വിദേശത്ത് താമസിക്കുന്ന ആളാ. നിനക്ക് ഷെയർ കൊടുത്താൽ കമ്പനി FC-GPR ഫയൽ ചെയ്യണം."),
 ("V","V","FC-GPR? അതെന്താ?"),
 ("A","A","വിദേശത്തുള്ള ആൾക്ക് ഷെയർ കൊടുത്തത് RBI-യെ അറിയിക്കുന്ന ഫോം. ഷെയർ കൊടുത്ത് 30 ദിവസത്തിനകം. FEMA എന്ന നിയമത്തിന് കീഴിൽ."),
 ("V","wide","പൈസ അയച്ചാൽ പോരാ. 30 ദിവസത്തിനകം ഒരു കത്തും വേണം.")],
 "FC-GPR: വിദേശത്തുള്ളവർക്ക്\nഷെയർ, 30 ദിവസത്തിനകം", CTA_PRAVASI, theme="new",
 cap_ml="FC-GPR എന്താണ്? വിദേശത്ത് താമസിക്കുന്ന ഒരാൾക്ക് ഇന്ത്യൻ കമ്പനി ഷെയർ കൊടുത്താൽ, അത് RBI-യെ അറിയിക്കുന്ന ഫോം. FEMA (വിദേശ നാണ്യ നിയമം) പ്രകാരം, ഷെയർ കൊടുത്ത് 30 ദിവസത്തിനകം. ഗൾഫിലുള്ള ആരെങ്കിലും നിങ്ങളുടെ കമ്പനിയിൽ ഷെയർ എടുത്തിട്ടുണ്ടോ?",
 cap_en="What is FC-GPR? The form that tells the RBI an Indian company issued shares to a person living abroad, under FEMA (the foreign exchange law), within 30 days of issuing them. Has someone in the Gulf taken shares in your company?",
 cap_mg="FC-GPR enthaanu? Videshathu thaamasikkunna oraalkku Indian company share koduthaal, athu RBI-ye ariyikkunna form. FEMA (videsha naanya niyamam) prakaaram, share koduthu 30 divasathinakam. Gulf-il ulla aarenkilum ningalude company-il share eduthittundo?")

# faq (explainer): "What is PMEGP?" a returnee hears the name at an Akshaya centre
duo("pvd019", "gulf_returnee", "B", "akshaya", "\"PMEGP-ക്ക് നോക്ക്\"\nഎല്ലാവരും പറയുന്നു.\nഅതെന്താ?", [
 ("V","wide","സുധേച്ചീ, ബഹ്‌റൈനിൽ നിന്ന് വന്നതേ ഉള്ളൂ. എല്ലാവരും PMEGP-ക്ക് നോക്ക് എന്ന് പറയുന്നു. അതെന്താ?"),
 ("A","A","രമേശേ, പുതിയ സംരംഭം തുടങ്ങുന്നവർക്ക് ബാങ്ക് ലോണും അതിനോടൊപ്പം മാർജിൻ മണി സബ്സിഡിയും ഉള്ള കേന്ദ്ര പദ്ധതി. KVIC ആണ് നോഡൽ ഏജൻസി."),
 ("V","V","അപ്പോ ലോൺ ഉറപ്പല്ലേ?"),
 ("A","A","അല്ല. ലോൺ തീരുമാനിക്കുന്നത് ബാങ്കാ. പുതിയ യൂണിറ്റിന് മാത്രം, സ്വന്തം വിഹിതവും വേണം. ഇപ്പോഴത്തെ ഗൈഡ്‌ലൈൻ നോക്കണം."),
 ("V","wide","പദ്ധതിയുടെ പേര് സർക്കാരിന്റേത്. തീരുമാനം ബാങ്കിന്റേത്.")],
 "PMEGP: ബാങ്ക് ലോൺ +\nസബ്സിഡി, തീരുമാനം ബാങ്കിന്", CTA_NORKA, theme="faq",
 cap_ml="PMEGP എന്താണ്? പുതിയ സംരംഭങ്ങൾക്ക് ബാങ്ക് ലോണും മാർജിൻ മണി സബ്സിഡിയും ഉള്ള കേന്ദ്ര പദ്ധതി (Prime Minister's Employment Generation Programme), KVIC നോഡൽ ഏജൻസി. പുതിയ യൂണിറ്റുകൾക്ക് മാത്രം, സ്വന്തം വിഹിതം വേണം, ലോൺ ബാങ്ക് തീരുമാനിക്കും. ഇപ്പോഴത്തെ ഗൈഡ്‌ലൈൻ നോക്കിയോ?",
 cap_en="What is PMEGP? The Prime Minister's Employment Generation Programme: a bank loan with a margin-money subsidy for new units, with KVIC as the nodal agency. New units only, your own share is needed, and the bank decides the loan. Have you read the live guidelines?",
 cap_mg="PMEGP enthaanu? Puthiya samrambhangalkku bank loan-um margin money subsidy-um ulla kendra padhathi (Prime Minister's Employment Generation Programme), KVIC nodal agency. Puthiya unit-ukalkku maathram, swantham vihitham venam, loan bank theerumaanikkum. Ippozhathe guideline nokkiyo?")

# faq: a husband already has a PMEGP unit; the wife plans a second one; one person per family (self + spouse)
duo("pvd020", "family_business_nri", "B", "kitchen", "ഭർത്താവിന്\nPMEGP യൂണിറ്റ് ഉണ്ട്.\nഭാര്യയ്ക്കും ഒന്ന്?", [
 ("A","wide","രാജേഷേട്ടാ, ചേട്ടന്റെ പ്രിന്റിംഗ് യൂണിറ്റ് PMEGP-യിലല്ലേ? എന്റെ പേരിൽ ഒരു അച്ചാർ യൂണിറ്റിനും അപേക്ഷിക്കാം."),
 ("V","V","ബിന്ദൂ, PMEGP-യിൽ ഒരു കുടുംബത്തിന് ഒരാൾ എന്നാ. കുടുംബം എന്നാൽ നീയും ഞാനും."),
 ("A","A","അപ്പോ രണ്ട് പേരുകൾ, രണ്ട് യൂണിറ്റ് എന്ന കണക്ക് നടക്കില്ല?"),
 ("V","V","ഇല്ല. അച്ചാർ യൂണിറ്റിന് വേറെ വഴി നോക്കണം. ഇപ്പോഴത്തെ ഗൈഡ്‌ലൈൻ വെച്ച് ടീമിനോട് ചോദിക്കാം."),
 ("A","wide","അടുക്കള രണ്ടാണെങ്കിലും, PMEGP-യിൽ കുടുംബം ഒന്നാ.")],
 "PMEGP: ഒരു കുടുംബം\n(ഭർത്താവ് + ഭാര്യ), ഒരാൾ", CTA_NORKA, theme="faq",
 cap_ml="ഭർത്താവിന് PMEGP യൂണിറ്റ് ഉണ്ടെങ്കിൽ ഭാര്യയുടെ പേരിൽ രണ്ടാമത്തേത്? PMEGP (കേന്ദ്രത്തിന്റെ ലോൺ + സബ്സിഡി പദ്ധതി) ഗൈഡ്‌ലൈനിൽ ഒരു കുടുംബത്തിന് (സ്വന്തം + ജീവിതപങ്കാളി) ഒരാൾ മാത്രം. ഇപ്പോഴത്തെ ഗൈഡ്‌ലൈൻ ഉറപ്പാക്കുക. നിങ്ങളുടെ വീട്ടിൽ ആരുടെ പേരിലാണ് പ്ലാൻ?",
 cap_en="Husband already has a PMEGP unit, so a second one in the wife's name? Under the PMEGP guidelines (the central loan-plus-subsidy scheme) it is one person per family, meaning self and spouse. Check the live guidelines. Whose name is your plan in?",
 cap_mg="Bharthaavinu PMEGP unit undenkil bhaaryayude peril randaamathethu? PMEGP (kendrathinte loan + subsidy padhathi) guideline-il oru kudumbathinu (swantham + jeevithapankaali) oraal maathram. Ippozhathe guideline urappaakkuka. Ningalude veettil aarude peril aanu plan?")

# crm (invented): a general-category returnee in town thinks PMEGP needs no money of his own; own share is 10%
duo("pvd021", "gulf_returnee", "B", "bank", "\"സബ്സിഡിയും ലോണും\nഉണ്ടല്ലോ, എന്റെ കയ്യിൽ\nനിന്ന് ഒന്നും വേണ്ട\"", [
 ("V","wide","ശ്രുതീ, PMEGP-യിൽ ലോണും സബ്സിഡിയും ഉണ്ടല്ലോ. എന്റെ കയ്യിൽ നിന്ന് ഒരു രൂപ പോലും ഇടേണ്ടല്ലോ?"),
 ("A","A","മനോജേ, അങ്ങനെയല്ല. ജനറൽ വിഭാഗത്തിൽ പ്രോജക്റ്റ് ചെലവിന്റെ 10% സ്വന്തം വിഹിതമായി ഇടണം."),
 ("V","V","പത്ത് ശതമാനമോ? ഗൾഫിലെ സേവിംഗ്സ് മുഴുവൻ മെഷീൻ ബുക്കിംഗിന് കൊടുത്തല്ലോ!"),
 ("A","A","അതാ പ്രശ്നം. ആ 10% ആദ്യം മാറ്റിവെക്ക്. സ്പെഷ്യൽ വിഭാഗക്കാർക്ക് 5% ആണ്. ലോൺ ബാങ്ക് തീരുമാനിക്കും."),
 ("V","wide","പദ്ധതിയിൽ കയറാനും ഒരു ടിക്കറ്റ് വേണം. അത് നമ്മുടെ 10%.")],
 "PMEGP: സ്വന്തം വിഹിതം\n10% (സ്പെഷ്യൽ 5%)", CTA_PRAVASI, theme="crm",
 cap_ml="PMEGP-യിൽ സ്വന്തം പൈസ ഒന്നും വേണ്ടെന്ന് കരുതിയോ? ജനറൽ വിഭാഗത്തിൽ പ്രോജക്റ്റ് ചെലവിന്റെ 10% സ്വന്തം വിഹിതം വേണം, സ്പെഷ്യൽ വിഭാഗങ്ങൾക്ക് (സ്ത്രീകൾ, SC/ST/OBC, ന്യൂനപക്ഷങ്ങൾ, വിമുക്തഭടന്മാർ ഉൾപ്പെടെ) 5%. ലോൺ ബാങ്കാണ് തീരുമാനിക്കുന്നത്. നിങ്ങളുടെ വിഹിതം മാറ്റിവെച്ചോ?",
 cap_en="Thought PMEGP needs none of your own money? General category applicants put in 10% of the project cost; special categories (including women, SC/ST/OBC, minorities, ex-servicemen) 5%. The bank decides the loan. Have you set your share aside?",
 cap_mg="PMEGP-yil swantham paisa onnum vendennu karuthiyo? General vibhaagathil project chelavinte 10% swantham vihitham venam, special vibhaagangalkku (sthreekal, SC/ST/OBC, nyoonapakshangal, vimukthabhadanmaar ulppede) 5%. Loan bank aanu theerumaanikkunnathu. Ningalude vihitham maattivecho?")

# faq: a returnee's wife wants the NDPREM loan in her name though she never worked abroad
duo("pvd022", "returnee_loan", "B", "homestay", "ഗൾഫിൽ പോയത് ഭർത്താവ്.\nNORKA ലോൺ\nഭാര്യയുടെ പേരിൽ?", [
 ("A","wide","ജോമോനേ, ഹോംസ്റ്റേയുടെ NORKA ലോൺ എന്റെ പേരിൽ എടുത്താലോ? ബിസിനസ് നോക്കുന്നത് ഞാനാണല്ലോ."),
 ("V","V","ടീനേ, NDPREM വിദേശത്ത് കുറഞ്ഞത് 2 വർഷം ജോലി ചെയ്ത് സ്ഥിരമായി തിരിച്ചുവന്ന കേരളീയർക്കുള്ളതാ. സൗദിയിൽ പോയത് ഞാനല്ലേ?"),
 ("A","A","അപ്പോ നീ തന്നെ അപേക്ഷിക്കണം?"),
 ("V","V","അതെ, യോഗ്യതയുള്ള ആൾ തന്നെ അപേക്ഷിക്കണം. ലോൺ പാർട്ണർ ബാങ്ക് തീരുമാനിക്കും. നീ നടത്തിപ്പ് നോക്ക്, ഞാൻ പേപ്പർ."),
 ("A","wide","പ്രവാസം ആരുടേതോ, അപേക്ഷയും അയാളുടേത്.")],
 "NDPREM: തിരിച്ചുവന്ന\nപ്രവാസിയുടെ പേരിൽ", CTA_NORKA, theme="faq",
 cap_ml="NORKA NDPREM (പ്രവാസികൾ തിരിച്ചുവന്ന് തുടങ്ങുന്ന സംരംഭങ്ങൾക്കുള്ള ലോൺ പിന്തുണ) വിദേശത്ത് കുറഞ്ഞത് 2 വർഷം ജോലി ചെയ്ത് സ്ഥിരമായി തിരിച്ചെത്തിയ കേരളീയർക്കാണ്. അതിനാൽ അപേക്ഷകൻ ആ ആളായിരിക്കണം. ലോൺ പാർട്ണർ ബാങ്കുകൾ തീരുമാനിക്കും. നിങ്ങളുടെ വീട്ടിൽ ആരാണ് പ്രവാസി?",
 cap_en="NORKA NDPREM (loan support for returnees starting a business) is for Keralites who worked abroad for at least 2 years and came back for good, so the applicant must be that person. Partner banks decide the loan. Who is the returnee in your family?",
 cap_mg="NORKA NDPREM (pravaasikal thirichuvannu thudangunna samrambhangalkkulla loan pinthuna) videshathu kuranjathu 2 varsham joli cheythu sthiramaayi thiricheththiya Keraleeyarkkaanu. Athinaal apekshakan aa aalaayirikkanam. Loan partner banks theerumaanikkum. Ningalude veettil aaraanu pravaasi?")

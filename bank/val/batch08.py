# Valuation batch 08 (1 Dec, 04:17 run). "What is X?" explainers: DCF, comparables, net asset value, merchant banker,
# fair value for NRI investment, preferential allotment. Facts only from topics.FACTS_VAL. NEVER a value or our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_VALUATION, CTA_WORTH = topics.CTA_VALUATION, topics.CTA_WORTH

duo("qv055", "raising_round", "A", "office", "\"റിപ്പോർട്ടിൽ\nഡിസിഎഫ് എന്ന്.\nഅതെന്താ മരുന്നോ?\"", [
 ("A","wide","രാഹുലേ, വാല്യുവേഷൻ റിപ്പോർട്ടിൽ ഡിസിഎഫ് എന്ന് എഴുതിയിരിക്കുന്നു. അതെന്താ?"),
 ("V","V","നേഹേ, ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ. ഭാവിയിൽ വരുമെന്ന് കരുതുന്ന പണം ഇന്നത്തെ കണക്കിലേക്ക് മാറ്റുന്ന രീതി."),
 ("A","A","അപ്പോ ഭാവി കണക്ക് തെറ്റിയാൽ?"),
 ("V","V","വാല്യുവേഷനും മാറും. അതുകൊണ്ട് പ്രൊജക്ഷനിലെ ഓരോ സംഖ്യയ്ക്കും കാരണം വേണം."),
 ("A","wide","അപ്പോ ഡിസിഎഫിന്റെ ബലം പ്രൊജക്ഷന്റെ ബലം."),
 ("V","wide","നാളത്തെ പണം, ഇന്നത്തെ കണക്ക്.")],
 "നാളത്തെ പണം,\nഇന്നത്തെ കണക്ക്", CTA_VALUATION, theme="faq",
 cap_ml="ഡിസിഎഫ് (ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ) എന്നാൽ ഭാവിയിൽ പ്രതീക്ഷിക്കുന്ന പണം ഇന്നത്തെ മൂല്യത്തിലേക്ക് മാറ്റി കണക്കാക്കുന്ന വാല്യുവേഷൻ രീതി. പ്രൊജക്ഷൻ ദുർബലമായാൽ വാല്യുവേഷനും ദുർബലം. നിങ്ങളുടെ പ്രൊജക്ഷന് കാരണങ്ങളുണ്ടോ?",
 cap_en="DCF (discounted cash flow) is a valuation method that turns the cash you expect in future into today's terms. Weak projections make a weak valuation. Does each number in your projections have a reason?",
 cap_mg="DCF (discounted cash flow) ennaal bhaaviyil prathikshikkunna panam innathe moolyathilekku maatti kanakkaakkunna valuation reethi. Projection durbalam aayaal valuation-um durbalam. Ningalude projection-nu kaaranangal undo?")

duo("qv056", "raising_round", "B", "cafe", "\"അവരുടെ\nസ്റ്റാർട്ടപ്പിന് ഇത്ര.\nഅപ്പോ നമുക്കും\"", [
 ("A","wide","റോഷനേ, നമ്മുടെ പോലത്തെ ഒരു ആപ്പ് ഫണ്ട് എടുത്തു എന്ന് വാർത്ത. അവരുടെ അതേ കണക്ക് നമുക്കും പറയാം."),
 ("V","V","ആൽവിനേ, അതാണ് കംപാരബിൾസ് രീതി. സമാനമായ കമ്പനികളോ ഡീലുകളോ നോക്കി താരതമ്യം ചെയ്യുന്നത്."),
 ("A","A","എങ്കിൽ കോപ്പി ചെയ്യാമല്ലോ."),
 ("V","V","കോപ്പിയല്ല, താരതമ്യം. അവരുടെ വരുമാനം, ഘട്ടം, ഉപയോക്താക്കൾ നമ്മുടേതുമായി ചേരുന്നുണ്ടോ എന്ന് നോക്കണം."),
 ("A","wide","അപ്പോ ആദ്യം അവരെപ്പോലെ ആണോ എന്ന് തെളിയിക്കണം."),
 ("V","wide","താരതമ്യം ചെയ്യാം, കോപ്പി ചെയ്യരുത്.")],
 "താരതമ്യം ചെയ്യാം,\nകോപ്പി ചെയ്യരുത്", CTA_WORTH, theme="faq",
 cap_ml="കംപാരബിൾസ് രീതി എന്നാൽ സമാനമായ കമ്പനികളോ ഡീലുകളോ നോക്കി വാല്യുവേഷൻ താരതമ്യം ചെയ്യുന്നത്. വാർത്തയിലെ സംഖ്യ കോപ്പി ചെയ്യരുത്; ഘട്ടവും വരുമാനവും ശരിക്കും സമാനമാണോ എന്ന് നോക്കണം. ഈ രീതി കേട്ടിട്ടുണ്ടോ?",
 cap_en="The comparables method values a company by looking at similar companies or deals. Don't copy a number from the news; check whether the stage and revenue really match. Heard of this method?",
 cap_mg="Comparables reethi ennaal samaanamaaya company-kalo deal-ukalo nokki valuation thaaratham cheyyunnathu. Vaarthayile sankhya copy cheyyaruthu; ghattavum varumaanavum samaanamaano ennu nokkanam. Ee reethi kettittundo?")

duo("qv057", "partner_exit", "A", "tailor", "\"മെഷീനും\nകെട്ടിടവും മാത്രം\nഎണ്ണിയാൽ മതിയോ?\"", [
 ("A","wide","മോഹനേട്ടാ, പാർട്ണർ പിരിയുന്നു. തയ്യൽ മെഷീനും കടമുറിയും മാത്രം എണ്ണി ഷെയർ കണക്കാക്കാം."),
 ("V","V","ഉഷേ, അതാണ് നെറ്റ് അസറ്റ് വാല്യു. ആസ്തി എല്ലാം കൂട്ടി കടം കുറച്ചാൽ കിട്ടുന്നത്."),
 ("A","A","അപ്പോ അതല്ലേ ശരി?"),
 ("V","V","ആസ്തി കൂടുതലുള്ള ബിസിനസിന് ചേരും. പക്ഷേ സ്ഥിരം കസ്റ്റമർമാരും വരുമാനവും ഉണ്ടെങ്കിൽ മറ്റു രീതികളും നോക്കണം."),
 ("A","wide","അപ്പോ ആവശ്യം നോക്കി രീതി, ഇഷ്ടം നോക്കിയല്ല."),
 ("V","wide","ആസ്തി എണ്ണം ഒരു രീതി മാത്രം.")],
 "ആസ്തി എണ്ണം\nഒരു രീതി മാത്രം", CTA_VALUATION, theme="crm",
 cap_ml="നെറ്റ് അസറ്റ് വാല്യു എന്നാൽ എല്ലാ ആസ്തിയും കൂട്ടി കടം കുറച്ചാൽ കിട്ടുന്ന സംഖ്യ. ആസ്തി കൂടുതലുള്ള ബിസിനസിന് ഇത് ചേരും; വരുമാനം വളരുന്ന ബിസിനസിന് മറ്റു രീതികളും നോക്കണം. പാർട്ണർ പിരിയുന്ന കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="Net asset value is what you get when you add up all assets and subtract debts. It suits asset-heavy businesses; a business with growing revenue needs other methods too. Send this to a friend whose partner is leaving.",
 cap_mg="Net asset value ennaal ella aasthiyum kootti kadam kurachaal kittunna sankhya. Aasthi kooduthalulla business-inu ithu cherum; varumaanam valarunna business-inu mattu reethikalum nokkanam. Partner piriyunna koottukaaranu ayakkoo.")

duo("qv058", "raising_round", "B", "juiceshop", "\"മർച്ചന്റ്\nബാങ്കർ? ബാങ്ക്\nമാനേജരാണോ?\"", [
 ("A","wide","നൗഷാദേ, വാല്യുവേഷന് മർച്ചന്റ് ബാങ്കർ വേണ്ടി വരാം എന്ന് പറഞ്ഞു. അത് നമ്മുടെ ബാങ്ക് മാനേജരാണോ?"),
 ("V","V","റസിയാ, അല്ല. സെബി രജിസ്ട്രേഷനുള്ള ഒരു ധനകാര്യ സ്ഥാപനമാണ്. സെബി എന്നാൽ ഓഹരി വിപണി നിയന്ത്രിക്കുന്ന സർക്കാർ ബോർഡ്."),
 ("A","A","എല്ലാ വാല്യുവേഷനും അവർ വേണോ?"),
 ("V","V","എല്ലാത്തിനും അല്ല. ആവശ്യം അനുസരിച്ച് സിഎ, രജിസ്റ്റേർഡ് വാല്യുവർ, അല്ലെങ്കിൽ മർച്ചന്റ് ബാങ്കർ."),
 ("A","wide","അപ്പോ ആദ്യം ചോദിക്കേണ്ടത് എന്തിനാണ് റിപ്പോർട്ട് എന്ന്."),
 ("V","wide","ആവശ്യം ആദ്യം, ആള് പിന്നെ.")],
 "ആവശ്യം ആദ്യം,\nആള് പിന്നെ", CTA_VALUATION, theme="faq",
 cap_ml="സെബി രജിസ്റ്റേർഡ് മർച്ചന്റ് ബാങ്കർ എന്നാൽ ഓഹരി വിപണി ബോർഡായ സെബിയിൽ രജിസ്റ്റർ ചെയ്ത ധനകാര്യ സ്ഥാപനം. ചില വാല്യുവേഷനുകൾ അവർക്കോ സിഎയ്ക്കോ രജിസ്റ്റേർഡ് വാല്യുവർക്കോ ചെയ്യാം; ആവശ്യം നോക്കിയാണ് തീരുമാനം. നിങ്ങളുടെ ആവശ്യം എന്താണ്?",
 cap_en="A SEBI-registered merchant banker is a financial firm registered with SEBI, the securities market board. Depending on the purpose, a valuation may come from them, a CA or a registered valuer. What is your purpose?",
 cap_mg="SEBI registered merchant banker ennaal share market board aaya SEBI-yil register cheytha financial sthaapanam. Chila valuation-ukal avarkko CA-kko registered valuer-kko cheyyaam; aavashyam nokkiyaanu theerumaanam. Ningalude aavashyam enthaanu?")

duo("qv059", "nri_share_issue", "A", "gulfoffice", "\"ദുബായിലെ\nചേട്ടന് ഷെയർ.\nനമ്മൾ പറയുന്ന നിരക്കിൽ\"", [
 ("A","wide","ആസിഫേ, ദുബായിലുള്ള ചേട്ടൻ നാട്ടിലെ കമ്പനിയിൽ പണം ഇടുന്നു. ഷെയർ ഞങ്ങൾ പറയുന്ന നിരക്കിൽ കൊടുക്കാം."),
 ("V","V","ഷഹാനേ, വിദേശത്തുള്ളവർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ഫെയർ വാല്യുവിന് താഴെ പറ്റില്ല."),
 ("A","A","ഫെയർ വാല്യു എന്നാൽ?"),
 ("V","V","അംഗീകൃത രീതിയിൽ കണക്കാക്കിയ ന്യായമായ മൂല്യം. സിഎയോ മർച്ചന്റ് ബാങ്കറോ കോസ്റ്റ് അക്കൗണ്ടന്റോ സർട്ടിഫൈ ചെയ്യണം."),
 ("A","wide","അപ്പോ കുടുംബമായാലും കണക്ക് നിയമപ്രകാരം."),
 ("V","wide","ബന്ധം വീട്ടിൽ, കണക്ക് നിയമത്തിൽ.")],
 "ബന്ധം വീട്ടിൽ,\nകണക്ക് നിയമത്തിൽ", CTA_VALUATION, theme="crm",
 cap_ml="വിദേശത്തുള്ള ബന്ധുവിന് ഷെയർ കൊടുക്കുകയാണോ? ഫെയർ വാല്യു, അതായത് അംഗീകൃത രീതിയിൽ കണക്കാക്കിയ ന്യായമായ മൂല്യത്തിന് താഴെ കൊടുക്കാൻ പറ്റില്ല; സിഎ, മർച്ചന്റ് ബാങ്കർ അല്ലെങ്കിൽ കോസ്റ്റ് അക്കൗണ്ടന്റ് സർട്ടിഫൈ ചെയ്യണം. ഗൾഫിലെ ആ ചേട്ടന് അയക്കൂ.",
 cap_en="Issuing shares to a relative abroad? They cannot be issued below fair value, worked out by an accepted method and certified by a CA, merchant banker or cost accountant. Send this to that relative in the Gulf.",
 cap_mg="Videshathulla bandhuvinu share kodukkukayaano? Fair value, athaayathu angeekritha reethiyil kanakkaakkiya nyaayamaaya moolyathinu thaazhe kodukkaan pattilla; CA, merchant banker allenkil cost accountant certify cheyyanam. Gulf-ile aa chettanu ayakkoo.")

duo("qv060", "raising_round", "A", "courier", "\"പ്രിഫറൻഷ്യൽ\nഅലോട്ട്മെന്റ്.\nപേര് കേട്ടാൽ തല കറങ്ങും\"", [
 ("A","wide","അരവിന്ദേ, മൂന്ന് പരിചയക്കാർക്ക് പുതിയ ഷെയർ കൊടുക്കുന്നതിനെ പ്രിഫറൻഷ്യൽ അലോട്ട്മെന്റ് എന്ന് പറഞ്ഞു. അതെന്താ?"),
 ("V","V","ജയേ, തിരഞ്ഞെടുത്ത കുറച്ച് പേർക്ക് മാത്രം പുതിയ ഷെയർ കൊടുക്കുന്നത്. എല്ലാ ഷെയർഹോൾഡർമാർക്കും ഒരുപോലെ അല്ല."),
 ("A","A","അതിന് പ്രത്യേകം എന്തെങ്കിലും വേണോ?"),
 ("V","V","വേണം. അതിന് രജിസ്റ്റേർഡ് വാല്യുവറുടെ റിപ്പോർട്ട് വേണം. ഐബിബിഐയിൽ രജിസ്റ്റർ ചെയ്ത വിദഗ്ധൻ."),
 ("A","wide","അപ്പോ പരിചയക്കാരായാലും റിപ്പോർട്ട് ആദ്യം."),
 ("V","wide","കുറച്ച് പേർക്ക് ഷെയർ, മുഴുവൻ റിപ്പോർട്ട്.")],
 "കുറച്ച് പേർക്ക് ഷെയർ,\nമുഴുവൻ റിപ്പോർട്ട്", CTA_VALUATION, theme="faq",
 cap_ml="പ്രിഫറൻഷ്യൽ അലോട്ട്മെന്റ് എന്നാൽ തിരഞ്ഞെടുത്ത കുറച്ച് പേർക്ക് മാത്രം പുതിയ ഷെയർ കൊടുക്കുന്നത്. ഇതിന് രജിസ്റ്റേർഡ് വാല്യുവറുടെ (ഐബിബിഐയിൽ രജിസ്റ്റർ ചെയ്ത വിദഗ്ധൻ) റിപ്പോർട്ട് വേണം. പരിചയക്കാർക്ക് ഷെയർ കൊടുക്കാൻ ആലോചിക്കുന്നുണ്ടോ?",
 cap_en="A preferential allotment means issuing new shares to a selected few, not to all shareholders equally. It needs a registered valuer's report (a professional registered with IBBI). Planning to give shares to people you know?",
 cap_mg="Preferential allotment ennaal therenjedutha kurachu perkku maathram puthiya share kodukkunnathu. Ithinu registered valuer-ude (IBBI-yil register cheytha vidagdhan) report venam. Parichayakkaarkku share kodukkaan aalochikkunnundo?")

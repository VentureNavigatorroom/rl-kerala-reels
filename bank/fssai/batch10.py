# FSSAI batch 10 (4 Dec, LOW-stock refill): 10 3D reels, SHORT format (3 Dec rule: hook <= 7 words, at most 4 dialogue lines < 90 chars).
# Built on the NEW FACTS_FSSAI lines checked 4 Dec 2026 on official pages (FSSAI FAQ order 27 Mar 2026, FoSCoS licensing FAQ,
# annual-return advisory 16 Apr 2024, Labelling and Display Regulations 2020, Hygiene Rating guidance). 2026 limits only
# (Rs 1.5 crore / Rs 50 crore). No prices or fees, no promised approval, rating or timeline. Mix: 4 crm, 4 faq, 2 new.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_FSSAI, CTA_FOOD = topics.CTA_FSSAI, topics.CTA_FOOD

# crm (STORY_THEMES C10 kind: a family brand now made by another unit for stores): brand owner + maker's number on the label
duo("fsd010", "packaged_food", "B", "courier", "വേറെ യൂണിറ്റ് ഉണ്ടാക്കുന്നു.\nലേബലിൽ ആരുടെ നമ്പർ?", [
 ("A","wide","അരവിന്ദേ, നമ്മുടെ ലേഹ്യം ഇനി വേറെ യൂണിറ്റിലാ ഉണ്ടാക്കുന്നത്. ലേബലിൽ അവരുടെ നമ്പർ മതിയോ?"),
 ("V","V","ജയേ, ബ്രാൻഡ് നമ്മുടേതല്ലേ? നമ്മുടെ പേരും വിലാസവും FSSAI നമ്പറും വേണം."),
 ("A","A","അപ്പോ ഉണ്ടാക്കുന്നവരുടേതോ?"),
 ("V","wide","അവർ വേറെ ആളായതുകൊണ്ട് അവരുടെ നമ്പറും. ജയേ, ലേബലിൽ രണ്ട് നമ്പർ.")],
 "ബ്രാൻഡ് നിങ്ങളുടേത്,\nനമ്പർ രണ്ടും", CTA_FOOD, theme="crm",
 cap_ml="നിങ്ങളുടെ ബ്രാൻഡ് വേറെ ഒരു യൂണിറ്റ് ഉണ്ടാക്കി തരുന്നുണ്ടോ? FSSAI (ഭക്ഷണ ബിസിനസിന് ലൈസൻസ് നൽകുന്ന ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ലേബൽ നിയമപ്രകാരം ബ്രാൻഡ് ഉടമയുടെ പേര്, മുഴുവൻ വിലാസം ('Marketed by'), FSSAI ലോഗോ, ലൈസൻസ് നമ്പർ വേണം. ഉണ്ടാക്കുന്നത് വേറെ ആളാണെങ്കിൽ അവരുടെ നമ്പറും. സ്റ്റോറുകളിലേക്ക് പോകാൻ ഒരുങ്ങുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="Is another unit making your brand's product? Under FSSAI's (India's food safety authority) labelling rules the label carries the brand owner's name and full address ('Marketed by'), the FSSAI logo and licence number, and the maker's or packer's number too when someone else makes it. Send this to a friend taking a brand into stores.",
 cap_mg="Ningalude brand vere oru unit undaakki tharunnundo? FSSAI (food business-inu licence nalkunna Food Safety Authority) label niyamaprakaaram brand udamayude peru, muzhuvan vilaasam ('Marketed by'), FSSAI logo, licence number venam. Undaakkunnathu vere aalaanenkil avarude number-um. Stores-ilekku pokaan orungunna oraalkku ithu ayakku.")

# crm (STORY_THEMES C11 kind: a delivery brand opens a second kitchen in another town): one licence per premises
duo("fsd011", "cloud_kitchen", "B", "metro", "രണ്ടാമത്തെ കിച്ചൺ.\nപഴയ നമ്പർ മതിയോ?", [
 ("A","wide","കിരണേ, കാക്കനാട്ടെ രണ്ടാമത്തെ കിച്ചണിനും ആദ്യത്തേതിന്റെ FSSAI നമ്പർ മതിയല്ലോ?"),
 ("V","V","അഞ്ജലീ, FSSAI ലൈസൻസ് ബ്രാൻഡിനല്ല, ഓരോ കെട്ടിടത്തിനുമാണ്. ഓരോ കിച്ചണിനും വേറെ വേണം."),
 ("A","A","ഒരേ ബ്രാൻഡ്, ഒരേ മെനു ആയാലും?"),
 ("V","wide","അതെ. ഓരോ അടുക്കളയ്ക്കും സ്വന്തം നമ്പർ.")],
 "ഒരു അടുക്കള,\nഒരു നമ്പർ", CTA_FSSAI, theme="crm",
 cap_ml="FSSAI (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ലൈസൻസ് കെട്ടിടം (premises) നോക്കിയാണ്. ഓരോ യൂണിറ്റിനും വേറെ ലൈസൻസോ രജിസ്ട്രേഷനോ വേണം, ക്ലൗഡ് കിച്ചണിനും. ബ്രാൻഡും മെനുവും ഒന്നായാലും രണ്ടാമത്തെ അടുക്കളയ്ക്ക് സ്വന്തം നമ്പർ. രണ്ടാമത്തെ കിച്ചൺ തുടങ്ങുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="An FSSAI (India's food safety authority) licence goes with the premises, not the brand. Each unit needs its own licence or registration, cloud kitchens included. Same brand, same menu, second kitchen: it still needs its own number. Send this to a friend opening a second kitchen.",
 cap_mg="FSSAI (Food Safety Authority) licence kettidam (premises) nokkiyaanu. Oro unit-inum vere licence-o registration-o venam, cloud kitchen-inum. Brand-um menu-vum onnaayaalum randaamathe adukkalaykku swantham number. Randaamathe kitchen thudangunna oraalkku ithu ayakku.")

# crm (STORY_THEMES C9: an ice cream brand questioned by an investor): allergens declared separately as "Contains"
duo("fsd012", "packaged_food", "B", "bank", "ഇൻവെസ്റ്റർ ലേബൽ തിരിച്ചു:\n\"അലർജി എവിടെ?\"", [
 ("A","wide","മനോജേ, ഇൻവെസ്റ്റർ നമ്മുടെ ഐസ്ക്രീം കപ്പ് തിരിച്ചുനോക്കി ചോദിച്ചു, അലർജി എവിടെ എന്ന്."),
 ("V","V","ശ്രുതീ, പാലും കശുവണ്ടിയും ചേരുവയിൽ ഉണ്ടല്ലോ. അത് മതിയാകില്ലേ?"),
 ("A","A","ഇല്ല. അലർജി ഉണ്ടാക്കുന്നവ 'കണ്ടെയിൻസ്' എന്ന് വേറെ എഴുതണം."),
 ("V","wide","ശ്രുതീ, ഒരു വരി ലേബലിൽ, ഒരു ജീവൻ സുരക്ഷിതം.")],
 "ഒരു വരി ലേബലിൽ,\nഒരു ജീവൻ സുരക്ഷിതം", CTA_FOOD, theme="crm",
 cap_ml="പായ്ക്ക് ചെയ്ത ഫുഡിൽ FSSAI (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ലേബൽ നിയമപ്രകാരം പാൽ, നട്സ് പോലെ അലർജി ഉണ്ടാക്കുന്നവ ചേരുവ ലിസ്റ്റിന് പുറമെ 'Contains' എന്ന് വേറെ എഴുതണം. ചേരുവകൾ കൂടുതൽ ഉള്ളതിൽ നിന്ന് കുറവിലേക്ക്. ഡെസേർട്ട് ബ്രാൻഡ് നടത്തുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="On pre-packaged food, FSSAI's (India's food safety authority) labelling rules want allergens like milk or nuts declared separately as 'Contains', on top of the ingredient list, which runs from the largest to the smallest by weight. Send this to a friend running a dessert brand.",
 cap_mg="Pack cheytha food-il FSSAI (Food Safety Authority) label niyamaprakaaram paal, nuts pole allergy undaakkunnava cheruva list-inu purame 'Contains' ennu vere ezhuthanam. Cheruvakal kooduthal ullathil ninnu kuravilekku. Dessert brand nadathunna oraalkku ithu ayakku.")

# crm: a pickle unit moves to a bigger building down the road (licence number stays; premises change on FoSCoS)
duo("fsd013", "packaged_food", "B", "balcony", "യൂണിറ്റ് പുതിയ കെട്ടിടത്തിൽ.\nലേബൽ മുഴുവൻ മാറ്റണോ?", [
 ("A","wide","വിവേകേ, യൂണിറ്റ് പുതിയ കെട്ടിടത്തിലേക്ക്. FSSAI നമ്പർ മാറിയാൽ ലേബൽ മുഴുവൻ കളയണം!"),
 ("V","V","അമ്മൂ, വിലാസം മാറിയാലും FSSAI നമ്പർ അതേപടി നിൽക്കും."),
 ("A","A","അപ്പോ ഒന്നും ചെയ്യണ്ടേ?"),
 ("V","wide","വേണം. പുതിയ വിലാസം FoSCoS-ൽ അപ്ഡേറ്റ് ചെയ്യണം, ലേബലിലെ വിലാസവും.")],
 "വിലാസം മാറും,\nനമ്പർ മാറില്ല", CTA_FSSAI, theme="crm",
 cap_ml="ഫുഡ് യൂണിറ്റ് പുതിയ കെട്ടിടത്തിലേക്ക് മാറുമ്പോൾ FSSAI (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ലൈസൻസ് / രജിസ്ട്രേഷൻ നമ്പർ അതേപടി നിലനിർത്താം. പുതിയ വിലാസം FoSCoS-ൽ (FSSAI-യുടെ ഓൺലൈൻ പോർട്ടൽ) മാറ്റണം, ലേബലിലെ വിലാസവും. യൂണിറ്റ് മാറ്റാൻ പ്ലാൻ ചെയ്യുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="Moving your food unit to a new building? You keep the same FSSAI (India's food safety authority) licence or registration number. Update the new address on FoSCoS (FSSAI's online portal) and on your label. Send this to a friend planning to shift their unit.",
 cap_mg="Food unit puthiya kettidathilekku maarumbol FSSAI (Food Safety Authority) licence / registration number atheppadi nilanirthaam. Puthiya vilaasam FoSCoS-il (FSSAI-yude online portal) maattanam, label-ile vilaasavum. Unit maattaan plan cheyyunna oraalkku ithu ayakku.")

# faq: a new product before it is on the licence (products must be endorsed first, via modification)
duo("fsd014", "packaged_food", "B", "rubber", "പുതിയ ചമ്മന്തിപ്പൊടി.\nലൈസൻസിൽ ചേർത്തോ?", [
 ("A","wide","തോമസേ, നാളെ മുതൽ ചമ്മന്തിപ്പൊടിയും ഉണ്ടാക്കാം. ലൈസൻസ് ഉണ്ടല്ലോ."),
 ("V","V","ജോയിച്ചാ, ലൈസൻസിൽ ഇപ്പോ അച്ചാർ മാത്രമല്ലേ? പുതിയ ഐറ്റം ആദ്യം അതിൽ ചേർക്കണം."),
 ("A","A","അതിന് എന്ത് ചെയ്യണം?"),
 ("V","wide","FoSCoS-ൽ മോഡിഫിക്കേഷൻ അപേക്ഷ. ചേർത്തിട്ട് മാത്രം ഉണ്ടാക്കൽ.")],
 "ആദ്യം ലൈസൻസിൽ,\nപിന്നെ അടുപ്പിൽ", CTA_FSSAI, theme="faq",
 cap_ml="FSSAI (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ലൈസൻസുള്ള യൂണിറ്റ് ഒരു പുതിയ പ്രോഡക്റ്റ് ഉണ്ടാക്കും മുമ്പ് അത് ലൈസൻസിൽ ചേർക്കണം. FoSCoS-ൽ (FSSAI-യുടെ ഓൺലൈൻ പോർട്ടൽ) മോഡിഫിക്കേഷൻ (ലൈസൻസ് തിരുത്തൽ) അപേക്ഷ വഴി. ഉണ്ടാക്കുന്ന അളവ് കൂട്ടുമ്പോഴും മോഡിഫിക്കേഷൻ. നിങ്ങളുടെ ലൈസൻസിൽ എത്ര പ്രോഡക്റ്റ് ഉണ്ട്?",
 cap_en="A licensed food unit may make a new product only after it is added (endorsed) on the FSSAI (India's food safety authority) licence, through a modification application on FoSCoS (FSSAI's online portal). A rise in production capacity also goes through modification. How many products are on your licence?",
 cap_mg="FSSAI (Food Safety Authority) licence-ulla unit oru puthiya product undaakkum mumpu athu licence-il cherkkanam. FoSCoS-il (FSSAI-yude online portal) modification (licence thiruthal) apeksha vazhi. Undaakkunna alavu koottumbozhum modification. Ningalude licence-il ethra product undu?")

# faq: "31 May: does everyone file the FSSAI annual return?" (Form D-1 is for licensed makers / importers)
duo("fsd015", "home_baker", "B", "classroom", "മെയ് 31: എല്ലാവരും\nറിട്ടേൺ ഫയൽ ചെയ്യണോ?", [
 ("A","wide","ആദർശേ, വീട്ടിലെ കേക്കിന് ബേസിക് രജിസ്ട്രേഷനാ. മെയ് 31-ന് FSSAI റിട്ടേൺ വേണോ?"),
 ("V","V","നിമ്മീ, ഇപ്പോൾ ആ റിട്ടേൺ ലൈസൻസുള്ള നിർമ്മാതാക്കൾക്കും ഇറക്കുമതിക്കാർക്കുമാണ്."),
 ("A","A","അപ്പോ ചെറിയ രജിസ്ട്രേഷനുള്ള എനിക്കോ?"),
 ("V","wide","ഇപ്പോൾ വേണ്ട. ലൈസൻസിലേക്ക് വളർന്നാൽ മെയ് 31 ഓർക്കണം.")],
 "റിട്ടേൺ ആർക്ക്?\nആദ്യം അത് അറിയുക", CTA_FSSAI, theme="faq",
 cap_ml="FSSAI (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) വാർഷിക റിട്ടേൺ (ഫോം D-1) ലൈസൻസുള്ള നിർമ്മാതാക്കൾ (റീപാക്ക് ചെയ്യുന്നവർ ഉൾപ്പെടെ), ഇറക്കുമതിക്കാർ എന്നിവർ കഴിഞ്ഞ സാമ്പത്തിക വർഷത്തേത് മെയ് 31-നകം FoSCoS-ൽ (FSSAI-യുടെ ഓൺലൈൻ പോർട്ടൽ) ഫയൽ ചെയ്യണം. ചെറിയ രജിസ്ട്രേഷൻ (petty) ഉള്ളവർക്കും കടകൾക്കും ഇപ്പോൾ ഇത് ബാധകമല്ല. ഹോം ബേക്കറായ ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="The FSSAI (India's food safety authority) annual return, Form D-1, is filed on FoSCoS (FSSAI's online portal) by 31 May for the previous financial year by licensed manufacturers (including repackers) and importers. Petty registration holders and retailers don't file it at present. Send this to a home baker friend.",
 cap_mg="FSSAI (Food Safety Authority) vaarshika return (Form D-1) licence-ulla nirmaathaakkal (repack cheyyunnavar ulppede), import cheyyunnavar ennivar kazhinja financial year-ilethu May 31-nakam FoSCoS-il (FSSAI-yude online portal) file cheyyanam. Cheriya registration (petty) ullavarkkum kadakalkkum ippol ithu baadhakamalla. Home baker aaya oraalkku ithu ayakku.")

# faq: a cafe whose state licence becomes a registration under the new limits: same number, nothing extra for migrating
duo("fsd016", "cafe_owner", "B", "ferry", "ലൈസൻസ് രജിസ്ട്രേഷനായി.\nനമ്പർ പോകുമോ?", [
 ("A","wide","ടോണീ, ടേൺഓവർ ഒന്നര കോടിക്ക് താഴെ. രജിസ്ട്രേഷനായാൽ മെനുവിലെ FSSAI നമ്പർ മാറുമോ?"),
 ("V","V","മീരേ, ഇല്ല. FoSCoS-ൽ സ്വയം ഡിക്ലയർ ചെയ്താൽ സിസ്റ്റം മാറ്റും. നമ്പർ അതുതന്നെ."),
 ("A","A","അടച്ച ലൈസൻസ് തുകയോ?"),
 ("V","wide","അത് രജിസ്ട്രേഷന്റെ വാർഷിക തുകയിൽ കുറയ്ക്കും. മാറ്റത്തിന് വേറെ ഒന്നും അടയ്ക്കേണ്ട.")],
 "കാറ്റഗറി മാറും,\nനമ്പർ അതുതന്നെ", CTA_FSSAI, theme="faq",
 cap_ml="2026 ഏപ്രിൽ മുതൽ 1.5 കോടി വരെ ടേൺഓവറിന് FSSAI (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ബേസിക് രജിസ്ട്രേഷൻ. പഴയ ബിസിനസുകൾ FoSCoS-ൽ (FSSAI-യുടെ ഓൺലൈൻ പോർട്ടൽ) സ്വയം ഡിക്ലയർ ചെയ്താൽ സിസ്റ്റം തന്നെ മാറ്റും; നമ്പർ മാറില്ല, മാറ്റത്തിന് വേറെ തുകയില്ല. സ്റ്റേറ്റ് ലൈസൻസിന് അടച്ചത് രജിസ്ട്രേഷന്റെ വാർഷിക തുകയിൽ കുറയ്ക്കും. ആദ്യം FoSCoS-ൽ കാറ്റഗറി നോക്കൂ. കഫേ നടത്തുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="Since April 2026, turnover up to 1.5 crore means basic FSSAI (India's food safety authority) registration. Existing businesses move by self-declaration on FoSCoS (FSSAI's online portal); the system does it, the number stays the same, and the move costs nothing extra. What was paid for a state licence is adjusted against the registration's yearly amount. Check your category first. Send this to a friend who runs a cafe.",
 cap_mg="2026 April muthal 1.5 crore vare turnover-inu FSSAI (Food Safety Authority) basic registration. Pazhaya business-ukal FoSCoS-il (FSSAI-yude online portal) swayam declare cheythaal system thanne maattum; number maarilla, maattathinu vere thukayilla. State licence-inu adachathu registration-inte vaarshika thukayil kuraykkum. Aadyam FoSCoS-il category nokku. Cafe nadathunna oraalkku ithu ayakku.")

# new: a street cart owner registered under the Street Vendors Act (deemed FSSAI registration; hygiene rules still apply)
duo("fsd017", "cafe_owner", "B", "park", "വെൻഡിംഗ് കാർഡുണ്ട്.\nFSSAI വേറെ വേണോ?", [
 ("A","wide","അനന്തൂ, ഉന്തുവണ്ടിക്ക് വഴിയോര കച്ചവട നിയമത്തിൽ രജിസ്ട്രേഷനുണ്ട്. FSSAI വേറെ വേണോ?"),
 ("V","V","ഗായത്രീ, ആ നിയമത്തിൽ രജിസ്റ്റർ ചെയ്തവരെ FSSAI-ലും രജിസ്റ്റർ ചെയ്തതായി കണക്കാക്കും."),
 ("A","A","അപ്പോ ഇനി ഒന്നും നോക്കണ്ട!"),
 ("V","wide","വൃത്തിയുടെ നിയമങ്ങൾ അതേപടി. കാർഡ് പേപ്പറിൽ, വൃത്തി പാത്രത്തിൽ.")],
 "കാർഡ് പേപ്പറിൽ,\nവൃത്തി പാത്രത്തിൽ", CTA_FOOD, theme="new",
 cap_ml="2014-ലെ സ്ട്രീറ്റ് വെൻഡേഴ്സ് നിയമപ്രകാരം രജിസ്റ്റർ ചെയ്ത വഴിയോര കച്ചവടക്കാർ, ഉന്തുവണ്ടികൾ, ഫുഡ് ട്രക്കുകൾ എന്നിവരെ FSSAI (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) നിയമത്തിൽ രജിസ്റ്റർ ചെയ്തതായി കണക്കാക്കും, രണ്ടാമത് രജിസ്ട്രേഷൻ വേണ്ട. പക്ഷേ ഷെഡ്യൂൾ 4-ലെ വൃത്തി നിയമങ്ങൾ പാലിക്കണം. ആ രജിസ്ട്രേഷൻ ഇല്ലാത്തവർക്ക് ഇത് ബാധകമല്ല. തട്ടുകട നടത്തുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="Street food vendors, carts and food trucks registered under the Street Vendors Act, 2014 are deemed registered under FSSAI's (India's food safety authority) law: no second registration. They must still follow the hygiene rules in Schedule 4. Without that vendor registration, this doesn't apply. Send this to a friend who runs a street stall.",
 cap_mg="2014-le Street Vendors niyamaprakaaram register cheytha vazhiyora kachavadakkaar, unthuvandikal, food truck-ukal ennivare FSSAI (Food Safety Authority) niyamathil register cheythathaayi kanakkaakkum, randaamathu registration venda. Pakshe Schedule 4-ile vrithi niyamangal paalikkanam. Aa registration illaathavarkku ithu baadhakamalla. Thattukada nadathunna oraalkku ithu ayakku.")

# faq: selling halwa on your own website (e-commerce category; label details shown before sale)
duo("fsd018", "packaged_food", "B", "salon", "സ്വന്തം വെബ്സൈറ്റിൽ ഹൽവ.\nFSSAI മാറ്റം വേണോ?", [
 ("A","wide","വിനീതേ, ഹൽവ ഇനി നമ്മുടെ വെബ്സൈറ്റിലും വിൽക്കും. കടയുടെ FSSAI മതിയല്ലോ?"),
 ("V","V","സോണിയാ, സ്വന്തം സൈറ്റിൽ വിൽക്കുന്നവർക്ക് FSSAI-ൽ ഇ-കൊമേഴ്സ് കാറ്റഗറിയും വേണം."),
 ("A","A","പിന്നെ സൈറ്റിൽ എന്തെങ്കിലും?"),
 ("V","wide","വാങ്ങും മുമ്പ് ലേബലിലെ വിവരങ്ങൾ സൈറ്റിൽ കാണിക്കണം. സോണിയാ, ചേരുവയും നമ്പറും സ്ക്രീനിൽ.")],
 "കടയിലെ ലേബൽ\nസ്ക്രീനിലും", CTA_FOOD, theme="faq",
 cap_ml="സ്വന്തം വെബ്സൈറ്റിലോ ആപ്പിലോ ഫുഡ് വിൽക്കുന്നവർക്ക് FSSAI-ൽ (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ഇ-കൊമേഴ്സ് കാറ്റഗറിയും വേണം. വാങ്ങും മുമ്പ് ലേബലിലെ നിർബന്ധ വിവരങ്ങൾ സൈറ്റിൽ കാണിക്കണം (ബാച്ച് നമ്പറും തീയതികളും ഒഴികെ). FoSCoS-ൽ (FSSAI-യുടെ ഓൺലൈൻ പോർട്ടൽ) കാറ്റഗറി നോക്കൂ. ഓൺലൈനിൽ ഫുഡ് വിൽക്കാൻ തുടങ്ങുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="Selling food on your own website or app? FSSAI (India's food safety authority) says sellers on their own online platform also need the e-commerce category. The mandatory label details must be shown to the buyer before the sale (except batch number and dates). Check your categories on FoSCoS (FSSAI's online portal). Send this to a friend starting to sell food online.",
 cap_mg="Swantham website-ilo app-ilo food vilkkunnavarkku FSSAI-il (Food Safety Authority) e-commerce category-um venam. Vaangum mumpu label-ile nirbandha vivarangal site-il kaanikkanam (batch number-um theeyathikalum ozhike). FoSCoS-il (FSSAI-yude online portal) category nokku. Online-il food vilkkaan thudangunna oraalkku ithu ayakku.")

# new: a hill-station cafe sees a smiley certificate at the next cafe (FSSAI Hygiene Rating)
duo("fsd019", "cafe_owner", "B", "munnar", "അടുത്ത കഫേയിൽ\nഅഞ്ച് സ്മൈലി. എന്താ അത്?", [
 ("A","wide","ബേസിലേ, അപ്പുറത്തെ കഫേയുടെ ചുമരിൽ അഞ്ച് സ്മൈലിയുള്ള FSSAI സർട്ടിഫിക്കറ്റ്. അതെന്താ?"),
 ("V","V","സെലിനേ, അത് ഹൈജീൻ റേറ്റിംഗ്. FSSAI അംഗീകരിച്ച ഏജൻസി വന്ന് അടുക്കള ഓഡിറ്റ് ചെയ്യും."),
 ("A","A","നമുക്കും കിട്ടുമോ?"),
 ("V","wide","ലൈസൻസോ രജിസ്ട്രേഷനോ, പിന്നെ വൃത്തി. ഒന്ന് മുതൽ അഞ്ച് സ്മൈലി, രണ്ട് വർഷത്തേക്ക്.")],
 "സ്മൈലി ചുമരിൽ,\nവൃത്തി അടുക്കളയിൽ", CTA_FSSAI, theme="new",
 cap_ml="FSSAI-യുടെ (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ഹൈജീൻ റേറ്റിംഗ്: ഹോട്ടൽ, റെസ്റ്റോറന്റ്, കഫേ, ബേക്കറി, മധുരക്കട, ഇറച്ചിക്കട എന്നിവയ്ക്ക്. FSSAI ലൈസൻസ് / രജിസ്ട്രേഷനും ഷെഡ്യൂൾ 4 വൃത്തി നിയമങ്ങളും വേണം. FSSAI അംഗീകരിച്ച ഓഡിറ്റ് ഏജൻസി കട പരിശോധിച്ച് 1 മുതൽ 5 വരെ സ്മൈലി നൽകും, രണ്ട് വർഷം സാധുത. 3-5 കിട്ടിയാൽ കസ്റ്റമർ കാണുന്നിടത്ത് വെക്കാം. റേറ്റിംഗ് ആരും ഉറപ്പ് നൽകില്ല. കഫേ നടത്തുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="FSSAI's (India's food safety authority) Hygiene Rating is for hotels, restaurants, cafes, bakeries, sweet shops and meat shops that hold an FSSAI licence or registration and follow the Schedule 4 hygiene rules. An FSSAI-recognised audit agency inspects and gives 1 to 5 smileys, valid for two years; ratings of 3 to 5 are displayed for customers. Nobody can promise a rating. Send this to a friend who runs a cafe.",
 cap_mg="FSSAI-yude (Food Safety Authority) Hygiene Rating: hotel, restaurant, cafe, bakery, madhurakkada, irachikkada ennivaykku. FSSAI licence / registration-um Schedule 4 vrithi niyamangalum venam. FSSAI angeekaricha audit agency kada parishodhichu 1 muthal 5 vare smiley nalkum, randu varsham saadhutha. 3-5 kittiyaal customer kaanunnidathu vekkaam. Rating aarum urappu nalkilla. Cafe nadathunna oraalkku ithu ayakku.")

# Script bank, batch 20 (1 Dec, 04:17 run). "What is X?" explainers for company-registration words (plain-words rule):
# private limited company, OPC, LLP, MCA, ROC, INC-20A, registered office, paid-up capital, resident director, first auditor,
# restricted words in a name, why only a company takes equity. Same fact list and no-price rule as batch01.
import importlib.util, os
_b1 = importlib.util.spec_from_file_location("b1", os.path.join(os.path.dirname(__file__), "batch01.py")); _m = importlib.util.module_from_spec(_b1); _b1.loader.exec_module(_m)
CTA_START, CTA_NAME, CTA_AFTER, CTA_DOCS = _m.CTA_START, _m.CTA_NAME, _m.CTA_AFTER, _m.CTA_DOCS

S = []
def duo(id, segment, bucket, scene, hook, lines, end, cta, names=None, sound=None, **kw):
    d = dict(id=id, kind="duo3d", scene=scene, names=names, segment=segment, bucket=bucket, hook=hook, lines=lines, end=end, cta=cta, **kw)
    if sound: d["sound"] = sound
    S.append(d)

duo("d2201", "freelancer", "A", "teashop", "\"പ്രൈവറ്റ്\nലിമിറ്റഡ്? ലിമിറ്റഡ്\nആയിട്ട് എന്ത് കാര്യം?\"", [
 ("A","wide","വിഷ്ണൂ, എല്ലാരും പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി എന്ന് പറയുന്നു. ലിമിറ്റഡ് എന്നാൽ എന്താ?"),
 ("V","V","അനൂ, കമ്പനി നിന്നിൽ നിന്ന് വേറിട്ട ഒരു ആളാണ് നിയമത്തിന്. കമ്പനിയുടെ കടം കമ്പനിയുടേത്."),
 ("A","A","പ്രൈവറ്റ് എന്നോ?"),
 ("V","V","ഷെയർ പൊതുജനത്തിന് വിൽക്കില്ല. കുറഞ്ഞത് 2 ഡയറക്ടർ, 2 ഷെയർഹോൾഡർ. ഇൻവെസ്റ്ററിന് ഷെയർ കൊടുക്കാനും ഇത് തന്നെ വേണം."),
 ("A","wide","അപ്പോ പേരിലെ രണ്ട് വാക്കിലും ഓരോ അർത്ഥം."),
 ("V","wide","നീ വേറെ, കമ്പനി വേറെ.")],
 "നീ വേറെ,\nകമ്പനി വേറെ", CTA_START, theme="faq",
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി എന്നാൽ ഉടമകളിൽ നിന്ന് വേറിട്ട നിയമപരമായ സ്ഥാപനം; ഷെയർ പൊതുജനത്തിന് വിൽക്കില്ല. കുറഞ്ഞത് 2 ഡയറക്ടറും 2 ഷെയർഹോൾഡറും വേണം; ഇക്വിറ്റി ഇൻവെസ്റ്റ്മെന്റ് എടുക്കാൻ കഴിയുന്നത് ഇതിന് മാത്രം. ഈ അർത്ഥം അറിയാമായിരുന്നോ?",
 cap_en="A private limited company is a legal entity separate from its owners, and its shares are not sold to the public. It needs at least 2 directors and 2 shareholders, and it is the only structure that can take equity investment. Did you know?",
 cap_mg="Private limited company ennaal udamakalil ninnu veritta niyamaparamaaya sthaapanam; share pothujanathinu vilkkilla. Kuranjathu 2 director-um 2 shareholder-um venam; equity investment edukkaan ithinu maathram. Ee artham ariyaamaayirunno?")

duo("d2202", "solo", "B", "home", "\"ഒറ്റയ്ക്കാണ്.\nകമ്പനിക്ക് 2 പേർ\nവേണ്ടേ?\"", [
 ("A","wide","അരുണേ, ഹോം ബേക്കിംഗ് ഞാൻ ഒറ്റയ്ക്കാണ്. കമ്പനിക്ക് രണ്ട് പേര് വേണമെന്ന് കേട്ടു."),
 ("V","V","സ്നേഹേ, പ്രൈവറ്റ് ലിമിറ്റഡിന് വേണം. പക്ഷേ ഒറ്റയ്ക്കുള്ളവർക്ക് ഒപിസി ഉണ്ട്."),
 ("A","A","ഒപിസി എന്നാൽ?"),
 ("V","V","വൺ പേഴ്സൺ കമ്പനി. ഒരാൾ മാത്രം ഉടമയായ കമ്പനി. കമ്പനിയുടെ വേറിട്ട നിലനിൽപ്പ് അതിനും ഉണ്ട്."),
 ("A","wide","അപ്പോ കൂട്ടിന് ആളെ തപ്പേണ്ട."),
 ("V","wide","ഒറ്റയ്ക്കും കമ്പനി തുടങ്ങാം.")],
 "ഒറ്റയ്ക്കും\nകമ്പനി തുടങ്ങാം", CTA_START, theme="faq",
 cap_ml="ഒപിസി (വൺ പേഴ്സൺ കമ്പനി) എന്നാൽ ഒരാൾ മാത്രം ഉടമയായ കമ്പനി. ഒറ്റയ്ക്ക് ബിസിനസ് നടത്തുന്നവർക്ക് കമ്പനി തുടങ്ങാൻ കൂട്ടുകാരനെ തപ്പേണ്ട. ഒറ്റയ്ക്ക് ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="An OPC (One Person Company) is a company with a single owner. A solo founder doesn't need to find a partner to form a company. Send this to a friend running a business alone.",
 cap_mg="OPC (One Person Company) ennaal oraal maathram udamayaaya company. Ottaykku business nadathunnavarkku company thudangaan koottukaarane thappenda. Ottaykku business cheyyunna koottukaaranu ayakkoo.")

duo("d2203", "cofounders", "A", "canteen", "\"എൽഎൽപി എടുത്തു.\nഇനി ഇൻവെസ്റ്റർക്ക്\nഷെയർ കൊടുക്കാം\"", [
 ("A","wide","അമലേ, ഞങ്ങൾ മൂന്ന് പേർ എൽഎൽപി തുടങ്ങി. ഇൻവെസ്റ്റർ വന്നാൽ ഷെയർ കൊടുക്കാം."),
 ("V","V","ആതിരേ, എൽഎൽപി എന്നാൽ ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ്. പാർട്ണർമാരുടെ ബാധ്യത പരിമിതമായ പങ്കാളിത്തം."),
 ("A","A","അപ്പോ ഷെയറോ?"),
 ("V","V","എൽഎൽപിക്ക് ഷെയർ ഇല്ല, പാർട്ണർഷിപ്പ് മാത്രം. ഇക്വിറ്റി ഇൻവെസ്റ്റ്മെന്റ് എടുക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് വേണം."),
 ("A","wide","അപ്പോ ഇൻവെസ്റ്ററിനെ തേടും മുമ്പ് ഘടന നോക്കണം."),
 ("V","wide","ഷെയർ വേണേൽ കമ്പനി വേണം.")],
 "ഷെയർ വേണേൽ\nകമ്പനി വേണം", CTA_START, theme="faq",
 cap_ml="എൽഎൽപി (ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ്) എന്നാൽ പാർട്ണർമാരുടെ ബാധ്യത പരിമിതമായ പങ്കാളിത്ത സ്ഥാപനം. എൽഎൽപിക്ക് ഷെയർ ഇല്ല; ഇക്വിറ്റി ഇൻവെസ്റ്റ്മെന്റ് എടുക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം. ഇൻവെസ്റ്റർ പ്ലാൻ ഉണ്ടോ?",
 cap_en="An LLP (limited liability partnership) is a partnership where the partners' liability is limited. An LLP has no shares; to take equity investment you need a private limited company. Planning to bring in investors?",
 cap_mg="LLP (limited liability partnership) ennaal partner-maarude baadhyatha parimithamaaya pankaalitha sthaapanam. LLP-kku share illa; equity investment edukkaan private limited company venam. Investor plan undo?")

duo("d2204", "salaried", "B", "bank", "\"എംസിഎ സൈറ്റിൽ\nനോക്കാൻ പറഞ്ഞു.\nഅതെന്ത് സൈറ്റ്?\"", [
 ("A","wide","മനോജേ, പുതിയ ക്ലയന്റ് കമ്പനി ശരിക്കും ഉള്ളതാണോ എന്ന് എംസിഎ സൈറ്റിൽ നോക്കാൻ പറഞ്ഞു. അതെന്താ?"),
 ("V","V","ശ്രുതീ, എംസിഎ എന്നാൽ മിനിസ്ട്രി ഓഫ് കോർപ്പറേറ്റ് അഫയേഴ്സ്. കമ്പനികളെ രജിസ്റ്റർ ചെയ്യുന്ന കേന്ദ്ര മന്ത്രാലയം."),
 ("A","A","അവിടെ എന്ത് കാണാം?"),
 ("V","V","കമ്പനിയുടെ പേര്, രജിസ്റ്റർ ചെയ്ത തീയതി, ഡയറക്ടർമാർ. നമ്മുടെ കമ്പനി തുടങ്ങുന്നതും അവിടെയാണ്."),
 ("A","wide","അപ്പോ കമ്പനികളുടെ ആധാർ ഓഫീസ് പോലെ."),
 ("V","wide","കമ്പനി ഉണ്ടോ എന്ന് എംസിഎ പറയും.")],
 "കമ്പനി ഉണ്ടോ എന്ന്\nഎംസിഎ പറയും", CTA_START, theme="new",
 cap_ml="എംസിഎ (മിനിസ്ട്രി ഓഫ് കോർപ്പറേറ്റ് അഫയേഴ്സ്) എന്നാൽ കമ്പനികളെ രജിസ്റ്റർ ചെയ്യുകയും നിയന്ത്രിക്കുകയും ചെയ്യുന്ന കേന്ദ്ര മന്ത്രാലയം. ഒരു കമ്പനിയുടെ പേരും ഡയറക്ടർമാരും അവരുടെ സൈറ്റിൽ നോക്കാം. ഇത് നോക്കിയിട്ടുണ്ടോ?",
 cap_en="MCA (Ministry of Corporate Affairs) is the central ministry that registers and regulates companies. You can look up a company's name and directors on its site. Have you checked one?",
 cap_mg="MCA (Ministry of Corporate Affairs) ennaal company-kale register cheyyukayum niyanthrikkukayum cheyyunna kendra manthraalayam. Oru company-yude perum director-maarum avarude site-il nokkaam. Ithu nokkiyittundo?")

duo("d2205", "proprietor", "A", "shop", "\"ആർഒസി നോട്ടീസ്\nഅയക്കും എന്ന്.\nആർഒസി ആരാ?\"", [
 ("A","wide","സുരേഷേ, കമ്പനി തുടങ്ങിയാൽ എല്ലാ വർഷവും ആർഒസിയിൽ ഫയൽ ചെയ്യണം എന്ന്. ആർഒസി ആരാ?"),
 ("V","V","ബിനൂ, ആർഒസി എന്നാൽ രജിസ്ട്രാർ ഓഫ് കമ്പനീസ്. എംസിഎയുടെ കീഴിൽ കമ്പനികളുടെ ഫയലിംഗ് സ്വീകരിക്കുന്ന ഓഫീസ്."),
 ("A","A","വരുമാനം ഇല്ലെങ്കിലോ?"),
 ("V","V","എന്നാലും ആനുവൽ ഫയലിംഗ് വേണം. വൈകിയാൽ ഓരോ ഫോമിനും ദിവസം 100 രൂപ ലേറ്റ് ഫീ."),
 ("A","wide","അപ്പോ കട അടച്ചിട്ടാലും ആർഒസിയുടെ കലണ്ടർ ഓടും."),
 ("V","wide","വരുമാനം പൂജ്യം, ഫയലിംഗ് നിർബന്ധം.")],
 "വരുമാനം പൂജ്യം,\nഫയലിംഗ് നിർബന്ധം", CTA_AFTER, theme="faq",
 cap_ml="ആർഒസി (രജിസ്ട്രാർ ഓഫ് കമ്പനീസ്) എന്നാൽ കമ്പനികൾ ഫോമുകളും റിട്ടേണുകളും ഫയൽ ചെയ്യുന്ന എംസിഎ ഓഫീസ്. വരുമാനം ഇല്ലെങ്കിലും ആനുവൽ ഫയലിംഗ് നിർബന്ധം; വൈകിയാൽ ഓരോ ഫോമിനും ദിവസം 100 രൂപ ലേറ്റ് ഫീ. നിങ്ങളുടെ ഫയലിംഗ് കൃത്യമാണോ?",
 cap_en="ROC (Registrar of Companies) is the MCA office where companies file their forms and returns. Annual filing is compulsory even with zero revenue; a late fee of Rs 100 a day per form applies. Are your filings on time?",
 cap_mg="ROC (Registrar of Companies) ennaal company-kal form-ukalum return-ukalum file cheyyunna MCA office. Varumaanam illenkilum annual filing nirbandham; vaikiyaal oro form-inum divasam 100 roopa late fee. Ningalude filing krithyamaano?")

duo("d2206", "solo", "B", "beach", "\"കമ്പനി കിട്ടി.\nഇനി 180 ദിവസം\nസമാധാനം\"", [
 ("A","wide","നിഖിലേ, സർഫ് ബോർഡ് വാടക കമ്പനി രജിസ്റ്റർ ആയി. ഇനി കുറേ മാസം ഒന്നും ചെയ്യേണ്ട."),
 ("V","V","ദിവ്യേ, 180 ദിവസത്തിനുള്ളിൽ ഐഎൻസി-20എ ഫയൽ ചെയ്യണം. ബിസിനസ് തുടങ്ങി എന്ന പ്രഖ്യാപനം."),
 ("A","A","അതിൽ എന്താ കാണിക്കേണ്ടത്?"),
 ("V","V","ഷെയർഹോൾഡർമാർ പറഞ്ഞ പണം കമ്പനിയുടെ ബാങ്ക് അക്കൗണ്ടിൽ വന്നു എന്ന്. വൈകിയാൽ കമ്പനിക്ക് 50,000 രൂപ പിഴ."),
 ("A","wide","അപ്പോ ആദ്യം അക്കൗണ്ടിൽ പണം, പിന്നെ ഫോം."),
 ("V","wide","180 ദിവസം അവധിയല്ല, കൗണ്ട്ഡൗൺ.")],
 "180 ദിവസം അവധിയല്ല,\nകൗണ്ട്ഡൗൺ", CTA_AFTER, theme="faq",
 cap_ml="ഐഎൻസി-20എ എന്നാൽ കമ്പനി ബിസിനസ് തുടങ്ങി എന്ന് ആർഒസിയെ അറിയിക്കുന്ന ഫോം; രജിസ്ട്രേഷന് ശേഷം 180 ദിവസത്തിനുള്ളിൽ. ഷെയർ പണം കമ്പനിയുടെ ബാങ്ക് അക്കൗണ്ടിൽ വന്നതിന്റെ തെളിവ് വേണം; വൈകിയാൽ കമ്പനിക്ക് 50,000 രൂപ പിഴ. പുതിയ കമ്പനിക്കാരന് അയക്കൂ.",
 cap_en="INC-20A is the form telling the ROC that the company has commenced business, due within 180 days of incorporation, with proof that share money reached the company's bank account. Filing late costs the company a Rs 50,000 penalty. Send this to a new company owner.",
 cap_mg="INC-20A ennaal company business thudangi ennu ROC-ye ariyikkunna form; registration-nu shesham 180 divasathinullil. Share panam company-yude bank account-il vannathinte thelivu venam; vaikiyaal company-kku 50,000 roopa pizha. Puthiya company-kkaaranu ayakkoo.")

duo("d2207", "freelancer", "A", "autostand", "\"ഓഫീസ് ഇല്ല.\nഅപ്പോ കമ്പനി\nതുടങ്ങാൻ പറ്റില്ല\"", [
 ("A","wide","ഷാജീ, വീഡിയോ എഡിറ്റിംഗ് മുഴുവൻ വീട്ടിൽ ഇരുന്ന്. ഓഫീസ് ഇല്ലാതെ കമ്പനി പറ്റില്ലല്ലോ."),
 ("V","V","സജീ, കമ്പനിക്ക് വേണ്ടത് രജിസ്റ്റേർഡ് ഓഫീസ്. സർക്കാർ കത്തുകൾ വരുന്ന ഔദ്യോഗിക വിലാസം."),
 ("A","A","അത് വീടായാലോ?"),
 ("V","V","പറ്റും. വീട്ടുടമയുടെ എൻഒസി, അതായത് എതിർപ്പില്ല എന്ന കത്ത്, പിന്നെ പുതിയ കറന്റ് ബിൽ."),
 ("A","wide","അപ്പോ വാടക ഓഫീസ് എടുക്കാൻ കാത്തിരിക്കേണ്ട."),
 ("V","wide","വീടിന്റെ വിലാസം, കമ്പനിയുടെ വിലാസം.")],
 "വീടിന്റെ വിലാസം,\nകമ്പനിയുടെ വിലാസം", CTA_DOCS, theme="faq",
 cap_ml="രജിസ്റ്റേർഡ് ഓഫീസ് എന്നാൽ കമ്പനിക്ക് സർക്കാർ കത്തുകൾ വരുന്ന ഔദ്യോഗിക വിലാസം. വീടും ആകാം: ഉടമയുടെ എൻഒസി (എതിർപ്പില്ലാ കത്ത്), പുതിയ യൂട്ടിലിറ്റി ബിൽ. വീട്ടിൽ ഇരുന്ന് ജോലി ചെയ്യുന്ന കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="A registered office is the official address where the company receives government letters. It can be your home, with the owner's NOC (no-objection letter) and a recent utility bill. Send this to a friend who works from home.",
 cap_mg="Registered office ennaal company-kku sarkkar kathukal varunna official vilaasam. Veedum aakaam: udamayude NOC, puthiya utility bill. Veettil irunnu joli cheyyunna koottukaaranu ayakkoo.")

duo("d2208", "salaried", "B", "weddinghall", "\"പെയ്ഡ്-അപ്പ്\nക്യാപിറ്റൽ ലക്ഷങ്ങൾ\nവേണമെന്ന് കേട്ടു\"", [
 ("A","wide","ശരത്തേ, കമ്പനിക്ക് പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ ലക്ഷങ്ങൾ വേണമെന്ന്. കല്യാണ ഫോട്ടോഗ്രാഫി കമ്പനി ഇനി മോഹം മാത്രം."),
 ("V","V","കാവ്യേ, പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ എന്നാൽ ഷെയർഹോൾഡർമാർ ശരിക്കും കമ്പനിയിൽ ഇടുന്ന പണം."),
 ("A","A","അതിന് മിനിമം എത്രയാ?"),
 ("V","V","പ്രൈവറ്റ് ലിമിറ്റഡിന് മിനിമം പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ ഇല്ല. ബിസിനസിന് വേണ്ടത്ര തീരുമാനിക്കാം."),
 ("A","wide","അപ്പോ ലക്ഷങ്ങൾ എന്നത് പഴയ കഥ."),
 ("V","wide","മിനിമം ഇല്ല, ആവശ്യത്തിന് മതി.")],
 "മിനിമം ഇല്ല,\nആവശ്യത്തിന് മതി", CTA_START, theme="faq",
 cap_ml="പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ എന്നാൽ ഷെയർഹോൾഡർമാർ ശരിക്കും കമ്പനിയിൽ ഇടുന്ന പണം. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മിനിമം പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ ഇല്ല. ലക്ഷങ്ങൾ വേണമെന്ന് കരുതിയിരുന്നോ?",
 cap_en="Paid-up capital is the money shareholders actually put into the company. A private limited company has no minimum paid-up capital. Did you think you needed lakhs?",
 cap_mg="Paid-up capital ennaal shareholder-maar sherikkum company-yil idunna panam. Private limited company-kku minimum paid-up capital illa. Lakshangal venamennu karuthiyirunno?")

duo("d2209", "nri", "A", "gulf", "\"രണ്ടുപേരും\nദുബായിൽ. നാട്ടിൽ\nകമ്പനി പറ്റുമോ?\"", [
 ("A","wide","ഫൈസലേ, നമ്മൾ രണ്ടും ദുബായിൽ. നാട്ടിൽ ട്രാവൽ കമ്പനി തുടങ്ങാം, നമ്മൾ തന്നെ ഡയറക്ടർമാർ."),
 ("V","V","ഷിജൂ, എൻആർഐകൾക്ക് ഡയറക്ടറും ഷെയർഹോൾഡറും ആകാം. പക്ഷേ ഒരു ഡയറക്ടർ റെസിഡന്റ് ആയിരിക്കണം."),
 ("A","A","റെസിഡന്റ് ഡയറക്ടർ എന്നാൽ?"),
 ("V","V","ഇന്ത്യയിൽ താമസിക്കുന്ന ഒരു ഡയറക്ടർ. നാട്ടിലുള്ള വിശ്വസ്തനായ ഒരാളെ ചേർക്കണം."),
 ("A","wide","അപ്പോ നാട്ടിലെ അനിയനെ ഒന്ന് വിളിക്കാം."),
 ("V","wide","ഗൾഫിൽ ഇരുന്നും കമ്പനി, നാട്ടിൽ ഒരു ഡയറക്ടർ.")],
 "ഗൾഫിൽ ഇരുന്നും കമ്പനി,\nനാട്ടിൽ ഒരു ഡയറക്ടർ", CTA_START, theme="faq",
 cap_ml="റെസിഡന്റ് ഡയറക്ടർ എന്നാൽ ഇന്ത്യയിൽ താമസിക്കുന്ന ഡയറക്ടർ. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് കുറഞ്ഞത് ഒരാൾ വേണം. എൻആർഐകൾക്ക് ഡയറക്ടറും ഷെയർഹോൾഡറും ആകാം. ഗൾഫിലെ കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="A resident director is a director who lives in India. A private limited company needs at least one. NRIs can be directors and shareholders. Send this to a friend in the Gulf.",
 cap_mg="Resident director ennaal India-yil thaamasikkunna director. Private limited company-kku kuranjathu oraal venam. NRI-kalkku director-um shareholder-um aakaam. Gulf-ile koottukaaranu ayakkoo.")

duo("d2210", "cofounders", "B", "salon", "\"ഓഡിറ്റർ? ആദ്യ\nവർഷം കഴിഞ്ഞ്\nനോക്കാം\"", [
 ("A","wide","വിനീതേ, സലൂൺ കമ്പനി രജിസ്റ്റർ ആയി. ഓഡിറ്ററെ ഒക്കെ ആദ്യ വർഷം കഴിഞ്ഞ് നോക്കാം."),
 ("V","V","സോണിയേ, ആദ്യ ഓഡിറ്ററെ 30 ദിവസത്തിനുള്ളിൽ നിയമിക്കണം."),
 ("A","A","ഓഡിറ്റർ എന്നാൽ നമ്മുടെ കണക്കെഴുത്തുകാരനല്ലേ?"),
 ("V","V","അല്ല. കമ്പനിയുടെ കണക്ക് സ്വതന്ത്രമായി പരിശോധിക്കുന്ന ചാർട്ടേഡ് അക്കൗണ്ടന്റ്. പുറത്തുള്ള ഒരാൾ."),
 ("A","wide","അപ്പോ ആദ്യ മാസം തന്നെ ഒരു സിഎയെ കണ്ടുപിടിക്കണം."),
 ("V","wide","ആദ്യ 30 ദിവസം, ആദ്യ ഓഡിറ്റർ.")],
 "ആദ്യ 30 ദിവസം,\nആദ്യ ഓഡിറ്റർ", CTA_AFTER, theme="faq",
 cap_ml="ആദ്യ ഓഡിറ്റർ എന്നാൽ കമ്പനിയുടെ കണക്ക് സ്വതന്ത്രമായി പരിശോധിക്കുന്ന ചാർട്ടേഡ് അക്കൗണ്ടന്റ്; കമ്പനി രജിസ്റ്റർ ആയി 30 ദിവസത്തിനുള്ളിൽ നിയമിക്കണം. നിങ്ങളുടെ കമ്പനിക്ക് ഓഡിറ്റർ ആയോ?",
 cap_en="The first auditor is a chartered accountant who independently checks the company's accounts, and must be appointed within 30 days of incorporation. Has your company appointed one?",
 cap_mg="Aadya auditor ennaal company-yude kanakku swathanthramaayi parishodhikkunna chartered accountant; company register aayi 30 divasathinullil niyamikkanam. Ningalude company-kku auditor aayo?")

duo("d2211", "proprietor", "A", "mobileshop", "\"പേരിൽ 'ബാങ്ക്'\nഇട്ടാൽ ഗമ\nകൂടില്ലേ?\"", [
 ("A","wide","ഫഹദേ, ഫോൺ റിപ്പയർ കമ്പനിക്ക് 'മൊബൈൽ ബാങ്ക്' എന്ന് പേരിടാം. ഗമയുണ്ട്."),
 ("V","V","ഹന്നേ, ബാങ്ക്, ഇൻഷുറൻസ് പോലുള്ള വാക്കുകൾ നിയന്ത്രിത വാക്കുകളാണ്. അനുമതി ഇല്ലാതെ പേരിൽ പറ്റില്ല."),
 ("A","A","നിയന്ത്രിത വാക്ക് എന്നാൽ?"),
 ("V","V","ആ ബിസിനസ് ചെയ്യാൻ പ്രത്യേക ലൈസൻസ് വേണ്ട വാക്കുകൾ. അവ ഇട്ടാൽ പേര് റിജക്ട് ആകാം."),
 ("A","wide","അപ്പോ ഗമ പേരിലല്ല, സർവീസിൽ."),
 ("V","wide","റിപ്പയർ കടയ്ക്ക് ബാങ്ക് പേര് വേണ്ട.")],
 "റിപ്പയർ കടയ്ക്ക്\nബാങ്ക് പേര് വേണ്ട", CTA_NAME, theme="new",
 cap_ml="ബാങ്ക്, ഇൻഷുറൻസ് പോലുള്ള നിയന്ത്രിത വാക്കുകൾ കമ്പനി പേരിൽ ഇട്ടാൽ പേര് റിജക്ട് ആകാം. നിലവിലുള്ള കമ്പനിയുടെയോ ട്രേഡ്മാർക്കിന്റെയോ പോലുള്ള പേരും റിജക്ട് ആകാം. നിങ്ങളുടെ പേരിൽ ഇങ്ങനെയൊരു വാക്കുണ്ടോ?",
 cap_en="Restricted words like Bank or Insurance in a company name can get it rejected, as can a name similar to an existing company or a trademark. Does your name have one?",
 cap_mg="Bank, insurance polulla niyanthritha vaakkukal company perill ittaal peru reject aakaam. Nilavilulla company-yudeyo trademark-inteyo polulla perum reject aakaam. Ningalude perill ingane oru vaakkundo?")

duo("d2212", "proprietor", "B", "akshaya", "\"പ്രൊപ്രൈറ്റർഷിപ്പിൽ\n20% ഷെയർ\nതരാം എന്ന് പറഞ്ഞു\"", [
 ("A","wide","രമേശേ, എന്റെ പ്രൊപ്രൈറ്റർഷിപ്പ് പ്രിന്റിംഗ് യൂണിറ്റിൽ പണമിടാൻ ഒരാൾ റെഡി. 20% ഷെയർ തരാം എന്ന് പറഞ്ഞു."),
 ("V","V","സുധേ, പ്രൊപ്രൈറ്റർഷിപ്പ് എന്നാൽ നീ തന്നെ ബിസിനസ്. നിന്നിൽ നിന്ന് വേറിട്ട സ്ഥാപനമില്ല, ഷെയറും ഇല്ല."),
 ("A","A","അപ്പോ എന്ത് തരും?"),
 ("V","V","ഇക്വിറ്റി ഇൻവെസ്റ്റ്മെന്റ് എടുക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം. ആദ്യം ഘടന മാറ്റണം."),
 ("A","wide","അപ്പോ വാക്ക് കൊടുക്കും മുമ്പ് കമ്പനി."),
 ("V","wide","ഷെയർ ഇല്ലാത്തിടത്ത് ഷെയർ കൊടുക്കാനാവില്ല.")],
 "ഷെയർ ഇല്ലാത്തിടത്ത്\nഷെയർ കൊടുക്കാനാവില്ല", CTA_START, theme="crm",
 cap_ml="പ്രൊപ്രൈറ്റർഷിപ്പ് എന്നാൽ ഉടമ തന്നെ ബിസിനസ്; അതിന് ഷെയർ ഇല്ല. ഇൻവെസ്റ്റർക്ക് ഷെയർ കൊടുക്കണമെങ്കിൽ ആദ്യം പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം. ഷെയർ വാഗ്ദാനം ചെയ്ത കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="A proprietorship is the owner and the business as one; it has no shares. To give an investor shares, you first need a private limited company. Send this to a friend who has promised someone a share.",
 cap_mg="Proprietorship ennaal udama thanne business; athinu share illa. Investor-kku share kodukkanamenkil aadyam private limited company venam. Share vaagdaanam cheytha koottukaaranu ayakkoo.")

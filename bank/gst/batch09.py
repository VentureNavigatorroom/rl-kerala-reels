# GST batch 09 (2 Dec, 08:17 run): "What is X?" explainer reels for GST glossary terms (plain-words rule):
# GSTIN, composition scheme, input tax credit, casual taxable person, nil return. New people, jobs and scenes.
# Facts only from topics.FACTS_GST. Never promise approval. No prices of ours.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_GST, CTA_LIMIT, CTA_PENALTY = topics.CTA_GST, topics.CTA_LIMIT, topics.CTA_PENALTY

# new, explainer: what is a GSTIN (a houseboat caterer is asked for one)
duo("gd059", "service_pro", "B", "ferry", "\"GSTIN ഉണ്ടോ?\"\nGST അറിയാം.\nഈ IN എന്താ?", [
 ("A","wide","ടോണീ, ഹൗസ്ബോട്ട് കാറ്ററിംഗിന് ഒരു ട്രാവൽ കമ്പനി ചോദിച്ചു, GSTIN ഉണ്ടോന്ന്. GST അറിയാം. ഈ IN എന്താ?"),
 ("V","V","മീരേ, GST എന്നാൽ സാധനത്തിനും സേവനത്തിനുമുള്ള നികുതി. GSTIN എന്നാൽ രജിസ്റ്റർ ചെയ്താൽ കിട്ടുന്ന നമ്പർ."),
 ("A","A","അത് അവർക്ക് എന്തിനാ?"),
 ("V","V","നിന്റെ ബില്ലിൽ ആ നമ്പർ ഉണ്ടെങ്കിലേ അവർ അടച്ച GST ക്രെഡിറ്റായി എടുക്കാൻ പറ്റൂ. ലിമിറ്റിന് താഴെയാണെങ്കിലും സ്വമേധയാ എടുക്കാം."),
 ("A","A","അപ്പോ നമ്പർ ഇല്ലെങ്കിൽ ഓർഡറും ഇല്ല."),
 ("V","wide","GST നികുതി. GSTIN നിന്റെ പേര് ആ ലിസ്റ്റിൽ.")],
 "GST നികുതി,\nGSTIN നിന്റെ നമ്പർ", CTA_GST, theme="new",
 cap_ml="GSTIN എന്നാൽ GST രജിസ്ട്രേഷൻ കഴിഞ്ഞാൽ കിട്ടുന്ന നമ്പർ. B2B ക്ലയന്റിന് നിങ്ങളുടെ ബില്ലിലെ GST ക്രെഡിറ്റായി എടുക്കാൻ ഇത് വേണം. ലിമിറ്റിന് താഴെയുള്ളവർക്കും സ്വമേധയാ രജിസ്റ്റർ ചെയ്യാം. നിങ്ങളോട് GSTIN ചോദിച്ചിട്ടുണ്ടോ?",
 cap_en="A GSTIN is the number you get once you register for GST. Business clients need it on your bill to claim the GST they paid as credit. You can register voluntarily even below the limit. Has a client asked you for one?",
 cap_mg="GSTIN ennaal GST registration kazhinjaal kittunna number. B2B client-nu ningalude bill-ile GST credit aayi edukkaan ithu venam. Limit-nu thaazhe ullavarkkum voluntary aayi register cheyyaam. Ningalodu GSTIN chodichittundo?")

# faq, explainer: what is the composition scheme (a juice and snacks counter in a college canteen)
duo("gd060", "trader", "B", "canteen", "\"കോമ്പോസിഷൻ\nഎടുത്തോ\" എന്ന് CA.\nഅത് എന്ത് സാധനം?", [
 ("A","wide","അമലേ, കാന്റീനിലെ സ്നാക്സ് കൗണ്ടറിന് CA പറഞ്ഞു കോമ്പോസിഷൻ സ്കീം നോക്കാൻ. അത് എന്ത് സാധനം?"),
 ("V","V","ആതിരേ, ചെറിയ ടേൺഓവർ ഉള്ളവർക്ക് ലളിതമായി GST അടയ്ക്കാനുള്ള ഒരു വഴി. സാധനത്തിന് 1.5 കോടി വരെ, സേവനത്തിന് 50 ലക്ഷം വരെ."),
 ("A","A","അപ്പോ എല്ലാർക്കും അതല്ലേ നല്ലത്?"),
 ("V","V","അങ്ങനെയല്ല. ചില നിബന്ധനകൾ ഉണ്ട്, നിന്റെ ബിസിനസിന് ചേരുമോ എന്ന് CA-യോട് ചോദിച്ച് ഉറപ്പിക്കണം."),
 ("A","A","പേര് കേട്ട് പേടിക്കണ്ട, ചോദിച്ച് ഉറപ്പിക്കാം."),
 ("V","wide","ലളിതമായ വഴി, പക്ഷേ എല്ലാവരുടെയും വഴി അല്ല.")],
 "ലളിതമായ വഴി,\nഎല്ലാവരുടെയും വഴി അല്ല", CTA_LIMIT, theme="faq",
 cap_ml="കോമ്പോസിഷൻ സ്കീം ചെറിയ ബിസിനസുകൾക്ക് GST ലളിതമായി അടയ്ക്കാനുള്ള വഴിയാണ്: സാധനങ്ങൾക്ക് 1.5 കോടി വരെ, സേവനങ്ങൾക്ക് 50 ലക്ഷം വരെ ടേൺഓവർ. നിബന്ധനകൾ ഉള്ളതുകൊണ്ട് നിങ്ങളുടെ ബിസിനസിന് ചേരുമോ എന്ന് CA-യോട് ഉറപ്പിക്കൂ. കേട്ടിട്ടുണ്ടോ?",
 cap_en="The composition scheme is a simpler way for small businesses to pay GST: turnover up to Rs 1.5 crore for goods, Rs 50 lakh for services. It has conditions, so check with your CA whether it suits your business. Had you heard of it?",
 cap_mg="Composition scheme cheriya business-ukalkku GST laalithamaayi adaykkaanulla vazhi: goods-nu 1.5 crore vare, services-nu 50 lakh vare turnover. Conditions ullathukondu ningalude business-nu cherumo ennu CA-yodu urappikku. Kettittundo?")

# faq, explainer: what is input tax credit (a gym owner bought new machines before registering)
duo("gd061", "service_pro", "B", "gym", "\"ഇൻപുട്ട് ടാക്സ്\nക്രെഡിറ്റ്\" കേട്ട്\nതല കറങ്ങിയോ?", [
 ("A","wide","ജസ്റ്റിനേ, ട്രെഡ്മില്ല് വാങ്ങിയപ്പോൾ GST അടച്ചു. ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് കിട്ടും എന്ന് കേട്ടു. അത് എന്താ?"),
 ("V","V","റിയേ, ബിസിനസിന് വാങ്ങിയതിൽ അടച്ച GST, നീ പിരിക്കുന്ന GST-യിൽ നിന്ന് കുറയ്ക്കാം. അതാണ് ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ്."),
 ("A","A","എനിക്ക് GST നമ്പർ ഇല്ല. എന്നിട്ടും കിട്ടുമോ?"),
 ("V","V","ഇല്ല. ആ ക്രെഡിറ്റ് GST രജിസ്റ്റർ ചെയ്തവർക്ക് മാത്രം. വലിയ ചെലവിന് മുമ്പ് രജിസ്ട്രേഷൻ വേണോ എന്ന് നോക്കണം."),
 ("A","A","അടുത്ത മെഷീനിന് മുമ്പ് ഇത് ചോദിക്കാം."),
 ("V","wide","വാങ്ങും മുമ്പ് ചോദിക്ക്. വാങ്ങിയിട്ട് കരയരുത്.")],
 "വാങ്ങും മുമ്പ് ചോദിക്ക്,\nവാങ്ങിയിട്ട് കരയരുത്", CTA_GST, theme="faq",
 cap_ml="ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് (ITC) എന്നാൽ ബിസിനസിന് വാങ്ങിയതിൽ അടച്ച GST, നിങ്ങൾ പിരിക്കുന്ന GST-യിൽ നിന്ന് കുറയ്ക്കാനുള്ള സൗകര്യം. ഇത് GST രജിസ്റ്റർ ചെയ്തവർക്ക് മാത്രം. വലിയ മെഷീൻ വാങ്ങാൻ പോകുന്ന ഒരു കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="Input tax credit (ITC) lets a business reduce the GST it collects by the GST it paid on business purchases. Only GST-registered persons get it. Send this to a friend about to buy big equipment.",
 cap_mg="Input tax credit (ITC) ennaal business-nu vaangiyathil adacha GST, ningal pirikkunna GST-yil ninnu kuraykkaanulla saukaryam. Ithu GST register cheythavarkku maathram. Valiya machine vaangaan pokunna oru koottukaaranu ayakku.")

# new, explainer: casual taxable person (a handloom seller taking stalls at fairs)
duo("gd062", "trader", "B", "handloom", "\"മേളയിൽ 10 ദിവസം.\nഅതിന് GST വേണോ?\"\nവേണ്ടിവരാം", [
 ("A","wide","കുമാറേ, എന്റെ കൈത്തറി സാരിക്ക് ഇടയ്ക്കിടെ മേളകളിൽ സ്റ്റാൾ കിട്ടുന്നു. ടേൺഓവർ ചെറുതല്ലേ, GST വേണ്ടല്ലോ?"),
 ("V","V","ലീലേ, കടയില്ലാത്ത സ്ഥലത്ത് ഇടയ്ക്കിടെ മാത്രം വിൽക്കുന്നവരെ കാഷ്വൽ ടാക്സബിൾ പേഴ്സൺ എന്ന് വിളിക്കും."),
 ("A","A","അതിന് എന്താ പ്രശ്നം?"),
 ("V","V","അവർക്ക് ടേൺഓവർ നോക്കാതെ GST രജിസ്ട്രേഷൻ നിർബന്ധം. സ്റ്റാൾ ബുക്ക് ചെയ്യും മുമ്പ് നിന്റെ കേസ് ഇതിൽ പെടുമോ എന്ന് ചോദിക്ക്."),
 ("A","A","സ്റ്റാൾ കിട്ടിയ സന്തോഷത്തിൽ ഇത് ഓർത്തില്ല."),
 ("V","wide","സ്റ്റാൾ പത്ത് ദിവസം. നിയമം എല്ലാ ദിവസവും.")],
 "സ്റ്റാൾ പത്ത് ദിവസം,\nനിയമം എല്ലാ ദിവസവും", CTA_LIMIT, theme="new",
 cap_ml="സ്ഥിരം കടയില്ലാത്ത സ്ഥലത്ത് ഇടയ്ക്കിടെ മാത്രം വിൽക്കുന്നവരെ GST-യിൽ കാഷ്വൽ ടാക്സബിൾ പേഴ്സൺ എന്ന് വിളിക്കും. അവർക്ക് ടേൺഓവർ നോക്കാതെ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. മേളകളിൽ സ്റ്റാൾ ഇടുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="In GST, someone who supplies only occasionally from a place where they have no fixed place of business is a casual taxable person, and must register whatever the turnover. Send this to someone who takes stalls at fairs.",
 cap_mg="Sthiram kadayillaatha sthalathu idaykkide maathram vilkkunnavare GST-yil casual taxable person ennu vilikkum. Avarkku turnover nokkaathe registration nirbandham. Melakalil stall idunna oraalkku ayakku.")

# faq, explainer: what a nil return is (a homestay closed for the monsoon)
duo("gd063", "service_pro", "B", "homestay", "\"മഴക്കാലം,\nഒരു ഗസ്റ്റും ഇല്ല.\nറിട്ടേൺ വേണോ?\"", [
 ("A","wide","ജോമോനേ, മഴക്കാലത്ത് ഹോംസ്റ്റേയിൽ ഒരു ഗസ്റ്റും വന്നില്ല. വരുമാനം ഇല്ലാത്ത മാസം GST റിട്ടേൺ എന്തിനാ?"),
 ("V","V","ടീനേ, GST നമ്പർ ഉള്ളിടത്തോളം വിൽപ്പന ഇല്ലാത്ത മാസവും റിട്ടേൺ വേണം. അതിനെയാണ് നിൽ റിട്ടേൺ എന്ന് പറയുന്നത്."),
 ("A","A","വിട്ടുപോയാൽ എന്താ?"),
 ("V","V","3B നിൽ റിട്ടേൺ വൈകിയാൽ ദിവസം 20 രൂപ ലേറ്റ് ഫീ, ഒരു റിട്ടേണിന് 500 വരെ. പൂജ്യം എഴുതാനും സമയത്ത് ഫയൽ ചെയ്യണം."),
 ("A","A","ഗസ്റ്റ് ഇല്ലെങ്കിലും ഫയലിംഗ് വേണം, അല്ലേ."),
 ("V","wide","വരുമാനം പൂജ്യം ആകാം. റിട്ടേൺ പൂജ്യം ആകരുത്.")],
 "വരുമാനം പൂജ്യം ആകാം,\nറിട്ടേൺ മുടങ്ങരുത്", CTA_PENALTY, theme="faq",
 cap_ml="നിൽ റിട്ടേൺ എന്നാൽ വിൽപ്പന ഇല്ലാത്ത മാസത്തെ GST റിട്ടേൺ. GST നമ്പർ ഉള്ളിടത്തോളം അത് വേണം. GSTR-3B നിൽ റിട്ടേൺ വൈകിയാൽ ദിവസം 20 രൂപ, ഒരു റിട്ടേണിന് 500 രൂപ വരെ ലേറ്റ് ഫീ. സീസൺ ബിസിനസ് ചെയ്യുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="A nil return is the GST return for a month with no sales, and it is due as long as you hold a GST number. A late GSTR-3B nil return costs Rs 20 a day, capped at Rs 500 per return. Send this to someone with a seasonal business.",
 cap_mg="Nil return ennaal vilpana illaatha maasathe GST return. GST number ullidatholam athu venam. GSTR-3B nil return vaikiyaal divasam 20 roopa, oru return-nu 500 roopa vare late fee. Season business cheyyunna oraalkku ayakku.")

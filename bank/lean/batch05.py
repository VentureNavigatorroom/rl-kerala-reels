# lean batch 05 (3 Dec, 16:17 refill, session A; written in parallel with session B's batch04, its reach reel dropped as a near-duplicate): 5 3D reels. CURRICULUM lean angles 1 (riskiest assumption: deliver / reach / pay), 4 (pass mark incl. test length, honest pre-order dates), 5 (pivot the channel only).
# Facts only from topics.FACTS_LEAN. Good practice: no statistics, no promised success.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("lnd024", "mvp_builder", "A", "homestay", "ആപ്പ് ഉണ്ടാക്കും മുമ്പ്:\nമീൻ സമയത്ത്\nഎത്തുമോ?", [
 ("A", "wide", "ജോമോനേ, ഫ്രഷ് മീൻ വീട്ടിലെത്തിക്കാൻ ഒരു ആപ്പ് ഉണ്ടാക്കാൻ പോകുന്നു. ആളുകൾക്ക് മീൻ വേണം, അത് ഉറപ്പാ."),
 ("V", "V", "ടീനേ, വേണം എന്നത് ശരി. പക്ഷേ രാവിലെ ഏഴിന് മുമ്പ് ഫ്രഷായി എത്തിക്കാൻ നിനക്ക് പറ്റുമോ?"),
 ("A", "A", "അത് ഇതുവരെ നോക്കിയില്ല."),
 ("V", "V", "ഏറ്റവും വലിയ സംശയം അതാണ്. രണ്ടാഴ്ച പത്ത് വീട്ടിൽ കൈകൊണ്ട് എത്തിക്ക്. സമയം തെറ്റിയതും പരാതിയും എഴുത്."),
 ("A", "wide", "ആപ്പ് ഇല്ലാതെ തന്നെ ഡെലിവറി ടെസ്റ്റ്."),
 ("V", "wide", "ആദ്യം ഡെലിവറി, പിന്നെ ആപ്പ്.")],
 "ആദ്യം ഡെലിവറി,\nപിന്നെ ആപ്പ്", topics.CTA_LEAN, theme="new",
 cap_ml="ആളുകൾക്ക് വേണം എന്നത് മാത്രമല്ല സംശയം: പറഞ്ഞ സമയത്ത്, പറഞ്ഞ ഗുണത്തിൽ എത്തിക്കാൻ പറ്റുമോ? ഡെലിവറിയാണ് വലിയ സംശയമെങ്കിൽ ആപ്പിന് മുമ്പ് കുറച്ച് വീടുകളിൽ കൈകൊണ്ട് ടെസ്റ്റ് ചെയ്യൂ, വൈകിയതും പരാതിയും എഴുതൂ. നിങ്ങളുടെ വലിയ സംശയം ഏതാണ്: പണം, എത്തൽ, ഡെലിവറി?",
 cap_en="Demand isn't the only doubt: can you deliver on time and at the promised quality? If delivery is the riskiest assumption, test it by hand with a few homes before building an app, and note every delay and complaint. Which is your biggest doubt: payment, reach or delivery?",
 cap_mg="Aalukalkku venam ennathu maathramalla samshayam: paranja samayathu, paranja gunathil ethikkaan pattumo? Delivery aanu valiya samshayamenkil app-inu mumbu kurachu veedukalil kaikondu test cheyyu, vaikiyathum paraathiyum ezhuthu. Ningalude valiya samshayam ethaanu: panam, etthal, delivery?")

duo("lnd025", "preorder_test", "A", "classroom", "\"എത്ര ആയാലും ചേരും\"\nഎന്ന് രക്ഷിതാക്കൾ.\nപണം അടച്ചത് മൂന്ന് പേർ", [
 ("A", "wide", "ആദർശേ, ഓൺലൈൻ സ്പോക്കൺ ഇംഗ്ലീഷ് ക്ലാസിന് രക്ഷിതാക്കൾ പറഞ്ഞു, എത്ര ആയാലും ചേരും. പണം അടച്ചത് മൂന്ന് പേർ."),
 ("V", "V", "നിമ്മീ, പറയുന്നതും പണം കൊടുക്കുന്നതും രണ്ടാണ്. എങ്ങനെയാണ് പണം ചോദിച്ചത്?"),
 ("A", "A", "ഒറ്റ രീതി മാത്രം. മുഴുവൻ കോഴ്സിനും ഒന്നിച്ച്."),
 ("V", "V", "അടുത്ത ബാച്ചിന് രണ്ട് രീതി വെക്ക്: മാസം തോറും, മുഴുവനായി. ആളുകൾ ഏതിനാണ് ശരിക്കും പണം അടയ്ക്കുന്നത് എന്ന് എണ്ണ്."),
 ("A", "wide", "അഭിപ്രായമല്ല, അടച്ച പണമാണ് ഉത്തരം."),
 ("V", "wide", "വാക്ക് കേൾക്ക്, പക്ഷേ പണം എണ്ണ്.")],
 "വാക്ക് കേൾക്ക്,\nപണം എണ്ണ്", topics.CTA_LEAN, theme="faq",
 cap_ml="\"എത്ര ആയാലും വാങ്ങും\" എന്ന വാക്ക് തെളിവല്ല, അടച്ച പണമാണ് തെളിവ്. പണം അടയ്ക്കുന്ന രീതി തന്നെ ടെസ്റ്റ് ചെയ്യാം: മാസം തോറും ഒരു രീതി, മുഴുവനായി മറ്റൊന്ന്, ആളുകൾ ശരിക്കും ഏത് തിരഞ്ഞെടുക്കുന്നു എന്ന് എണ്ണൂ. നിങ്ങളുടെ കസ്റ്റമർമാർ എങ്ങനെ പണം അടയ്ക്കാനാണ് ഇഷ്ടപ്പെടുന്നത്?",
 cap_en="\"I'll join whatever it costs\" is not evidence; money paid is. You can test the payment option itself: monthly as one option, full course as another, and count which one people actually pay for. How do your customers prefer to pay?",
 cap_mg="\"Ethra aayaalum vaangum\" enna vaakku thelivalla, adacha panamaanu thelivu. Panam adaykkunna reethi thanne test cheyyaam: maasam thorum oru reethi, muzhuvanaayi mattonnu, aalukal sharikkum ethu thiranjedukkunnu ennu ennu. Ningalude customers engane panam adaykkaanaanu ishtappedunnathu?")

duo("lnd026", "preorder_test", "B", "hostel", "ഒരു ദിവസത്തെ ടെസ്റ്റ്.\nഅന്ന് പെരുമഴ.\nഐഡിയ പൊളിഞ്ഞെന്ന് വിധി", [
 ("A", "wide", "സഞ്ജൂ, ഹോസ്റ്റലിൽ രാത്രി സ്നാക്ക് ഡെലിവറി ഒരു ദിവസം ടെസ്റ്റ് ചെയ്തു. നാല് ഓർഡർ മാത്രം. ഐഡിയ പൊളിഞ്ഞു."),
 ("V", "V", "അലീനേ, അന്ന് എന്തായിരുന്നു?"),
 ("A", "A", "പരീക്ഷയുടെ തലേന്ന്. പിന്നെ പെരുമഴയും."),
 ("V", "V", "ഒരു ദിവസം ഒന്നും തെളിയിക്കില്ല. എത്ര ദിവസം, എത്ര ഓർഡർ എന്ന് ടെസ്റ്റിന് മുമ്പേ എഴുത്. ഒരു സാധാരണ ആഴ്ചയെങ്കിലും നോക്ക്."),
 ("A", "wide", "സമയവും പാസ് മാർക്കിന്റെ ഭാഗമാണ്."),
 ("V", "wide", "ഒരു ദിവസമല്ല, ഒരു കാലം.")],
 "ഒരു ദിവസമല്ല,\nഒരു കാലം", topics.CTA_LEAN, theme="new",
 cap_ml="ഒരു ദിവസത്തെ ഫലം കൊണ്ട് ഐഡിയ ജയിച്ചെന്നോ തോറ്റെന്നോ പറയാനാവില്ല. പാസ് മാർക്കിൽ സമയവും എഴുതൂ: എത്ര ദിവസം, എത്ര ഓർഡർ. പരീക്ഷ, മഴ, ഉത്സവം പോലുള്ള അസാധാരണ ദിവസങ്ങൾ മാത്രം നോക്കരുത്. നിങ്ങളുടെ ടെസ്റ്റ് എത്ര കാലം ഓടും?",
 cap_en="One day's result can't tell you whether an idea works or not. Put time into the pass mark: how many days, how many orders. Don't judge only on unusual days like exams, heavy rain or festivals. How long will your test run?",
 cap_mg="Oru divasatthe phalam kondu idea jayichenno thottenno parayaanaavilla. Pass mark-il samayavum ezhuthu: ethra divasam, ethra order. Pareeksha, mazha, ulsavam polulla asaadhaarana divasangal maathram nokkaruthu. Ningalude test ethra kaalam odum?")

duo("lnd027", "preorder_test", "A", "park", "മുൻകൂർ പണം വാങ്ങി.\nസാധനം വൈകി.\nആരോടും പറഞ്ഞില്ല", [
 ("A", "wide", "അനന്തൂ, ഹാൻഡ്മെയ്ഡ് ബാഗിന് മുപ്പത് പേർ മുൻകൂർ പണം തന്നു. തുണി വരാൻ വൈകി. ആരോടും പറഞ്ഞില്ല."),
 ("V", "V", "ഗായത്രീ, അവർ പറഞ്ഞ തീയതി നോക്കി ഇരിക്കുകയാ. ഇന്ന് തന്നെ ഓരോരുത്തരോടും പറ."),
 ("A", "A", "പണം തിരിച്ചു ചോദിച്ചാലോ?"),
 ("V", "V", "പുതിയ തീയതി സത്യസന്ധമായി പറ. കാത്തിരിക്കാൻ പറ്റാത്തവർക്ക് പറഞ്ഞ പോലെ റീഫണ്ട്. ആ മറുപടികളും ഒരു ഫലമാണ്."),
 ("A", "wide", "എത്ര പേർ കാത്തിരിക്കും എന്നതും ഒരു പാഠം."),
 ("V", "wide", "വൈകിയാലും മറയ്ക്കരുത്.")],
 "വൈകിയാലും\nമറയ്ക്കരുത്", topics.CTA_LEAN, theme="new",
 cap_ml="പ്രീ-ഓർഡർ എടുത്ത ശേഷം വൈകിയാൽ മിണ്ടാതിരിക്കരുത്. ഓരോരുത്തരോടും ഉടനെ പറയൂ, പുതിയ തീയതി സത്യസന്ധമായി നൽകൂ, കാത്തിരിക്കാൻ പറ്റാത്തവർക്ക് പറഞ്ഞ റീഫണ്ട് നിയമം പോലെ പണം തിരികെ. എത്ര പേർ കാത്തിരിക്കുന്നു എന്നതും നിങ്ങളുടെ ടെസ്റ്റിന്റെ ഫലമാണ്. നിങ്ങളുടെ റീഫണ്ട് നിയമം എഴുതിയിട്ടുണ്ടോ?",
 cap_en="If a pre-order runs late, don't go quiet. Tell every buyer right away, give an honest new date, and refund anyone who can't wait, exactly as your refund terms said. How many choose to wait is also a result of your test. Are your refund terms written down?",
 cap_mg="Pre-order eduttha shesham vaikiyaal mindaathirikkaruthu. Ororutharodum udane parayu, puthiya theeyathi sathyasandhamaayi nalku, kaathirikkaan pattaatthavarkku paranja refund niyamam pole panam thirike. Ethra per kaathirikkunnu ennathum ningalude test-inte phalamaanu. Ningalude refund niyamam ezhuthiyittundo?")

duo("lnd028", "pivot_point", "B", "cafe", "ഇൻസ്റ്റയിൽ മൂന്ന് മാസം, ആരുമില്ല.\nഒരു കമ്പനി വഴി\nഇരുപത് പേർ", [
 ("A", "wide", "റോഷാ, ഓൺലൈൻ ഫിറ്റ്നസ് കോച്ചിംഗ് ഇൻസ്റ്റഗ്രാമിൽ മൂന്ന് മാസം. ആരും ചേർന്നില്ല. നിർത്തിയാലോ?"),
 ("V", "V", "ആൽവിനേ, ആരെങ്കിലും പണം തന്നോ?"),
 ("A", "A", "ഒരു കമ്പനിയുടെ എച്ച്ആർ വഴി ഇരുപത് സ്റ്റാഫ് ചേർന്നു. അത് യാദൃച്ഛികമായിരുന്നു."),
 ("V", "V", "അപ്പോൾ ക്ലാസ് നടക്കുന്നു, വഴിയാണ് മാറ്റേണ്ടത്. അടുത്ത രണ്ട് മാസം കമ്പനികൾ വഴി മാത്രം നോക്ക്. പാസ് മാർക്ക് എഴുത്."),
 ("A", "wide", "എല്ലാം നിർത്തേണ്ട. വഴി മാത്രം മാറ്റാം."),
 ("V", "wide", "പഠിച്ചത് വെച്ച്, വഴി മാറ്റ്.")],
 "പഠിച്ചത് വെച്ച്,\nവഴി മാറ്റ്", topics.CTA_PIVOT, theme="faq",
 cap_ml="പിവറ്റ് എന്നാൽ എല്ലാം നിർത്തലല്ല. പണം തന്നത് ആരാണ്, ഏത് വഴിയാണ് എന്ന് നോക്കൂ. ഉൽപ്പന്നം നടക്കുന്നുണ്ടെങ്കിൽ ചിലപ്പോൾ ചാനൽ മാത്രം മാറ്റിയാൽ മതി. ഒരു മാറ്റം, ഒരു നിശ്ചിത സമയം, മുൻകൂട്ടി പാസ് മാർക്ക്. നിങ്ങൾക്ക് പണം തന്നവർ ഏത് വഴിയാണ് വന്നത്?",
 cap_en="A pivot doesn't mean dropping everything. Look at who actually paid and through which route. If the product works, sometimes only the channel needs to change. One change, a fixed time, a pass mark set in advance. Through which route did your paying customers come?",
 cap_mg="Pivot ennaal ellaam nirtthalalla. Panam thannathu aaraanu, ethu vazhiyaanu ennu nokku. Ulppannam nadakkunnundenkil chilappol channel maathram maattiyaal mathi. Oru maattam, oru nishchitha samayam, munkootti pass mark. Ningalkku panam thannavar ethu vazhiyaanu vannathu?")

# web batch 05 (30 Nov): CURRICULUM web angles 3, 7, 9, 10 and the "domain" explainer. OUR service: never a price, instalment amount, timeline or delivery date; never promise users, sales, rankings or funding. Facts only from topics.FACTS_WEB. Names, sectors and towns invented.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_WEBSITE = topics.CTA_WEBSITE

# crm-style (angle 9, invented): the developer left; the domain and admin login were in his name
duo("wbd028", "old_website", "A", "thattukada", "ഡെവലപ്പർ ഫോൺ\nഎടുക്കുന്നില്ല.\nസൈറ്റ് അവന്റെ പേരിൽ", [
 ("A", "wide", "ബിജുവേട്ടാ, നമ്മുടെ സൈറ്റിൽ മെനു മാറ്റണം. പക്ഷേ ഉണ്ടാക്കിയ പയ്യൻ ഫോൺ എടുക്കുന്നില്ല."),
 ("V", "V", "സിജോ, ലോഗിൻ എങ്കിലും നമ്മുടെ കയ്യിൽ ഉണ്ടോ? ഡൊമെയ്ൻ ആരുടെ പേരിലാ?"),
 ("A", "A", "അതും അവന്റെ പേരിൽ. നമ്മുടെ കടയുടെ പേരുള്ള സൈറ്റ്, പക്ഷേ നമ്മുടേതല്ല!"),
 ("V", "V", "ഡൊമെയ്നും അഡ്മിൻ ലോഗിനും കോഡും ബിസിനസിന്റെ പേരിൽ വേണം. പണി തീരുമ്പോൾ അത് എഴുതി കൈമാറണം."),
 ("A", "wide", "അടുത്ത തവണ ആദ്യ ദിവസം തന്നെ അത് ചോദിക്കും."),
 ("V", "wide", "സൈറ്റ് ഉണ്ടാക്കിയത് ആരായാലും, താക്കോൽ നിങ്ങളുടെ കയ്യിൽ.")],
 "താക്കോൽ\nനിങ്ങളുടെ കയ്യിൽ", CTA_WEBSITE, theme="crm",
 cap_ml="ഡൊമെയ്ൻ, അഡ്മിൻ ലോഗിൻ, കോഡ്: ഇവ ഡെവലപ്പറുടെ പേരിലാണെങ്കിൽ സൈറ്റ് ശരിക്കും നിങ്ങളുടേതല്ല. പണി തുടങ്ങുമ്പോൾ തന്നെ എല്ലാം ബിസിനസിന്റെ പേരിൽ വേണമെന്ന് പറയുക. നിങ്ങളുടെ സൈറ്റിന്റെ ലോഗിൻ നിങ്ങളുടെ കയ്യിലുണ്ടോ?",
 cap_en="The developer stopped answering, and the domain and admin login were in his name. The domain, admin access and code should be in the business's name and handed over in writing when the work is done. Do you have the login to your own website?",
 cap_mg="Domain, admin login, code: iva developer-inte perilaanenkil site sherikkum ningaludethalla. Pani thudangumbol thanne ellaam business-inte peril venamennu parayuka. Ningalude site-inte login ningalude kayyilundo?")

# faq (angle 7): customers ask "what if I want a refund?" and the site has no refund, terms or privacy page
duo("wbd029", "online_shop", "B", "ferry", "\"തിരിച്ചയച്ചാൽ\nപൈസ കിട്ടുമോ?\"\nസൈറ്റിൽ ഉത്തരമില്ല", [
 ("A", "wide", "ടോണീ, സൈറ്റിൽ നിന്ന് വാങ്ങും മുമ്പ് എല്ലാവരും ഒരേ ചോദ്യം: തിരിച്ചയച്ചാൽ പൈസ തിരികെ കിട്ടുമോ?"),
 ("V", "V", "മീരേ, നമ്മുടെ സൈറ്റിൽ റീഫണ്ട് പേജ് ഇല്ലല്ലോ. ടേംസും പ്രൈവസി പേജും ഇല്ല."),
 ("A", "A", "അതൊക്കെ വലിയ കമ്പനികൾക്കല്ലേ?"),
 ("V", "V", "അല്ല. ആദ്യമായി കാണുന്ന കസ്റ്റമർക്ക് വിശ്വാസം തോന്നുന്നത് ഈ പേജുകൾ കണ്ടിട്ടാണ്. പേയ്മെന്റ് ഗേറ്റ്‌വേ KYC-യിലും ഇവ നോക്കാറുണ്ട്."),
 ("A", "wide", "അപ്പോ നമ്മുടെ റീഫണ്ട് നിയമം ലളിതമായി എഴുതി വെക്കാം."),
 ("V", "wide", "ചോദ്യം വരും മുമ്പ്, ഉത്തരം സൈറ്റിൽ.")],
 "ചോദ്യം വരും മുമ്പ്,\nഉത്തരം സൈറ്റിൽ", CTA_WEBSITE, theme="faq",
 cap_ml="ടേംസ്, പ്രൈവസി, റീഫണ്ട് പേജുകൾ സൈറ്റിൽ വിശ്വാസം ഉണ്ടാക്കും. പേയ്മെന്റ് ഗേറ്റ്‌വേ KYC (ബിസിനസിന്റെ വിവര പരിശോധന) സമയത്തും ഇവ നോക്കാറുണ്ട്. നിങ്ങളുടെ സൈറ്റിൽ റീഫണ്ട് പേജ് ഉണ്ടോ?",
 cap_en="Every buyer asked the same question, \"will I get my money back if I return it?\", and the site had no answer. Terms, privacy and refund pages build trust with first-time customers, and payment gateways often look for them during KYC (the business verification check). Does your site have a refund page?",
 cap_mg="Terms, privacy, refund pages site-il vishwaasam undaakkum. Payment gateway KYC samayathum iva nokkaarundu. Ningalude site-il refund page undo?")

# faq (angle 3): "app first or website first?" - start from how customers already reach you
duo("wbd030", "app_idea", "A", "hotellobby", "\"ആപ്പ് ആദ്യം വേണോ,\nവെബ്സൈറ്റ് ആദ്യം\nവേണോ?\"", [
 ("A", "wide", "ജെയ്സൺ, നമ്മുടെ ഹോട്ടലിന് ആദ്യം ആപ്പ് ഉണ്ടാക്കിയാലോ? എല്ലാവരും ആപ്പ് അല്ലേ ഉണ്ടാക്കുന്നത്."),
 ("V", "V", "നീതൂ, നമ്മുടെ ഗസ്റ്റുകൾ ഇപ്പോൾ ബുക്ക് ചെയ്യുന്നത് എങ്ങനെയാ? ഗൂഗിളിൽ തിരഞ്ഞിട്ടല്ലേ?"),
 ("A", "A", "അതെ. ഒരിക്കൽ വരുന്നവർ ഒരു ആപ്പ് ഡൗൺലോഡ് ചെയ്യുമോ എന്ന് സംശയമാണ്."),
 ("V", "V", "അപ്പോ ആദ്യം ഫോണിൽ നന്നായി തുറക്കുന്ന ബുക്കിംഗ് സൈറ്റ്. ആപ്പ് വേണ്ടത് പതിവായി വരുന്നവർക്കാണ്."),
 ("A", "wide", "എല്ലാവരും ചെയ്യുന്നതല്ല, നമ്മുടെ കസ്റ്റമർ ചെയ്യുന്നതാണ് നോക്കേണ്ടത്."),
 ("V", "wide", "ആദ്യം ചോദ്യം: കസ്റ്റമർ എവിടെയാണ്?")],
 "ആദ്യം ചോദ്യം:\nകസ്റ്റമർ എവിടെയാണ്?", CTA_WEBSITE, theme="faq",
 cap_ml="ആപ്പ് ആദ്യമോ വെബ്സൈറ്റ് ആദ്യമോ? കസ്റ്റമർ ഇപ്പോൾ നിങ്ങളെ എങ്ങനെ കണ്ടെത്തുന്നു എന്ന് നോക്കി തീരുമാനിക്കുക. ഒരിക്കൽ വരുന്നവർക്ക് സൈറ്റ്, പതിവായി വരുന്നവർക്ക് ആപ്പ്. നിങ്ങളുടെ കസ്റ്റമർ ഏത് വഴിയാണ് വരുന്നത്?",
 cap_en="\"Should we build an app first or a website?\" Start from how your customers already reach you: one-time guests searching on Google need a booking site that works well on phones; an app suits people who come back often. Which way do your customers come in?",
 cap_mg="App aadyamo website aadyamo? Customer ippol ningale engane kandethunnu ennu nokki theerumaanikkuka. Orikkal varunnavarkku site, pathivaayi varunnavarkku app. Ningalude customer ethu vazhiyaanu varunnathu?")

# new (angle 10): the order system crashed and a year of orders had no backup
duo("wbd031", "ops_software", "B", "bakery", "ഓർഡർ സോഫ്റ്റ്‌വെയർ\nനിന്നു. ഒരു വർഷത്തെ\nഓർഡർ എവിടെ?", [
 ("A", "wide", "സാബുച്ചേട്ടാ, ഓർഡർ സിസ്റ്റം രാവിലെ മുതൽ തുറക്കുന്നില്ല. ഒരു വർഷത്തെ കസ്റ്റമർ ലിസ്റ്റ് അതിലാ!"),
 ("V", "V", "ജിഷേ, അതിന്റെ ബാക്കപ്പ് എവിടെയെങ്കിലും ഉണ്ടോ? ആരെങ്കിലും എടുത്തിരുന്നോ?"),
 ("A", "A", "ബാക്കപ്പോ? ഉണ്ടാക്കിയ ശേഷം ആരും അത് തൊട്ടിട്ടേ ഇല്ല."),
 ("V", "V", "സോഫ്റ്റ്‌വെയർ ഉണ്ടാക്കുന്നത് പകുതി മാത്രം. പതിവായി ബാക്കപ്പ്, അപ്ഡേറ്റ്, ആരാണ് നോക്കുന്നത് എന്നതും തുടക്കത്തിലേ തീരുമാനിക്കണം."),
 ("A", "wide", "ഇനി ബാക്കപ്പ് എവിടെ, ആര് എടുക്കും എന്ന് എഴുതി വെക്കാം."),
 ("V", "wide", "ബാക്കപ്പ് ഇല്ലാത്ത ഡാറ്റ, കടം വാങ്ങിയ ഡാറ്റ.")],
 "ബാക്കപ്പ് ഇല്ലാത്ത ഡാറ്റ,\nകടം വാങ്ങിയ ഡാറ്റ", CTA_WEBSITE, theme="new",
 cap_ml="ഓർഡർ സോഫ്റ്റ്‌വെയർ നിന്നുപോയാൽ ഒരു വർഷത്തെ കസ്റ്റമർ ലിസ്റ്റ് എവിടെ? പതിവായ ബാക്കപ്പ്, അപ്ഡേറ്റ്, ആരാണ് നോക്കുന്നത്: ഇവ ബിൽഡ് തുടങ്ങുമ്പോൾ തന്നെ തീരുമാനിക്കുക. നിങ്ങളുടെ ബിസിനസ് ഡാറ്റയുടെ ബാക്കപ്പ് ഉണ്ടോ?",
 cap_en="The bakery's order system stopped opening, with a year of customers inside and no backup. Building software is only half the job: decide regular backups, updates and who looks after it at the start. Is your business data backed up?",
 cap_mg="Order software ninnupoyaal oru varshathe customer list evide? Pathivaaya backup, update, aaraanu nokkunnathu: iva build thudangumbol thanne theerumaanikkuka. Ningalude business data-yude backup undo?")

# faq (angle 10): "the app is launched, so it's finished" - real users show what to fix next
duo("wbd032", "mvp_founder", "A", "railway", "ആപ്പ് ലോഞ്ച് ചെയ്തു.\n\"ഇനി പണി\nതീർന്നല്ലോ\"", [
 ("A", "wide", "ദിനേശേട്ടാ, ആപ്പ് ലോഞ്ച് ആയി! ഇനി ഡെവലപ്പർമാരെ ഒന്നും വേണ്ടല്ലോ, പണി തീർന്നു."),
 ("V", "V", "ഷീബേ, ആദ്യ ആഴ്ച യൂസർമാർ എവിടെയാ കുടുങ്ങിയത് എന്ന് നോക്കിയോ?"),
 ("A", "A", "പലരും രജിസ്ട്രേഷൻ പേജിൽ നിന്ന് തിരിച്ചുപോയി. ഫോം വളരെ നീളമാണെന്ന് പരാതി."),
 ("V", "V", "അതാണ് അടുത്ത പണി. ലോഞ്ച് തുടക്കമാണ്. ഉപയോഗിക്കുന്നവർ പറയുന്നത് നോക്കി ചെറിയ മാറ്റങ്ങൾ."),
 ("A", "wide", "അപ്പോ ഫോം ചെറുതാക്കി, വീണ്ടും നോക്കാം."),
 ("V", "wide", "ലോഞ്ച് അവസാനമല്ല, ആദ്യ പാഠമാണ്.")],
 "ലോഞ്ച് അവസാനമല്ല,\nആദ്യ പാഠമാണ്", CTA_WEBSITE, theme="faq",
 cap_ml="ആപ്പ് ലോഞ്ച് ചെയ്താൽ പണി തീരില്ല. യൂസർമാർ എവിടെ കുടുങ്ങുന്നു എന്ന് നോക്കി ചെറിയ മാറ്റങ്ങൾ വരുത്തുന്നതാണ് അടുത്ത ഘട്ടം. നിങ്ങളുടെ യൂസർമാർ എവിടെയാണ് തിരിച്ചുപോകുന്നത്?",
 cap_en="\"The app is launched, so the work is finished.\" Not quite: the first users show where they get stuck (here, a long sign-up form), and small fixes from real use are the next step. Where do your users drop off?",
 cap_mg="App launch cheythaal pani theerilla. Users evide kudungunnu ennu nokki cheriya maattangal varuthunnathaanu adutha ghattam. Ningalude users evideyaanu thirichupokunnathu?")

# explainer (glossary "Domain"): what a domain is, in one tea-break
duo("wbd033", "no_website", "B", "canteen", "\"ഡൊമെയ്ൻ\" എന്ന്\nകേട്ടു. ചോദിക്കാൻ\nനാണം", [
 ("A", "wide", "അമലേ, എല്ലാവരും ഡൊമെയ്ൻ ഡൊമെയ്ൻ എന്ന് പറയുന്നു. സത്യം പറഞ്ഞാൽ എനിക്ക് അതെന്താണെന്ന് അറിയില്ല."),
 ("V", "V", "ആതിരേ, സൈറ്റിന്റെ അഡ്രസ്സ് ആണ് ഡൊമെയ്ൻ. കടയ്ക്ക് ഒരു ബോർഡ് പോലെ, ഇന്റർനെറ്റിൽ."),
 ("A", "A", "അപ്പോ അത് ഒരിക്കൽ എടുത്താൽ എന്നും നമ്മുടേതാണോ?"),
 ("V", "V", "അല്ല, പതിവായി പുതുക്കണം. പുതുക്കാൻ മറന്നാൽ അഡ്രസ്സ് പോകാം. അത് ബിസിനസിന്റെ പേരിൽ തന്നെ എടുക്കണം."),
 ("A", "wide", "ബിസിനസിന്റെ പേരുള്ള അഡ്രസ്സ്, നമ്മുടെ പേരിൽ, പുതുക്കാൻ ഓർമ."),
 ("V", "wide", "ഡൊമെയ്ൻ ബോർഡാണ്. ബോർഡ് നിങ്ങളുടെ പേരിൽ വേണം.")],
 "ഡൊമെയ്ൻ ബോർഡാണ്,\nനിങ്ങളുടെ പേരിൽ വേണം", CTA_WEBSITE, theme="new",
 cap_ml="ഡൊമെയ്ൻ എന്നാൽ സൈറ്റിന്റെ ഇന്റർനെറ്റ് അഡ്രസ്സ്, കടയുടെ ബോർഡ് പോലെ. ബിസിനസിന്റെ പേരിൽ എടുക്കുക, പതിവായി പുതുക്കുക, പുതുക്കാൻ മറന്നാൽ അഡ്രസ്സ് പോകാം. നിങ്ങളുടെ ഡൊമെയ്ൻ ആരുടെ പേരിലാണ്?",
 cap_en="What is a domain? It's your website's address on the internet, like the signboard of a shop. Register it in the business's name and renew it on time; forget to renew and you can lose the address. Whose name is your domain in?",
 cap_mg="Domain ennaal site-inte internet address, kadayude board pole. Business-inte peril edukkuka, pathivaayi puthukkuka, puthukkaan marannaal address pokaam. Ningalude domain aarude perilaanu?")

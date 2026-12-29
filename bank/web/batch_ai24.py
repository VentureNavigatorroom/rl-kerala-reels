# web: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd250', 'no_website', 'A', 'office', 'ഇൻസ്റ്റഗ്രാം പേജ് പോയാൽ കച്ചവടം\nതീരുന്നോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ ഇൻസ്റ്റഗ്രാം പേജ് ബാൻ ആയി. എല്ലാ കസ്റ്റമറുകളും എവിടെ പോകും?'), ('V', 'V', 'നേഹ, അത് പെട്ടാന്ന് തീരെല്ലാം പോകില്ല. പക്ഷേ പേജ് നമ്മുടെ കൈയിൽ ഇല്ല.'), ('A', 'A', 'സൈറ്റ് എനിക്ക് മാത്രം. ഹാക്ക് ആയാലും ബാൻ ആയാലും അത് എന്റെ കൈയ്യിൽ.'), ('V', 'wide', 'പേജ് അല്ല, സൈറ്റ് ആണ് സ്വന്തം സ്വത്ത്.')],
 'സ്വന്തം സ്വത്ത്\nസൈറ്റ് മാത്രം', topics.CTAS['web'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് ബാൻ ആയാൽ ബിസിനസ് തീരുന്നില്ല. പക്ഷേ സൈറ്റ് ഇല്ലെങ്കിൽ അത് എളുപ്പമല്ല. സ്വന്തം ഡൊമെയ്ൻ, സ്വന്തം സൈറ്റ്. നിങ്ങളുടെ ബിസിനസിന് ഇപ്പോൾ സൈറ്റ് ഉണ്ടോ?',
 cap_en="An Instagram ban doesn't kill your business, but no website makes it hard. Own your domain, own your site. Do you have a website for your business?",
 cap_mg='Instagram page ban aanale business thirunnilla. Pakshe site illenkal ath eluppamall. Svantham domain, svantham site. Ninu iru business ku ipole site undo?')

duo('wbd251', 'insta_only', 'B', 'home', 'ഓർഡർ വാട്സാപ്പിൽ. കൊടുക്കുന്നത്\nഎവിടെ?', [('A', 'wide', 'അരുണേ, ഇൻസ്റ്റഗ്രാമിൽ 20 ഓർഡർ. പക്ഷേ പേയ്മെന്റ് കിട്ടിയില്ല. എവിടെ പോയി?'), ('V', 'V', 'സ്നേഹേ, സൈറ്റ് ഇല്ലാത്തപ്പോൾ പേയ്മെന്റ് മിസ്സ് ആകാം.'), ('A', 'A', 'സൈറ്റിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവി ഇടാം. ഓർഡർ ഓട്ടോമാറ്റിക് ട്രാക്ക് ചെയ്യും.'), ('V', 'wide', 'വയ്ച്ച് വേണ്ട. ഓട്ടോമാറ്റിക് കിട്ടും.')],
 'മാൻവൽ അല്ല\nഓട്ടോമാറ്റിക്', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാമിൽ മാത്രം കച്ചവടം ചെയ്യുമ്പോൾ പേയ്മെന്റ് മിസ്സ് ആകാം. സൈറ്റിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവി വെച്ചാൽ എല്ലാം ഓട്ടോമാറ്റിക്. നിങ്ങളുടെ ഓർഡറുകൾ എങ്ങനെ ട്രാക്ക് ചെയ്യുന്നു?',
 cap_en='Selling only on Instagram can lead to payment misses. A website with payment gateways automates everything. How do you track your orders?',
 cap_mg='Instagram la marum kachavam cheyyumpole payment miss aakam. Site la payment gateway vedhaal ellam automatic. Ningu iru orders engane track cheyyunnu?')

duo('wbd252', 'old_website', 'B', 'office', 'സൈറ്റ് ഫോണിൽ തുറന്നാൽ എന്ത്?', [('A', 'wide', 'രാഹുലേ, എന്റെ സൈറ്റ് കമ്പ്യൂട്ടറിൽ നല്ലത്. ഫോണിൽ തുറന്നാൽ അക്ഷരം ഉറുമ്പിനെപ്പോലെ.'), ('V', 'V', 'നേഹ, ഇന്നത്തെ കസ്റ്റമറുകൾ 90% ഫോണിൽ നിന്ന് വരുന്നു.'), ('A', 'A', 'മൊബൈൽ ഫ്രെൻഡ്ലി ആയിരിക്കണം. വേഗത്തിൽ ലോഡ് ആകണം.'), ('V', 'wide', 'ഫോണിൽ നോക്കിയാൽ തന്നെ മനസ്സിലാകണം.')],
 'ഫോൺ ഫ്രെൻഡ്ലി\nവേഗം ലോഡ്', topics.CTAS['web'][0], theme='faq',
 cap_ml='ഇപ്പോഴത്തെ കസ്റ്റമറുകൾ ഭൂരിഭാഗവും ഫോണിൽ നിന്നാണ് സൈറ്റ് കാണുന്നത്. മൊബൈൽ ഫ്രെൻഡ്ലി അല്ലെങ്കിൽ സൈറ്റ് ഉപയോഗിക്കില്ല. നിങ്ങളുടെ സൈറ്റ് ഫോണിൽ നോക്കിയിട്ടുണ്ടോ?',
 cap_en="Most customers view sites on phones now. If it's not mobile-friendly, they won't use it. Have you checked your site on a phone?",
 cap_mg='Ippothe customers bhuuribhaagum phone la nalai site kaananu. Mobile friendly allentha site upayogikkilla. Ningu iru site phone la nokiittundo?')

duo('wbd253', 'service_business', 'B', 'rooftop', 'സൈറ്റിൽ ഓർഡർ എടുക്കാനാവില്ലെ?', [('A', 'wide', 'ശ്യാമേ, ഞാൻ സർവ്വീസ് ബിസിനസ്. സൈറ്റിൽ ഓർഡർ എടുക്കാം എന്ന് ആരും പറഞ്ഞില്ല.'), ('V', 'V', 'ആര്യേ, സർവ്വീസിന് സൈറ്റ് വേണമെന്ന് ആരും പറഞ്ഞില്ലോ?'), ('A', 'A', 'കസ്റ്റമറുകൾ നിങ്ങളെ ഗൂഗിളിൽ കണ്ടുപിടിക്കണം. ക്യാലൻഡർ ബോക്ക് ചെയ്യാൻ സൈറ്റ് ഉപയോഗിക്കാം.'), ('V', 'wide', 'സൈറ്റ് ആണ് വിശ്വാസം. ഓർഡർ വേണമെങ്കിൽ ബുക്ക് ചെയ്യാമോ.')],
 'വിശ്വാസം\nബുക്കിംഗ്', topics.CTAS['web'][0], theme='new',
 cap_ml='സർവ്വീസ് ബിസിനസുകൾക്കും സൈറ്റ് വേണം. ഗൂഗിളിൽ കണ്ടുപിടിക്കാനും ബുക്കിംഗ് സംവിധാനത്തിനും സൈറ്റ് മാത്രം മതി. നിങ്ങളുടെ സർവ്വീസ് ബിസിനസിന് സൈറ്റ് ഉണ്ടോ?',
 cap_en="Service businesses also need websites. It's enough for Google visibility and booking systems. Do you have a site for your service business?",
 cap_mg='Service business ku m site vechanam. Google la kandupidikkunum booking vidhanathum site marum mathi. Ningu iru service business ku site undo?')

duo('wbd254', 'online_shop', 'B', 'metro', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവി KYC എന്ത്\nചോദിക്കും?', [('A', 'wide', 'കിരണേ, ഓൺലൈൻ ഓർഡർ എടുക്കാൻ സൈറ്റ് വേണം. പേയ്മെന്റ് ഗേറ്റ്\u200cവി KYC എന്ത് ചോദിക്കും?'), ('V', 'V', 'അഞ്ജലീ, സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് ഡിറ്റേയ്ൽസ് ചോദിക്കും.'), ('A', 'A', 'കൂടാതെ ടേംസ്, പ്രൈവസി, റിഫണ്ട് പേജ് വേണം. ഇത് വിശ്വാസം സൃഷ്ടിക്കും.'), ('V', 'wide', 'പേജ് ഇല്ലാതെ പേയ്മെന്റ് ലൈവ് ചെയ്യാൻ കിടക്കില്ല.')],
 'KYC\nസ്വന്തം സൈറ്റ്', topics.CTAS['web'][0], theme='crm',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവി KYC സമയം സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് ഡിറ്റേയ്ൽസ് ചോദിക്കും. കൂടാതെ ടേംസ്, പ്രൈവസി, റിഫണ്ട് പേജും വേണം. നിങ്ങളുടെ സൈറ്റിൽ ഇവ ഉണ്ടോ?',
 cap_en='Payment gateways ask for website or app details during KYC. Also need terms, privacy, and refund pages. Do you have these on your site?',
 cap_mg='Payment gateway KYC samayam site allentha app details chodikum. Kudathe terms, privacy, refund page um vechanam. Ningu iru site la iv undo?')

duo('wbd256', 'mvp_founder', 'A', 'gym', 'ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം. കൂഴം\nവരുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, എന്റെ ബിസിനസ് ഇൻസ്റ്റഗ്രാമിൽ മാത്രം. പേജ് ബാൻ ആയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'റിയാ, അത് വലിയ സാധ്യത. പേജ് നമ്മുടെ കൈയിൽ ഇല്ല.'), ('A', 'A', 'സ്വന്തം സൈറ്റ് ഉണ്ടാക്കൂ. ഡൊമെയ്ൻ സ്വന്തം പേരിൽ എടുക്കൂ.'), ('V', 'wide', 'ഇത് സ്വന്തം സ്വത്ത്. പേജ് അല്ല.')],
 'സ്വന്തം സ്വത്ത്\nഡൊമെയ്ൻ', topics.CTAS['web'][1], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം ബിസിനസ് അപകടകരമാണ്. പേജ് ബാൻ ആണെങ്കിൽ കസ്റ്റമറുകൾ കളയാം. സ്വന്തം ഡൊമെയ്ൻ, സ്വന്തം സൈറ്റ്. നമ്മുടെ വെബ്സൈറ്റ് പ്ലാൻ വേണോ?',
 cap_en='Relying only on Instagram is risky. A page ban can lose customers. Get your own domain and site. Do you want our website plan?',
 cap_mg='Instagram page marum business apakadaraman. Page ban aane kullum kullam kullu. Svantham domain, svantham site. Nammunda website plan vechano?')


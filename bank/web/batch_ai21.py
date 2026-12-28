# web: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd229', 'insta_only', 'A', 'office', 'ഇൻസ്റ്റയിൽ മാത്രം ബിസിനസ്\nചെയ്യുന്നവരാണോ?', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റഗ്രാം അക്കൗണ്ട് പൂട്ടിപ്പോയാൽ കസ്റ്റമർ ഡാറ്റ മൊത്തം പോകില്ലേ?'), ('V', 'V', 'നേഹ, അതിന് ഇൻസ്റ്റഗ്രാം പേജ് സ്വന്തം കടയല്ലല്ലോ, വാടക കെട്ടിടമല്ലേ.'), ('A', 'A', 'സ്വന്തമായി ഒരു വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ കസ്റ്റമർ എന്നും നമ്മുടേതാണ്.'), ('V', 'wide', 'ഇൻസ്റ്റ പേജ് നല്ലതാണ്, പക്ഷേ സ്വന്തം സൈറ്റാണ് യഥാർത്ഥ അസറ്റ്.')],
 'ഇൻസ്റ്റയിൽ മാത്രം നിൽക്കല്ലേ \n സ്വന്തം സൈറ്റ് തുടങ്ങൂ', topics.CTAS['web'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം വിശ്വസിച്ച് ബിസിനസ് നടത്തുന്നത് സുരക്ഷിതമാണോ? അക്കൗണ്ട് റീച്ച് കുറഞ്ഞാലോ ബാൻ ആയാലോ കസ്റ്റമർ ബന്ധം നഷ്ടപ്പെടാം. സ്വന്തമായി വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ ബിസിനസ് കൂടുതൽ ഭദ്രമാണ്. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Relying only on an Instagram page for business can be risky if your account gets restricted or loses reach. Having your own website ensures you own your customer data and brand presence. What are your thoughts on this?',
 cap_mg='Instagram page mathram vachu business nadathunnath risk aanu. Account ban aayaal customer data pokum. Swanthamaayi website ullath aanu eppozhum nallath. Ningalute abhiprayam enthaanu?')

duo('wbd230', 'no_website', 'A', 'metro', 'ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ\nവൈകുന്നുണ്ടോ?', [('A', 'wide', 'കിരണേ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC ചെയ്യാൻ വെബ്സൈറ്റ് നിർബന്ധമാണോ?'), ('V', 'V', 'അഞ്ജലീ, അതെ, പോളിസി പേജുകളും വ്യക്തമായ അഡ്രസും സൈറ്റിൽ വേണം.'), ('A', 'A', 'ടേംസ്, പ്രൈവസി, റീഫണ്ട് പേജുകൾ ഉണ്ടെങ്കിൽ KYC വേഗം തീരും.'), ('V', 'wide', 'കൃത്യമായ വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ പേയ്മെന്റ് പ്രോസസിംഗ് എളുപ്പമാണ്.')],
 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ \n സൈറ്റിൽ പോളിസി വേണം', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ വെബ്സൈറ്റിൽ കൃത്യമായ പോളിസി പേജുകൾ ആവശ്യമാണ്. ടേംസ്, പ്രൈവസി, റീഫണ്ട് റൂളുകൾ സൈറ്റിൽ വേണം. ഇത് കസ്റ്റമർക്കും ഗേറ്റ്\u200cവേ കമ്പനികൾക്കും ഒരേപോലെ വിശ്വാസം നൽകും. ഇത് നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Payment gateways require essential policy pages on your website like Terms, Privacy, and Refunds for KYC approval. Clear details help build trust and get approvals faster. Share this with your friends starting up.',
 cap_mg='Payment gateway kittan website-il Terms, Privacy, Refund pages nalkanam. Ithu KYC approval vegam kittaann sahaayikkum. Ithu ningalute koottukaarkku share cheyyoo.')

duo('wbd231', 'mvp_founder', 'A', 'rooftop', 'ആദ്യമേ വലിയ ആപ്പ് വേണോ?', [('A', 'wide', 'ശ്യാമേ, ആദ്യ ദിവസം തന്നെ എല്ലാ ഫീച്ചറുമുള്ള വലിയ ആപ്പ് വേണമെന്നുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ആദ്യം പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന MVP അല്ലേ നല്ലത്?'), ('A', 'A', 'അതെ, ചെറിയ വേർഷൻ ഇറക്കി കസ്റ്റമർ ഫീഡ്ബാക്ക് പഠിക്കാം.'), ('V', 'wide', 'ആദ്യം MVP ഉണ്ടാക്കി ചെറുതായി തുടങ്ങി വലുതാക്കാം.')],
 'ആദ്യം MVP ഇറക്കൂ \n കസ്റ്റമറിനെ പഠിക്കൂ', topics.CTAS['web'][1], theme='new',
 cap_ml='ഒരു ബിസിനസ് തുടങ്ങുമ്പോൾ തന്നെ ലക്ഷങ്ങൾ മുടക്കി വലിയ ആപ്പ് ഉണ്ടാക്കുന്നതിലും നല്ലത് MVP ആണ്. പ്രധാന പ്രശ്നം മാത്രം പരിഹരിക്കുന്ന ചെറിയ വേർഷൻ ഇറക്കി ആളുകളുടെ പ്രതികരണം അറിയാം. തുടർന്ന് ആവശ്യത്തിനനുസരിച്ച് മാറ്റങ്ങൾ വരുത്താം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Starting with an MVP (Minimum Viable Product) helps you test your business idea with real users before investing heavily in full development. You can scale features based on feedback. Comment your doubts below!',
 cap_mg='Aadhyame valiya app undaakkunnathinu pakaram MVP irakkunnath aanu budhi. Real users-inte feedback nokki app update cheyyaam. Ningalute doubt comment cheyyoo.')

duo('wbd233', 'ops_software', 'A', 'library', 'കസ്റ്റമർ വിവരങ്ങൾ ഇപ്പോഴും\nബുക്കിലാണോ?', [('A', 'wide', 'അനൂപേ, സ്റ്റോക്കും ഓർഡറുകളും ബുക്കിൽ എഴുതി സൂക്ഷിക്കുന്നത് വലിയ തെറ്റാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അതെ, വലിയ ബിസിനസ് ആകുമ്പോൾ റെക്കോർഡുകൾ വിട്ടുപോകും.'), ('A', 'A', 'ഒരു ലളിതമായ ടാാസ്ക് സോഫ്റ്റ്\u200cവെയർ ഉണ്ടെങ്കിൽ സമയം ലാഭിക്കാം.'), ('V', 'wide', 'ഓപ്പറേഷൻസ് ഓട്ടോമേറ്റ് ചെയ്താൽ ബിസിനസ് വേഗത്തിൽ വളരും.')],
 'ഓപ്പറേഷൻസ് ഡിജിറ്റലാക്കൂ \n സമയം ലാഭിക്കൂ', topics.CTAS['web'][1], theme='crm',
 cap_ml='ഓർഡറുകളും സ്റ്റോക്കും പുസ്തകത്തിലോ വാട്സാപ്പിലോ മാത്രം സൂക്ഷിക്കുന്നത് ബിസിനസ് വളരുമ്പോൾ ബുദ്ധിമുട്ടുണ്ടാക്കും. ലളിതമായ സോഫ്റ്റ്\u200cവെയറുകൾ ഉപയോഗിച്ച് ടീം വർക്ക് എളുപ്പമാക്കാം. നിങ്ങളുടെ ബിസിനസ്സിൽ ഏത് പ്രോസസ് ആണ് ഡിജിറ്റലാക്കേണ്ടത്?',
 cap_en='Managing orders and inventory manually can cause massive errors as your operations scale. Moving to simple automated internal software streamlines team work. Which process in your business needs automation?',
 cap_mg='Stock-um orders-um manual aayi ezhuthiyittal business valaruumpol preshnamaakum. Operation software upayoogichu team work easy aakkaam. Ningalute opinion enthaanu?')

duo('wbd234', 'service_business', 'A', 'beach', 'ഫോണിൽ വെബ്സൈറ്റ് കാണാൻ\nബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'നിഖിലേ, വെബ്സൈറ്റ് ഫോണിൽ തുറക്കുമ്പോൾ അക്ഷരങ്ങൾ തെറ്റിപ്പോകുന്നുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, മൊബൈൽ ഫ്രണ്ട്\u200cലി അല്ലെങ്കിൽ വരുന്നത് പേജ് വിട്ടുപോകും.'), ('A', 'A', 'ഭൂരിഭാഗം ആളുകളും മൊബൈലിലാണ് സൈറ്റ് കാണുന്നത്.'), ('V', 'wide', 'വേഗത്തിൽ ലോഡ് ആകുന്ന മൊബൈൽ ഫ്രണ്ട്\u200cലി സൈറ്റ് ഉണ്ടാക്കുക.')],
 'മൊബൈൽ സൈറ്റ് സ്പീഡ് \n ബിസിനസിന് പ്രധാനം', topics.CTAS['web'][0], theme='faq',
 cap_ml='ഇന്നത്തെ കാലത്ത് 80 ശതമാനത്തിലധികം ആളുകളും വെബ്സൈറ്റ് കാണുന്നത് ഫോണിലാണ്. അതിനാൽ വെബ്സൈറ്റ് മൊബൈൽ ഫ്രണ്ട്\u200cലിയും വേഗത്തിൽ ലോഡ് ആകുന്നതുമായിരിക്കണം. നിങ്ങളുടെ സൈറ്റ് ഫോണിൽ നന്നായി പ്രവർത്തിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കൂ.',
 cap_en="Most users access websites via mobile phones today. If your site isn't mobile-friendly and fast, you risk losing potential clients instantly. Is your website fully mobile-optimized?",
 cap_mg='Major users-um website nokkunnath phone-ilanu. Athukondu site mobile-friendly-yum fast-um aayirikkanam. Ningalute website phone-il check cheytho?')

duo('wbt235', 'online_shop', 'B', 'gym', '3 കാര്യം: വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ജസ്റ്റിനേ, വെബ്സൈറ്റ് നിർമ്മിക്കുമ്പോൾ ആദ്യം എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'റിയാ, സ്വന്തം പേരിൽ ഡൊമെയ്ൻ, മൊബൈൽ വേഗത, കോൺടാക്റ്റ് വിവരങ്ങൾ.'), ('A', 'A', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശരിയായാൽ തന്നെ കസ്റ്റമർക്ക് വിശ്വാസമാകും.'), ('V', 'wide', 'ലാളിത്യവും കൃത്യതയുമാണ് നല്ലൊരു വെബ്സൈറ്റിന്റെ അടിത്തറ.')],
 'സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ \n ഈ 3 കാര്യം ഓർക്കൂ', topics.CTAS['web'][1], theme='tip',
 cap_ml='ഒരു വെബ്സൈറ്റ് നിർമ്മിക്കുമ്പോൾ ഈ 3 കാര്യങ്ങൾ നിർബന്ധമായും ശ്രദ്ധിക്കുക. സ്വന്തം പേരിലുള്ള ഡൊമെയ്ൻ, മൊബൈൽ സൗഹൃദ ഡിസൈൻ, വ്യക്തമായ കോൺടാക്റ്റ് വിവരങ്ങൾ. ഇത് കസ്റ്റമർ വിശ്വാസം കൂട്ടും. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Here are 3 basic essentials every website must have: own domain name, fast mobile responsiveness, and clear contact details. These build trust instantly. Got questions about web development?',
 cap_mg='Website undaakkumbol 3 kaaryam dhyanikkuka: Swantham domain, mobile speed, clear contact details. Ithu trust kootum. Ningalkk enthaan doubt?')

desk('wbk003', 'insta_only', 'A', 'ഇൻസ്റ്റഗ്രാം പേജ് പൂട്ടിപ്പോയാൽ\nകച്ചവടം നിൽക്കുമോ?', [('W', 'wide', 'സത്യം പറ, ഇൻസ്റ്റഗ്രാം പേജ് പൂട്ടിപ്പോയാൽ നമ്മുടെ ഓൺലൈൻ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ സോഷ്യൽ മീഡിയ മാത്രം വിശ്വസിച്ചാൽ നീ തന്നെ ബുദ്ധിമുട്ടിലാകും.'), ('W', 'close', 'സോഷ്യൽ മീഡിയയിൽ ആളുകൾ വാങ്ങുന്നുണ്ടല്ലോ.'), ('K', 'panel:shop', 'യൂസഫ് സ്വന്തമായി ഒരു വെബ്സൈറ്റ് ഉണ്ടാക്കിയാണ് കച്ചവടം സുരക്ഷിതമാക്കിയത്.'), ('K', 'panel:shield', 'സോഫ്റ്റ്\u200cവെയറോ സൈറ്റോ സ്വന്തമായുണ്ടെങ്കിൽ അക്കൗണ്ട് പോയാലും ബിസിനസ് നിൽക്കില്ല.'), ('W', 'think:phone', 'സ്വന്തം വെബ്സൈറ്റ് ആകുമ്പോൾ കസ്റ്റമേഴ്സ് നമ്മെ വിശ്വസിക്കുമോ?'), ('K', 'panel:certificate', 'ടേംസ്, പ്രൈവസി, റീഫണ്ട് പേജുകൾ ഉള്ള വെബ്സൈറ്റ് ആളുകളിൽ വലിയ ട്രസ്റ്റ് ഉണ്ടാക്കും.'), ('K', 'panel:bank', 'ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാനും സൈറ്റിന്റെ വിവരങ്ങൾ ആവശ്യമാണ്.'), ('W', 'gag:papers', 'എന്റെ കടയുടെ കൺഫ്യൂഷൻ മാറ്റിത്തന്നതിന് വളരെ നന്ദി!'), ('K', 'wide', 'സ്വന്തം ഡൊമെയ്നിൽ സൈറ്റ് തുടങ്ങി ബിസിനസ് സുരക്ഷിതമാക്കൂ.')],
 'സ്വന്തം വെബ്സൈറ്റ്\nബിസിനസിന് സുരക്ഷ', topics.CTAS['web'][0], example='യൂസഫ്', theme='faq', opener='warning',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം വിശ്വസിച്ച് ബിസിനസ് നടത്തുന്നത് അപകടമാണ്. സ്വന്തമായ ഒരു വെബ്സൈറ്റും ഡൊമെയ്നും ഉണ്ടെങ്കിൽ അക്കൗണ്ടുകൾ നഷ്ടപ്പെട്ടാലും ഉപഭോക്താക്കൾ നിങ്ങളെ തേടിയെത്തും. ഓൺലൈൻ പേയ്മെന്റ് സൗകര്യം ലഭിക്കാനും ഇത് അത്യാവശ്യമാണ്. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റിൽ ചോദിക്കൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ വീഡിയോ ചെയ്യും.',
 cap_en='Relying solely on an Instagram page leaves your business vulnerable to bans or hacks. A dedicated website with your own domain ensures business continuity and builds trust. Payment gateways also require standard website legal pages for approval. Ask your questions in the comments below.',
 cap_mg='Instagram page maathram nambi business cheyyunnath apakadamaan. Swantham website ulla businessukalkku mathrame customer trustum payment gateway approvalum vegam kittoo. Ningalkku ithil enthu samshayamaanu ullath? Comment cheyyoo, nalla chodhyangal njangal reel aakkaam.')


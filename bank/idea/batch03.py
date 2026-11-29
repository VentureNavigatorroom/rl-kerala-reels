# idea batch03.py (30 Nov, 04:17 slot): Udyam explainer, demand test, hand-run orders, valuation date, CA vs valuer, proprietorship liability. Invented names.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_VALIDATE, CTA_IDEA = topics.CTA_VALIDATE, topics.CTA_IDEA

duo('ivd201', 'side_project', 'A', 'classroom', '"ഉദ്യം"\nഎന്നാൽ\nഎന്ത്?', [('A', 'wide', 'ആദർശേ, ബിസിനസ് ടെസ്റ്റ് ചെയ്യാൻ ഉദ്യം എടുക്കാൻ പറഞ്ഞു. അതെന്താ?'), ('V', 'V', 'നിമ്മീ, ചെറുകിട സംരംഭങ്ങൾക്കുള്ള സർക്കാർ രജിസ്ട്രേഷൻ. ഔദ്യോഗിക പോർട്ടലിൽ സൗജന്യം.'), ('A', 'A', 'എന്ത് വേണം?'), ('V', 'V', 'ആധാറും പാൻ കാർഡും. ഏജന്റ് പണം ചോദിച്ചാൽ ഔദ്യോഗിക പോർട്ടൽ തന്നെ നോക്കുക.'), ('A', 'wide', 'അപ്പോൾ തുടക്കത്തിന് ഇത് മതി.'), ('V', 'wide', 'ടെസ്റ്റിന് ഉദ്യം, വളർച്ചയ്ക്ക് കമ്പനി.')],
 'ടെസ്റ്റിന് ഉദ്യം,\nവളർച്ചയ്ക്ക് കമ്പനി', CTA_IDEA,
 cap_ml='ഉദ്യം ചെറുകിട സംരംഭങ്ങൾക്കുള്ള സർക്കാർ രജിസ്ട്രേഷനാണ്, ഔദ്യോഗിക പോർട്ടലിൽ ആധാറും പാനും കൊണ്ട് സൗജന്യമായി ചെയ്യാം. ഐഡിയ ടെസ്റ്റ് ചെയ്യാൻ പ്രൊപ്രൈറ്റർഷിപ്പും ഉദ്യമും മതി. നിങ്ങൾ എടുത്തോ?',
 cap_en='Udyam is the government registration for micro and small businesses, free on the official portal with Aadhaar and PAN. To test an idea, a proprietorship with Udyam is enough. Have you registered?',
 cap_mg='Udyam cherukida samrambhangalkkulla sarkkaar registrationaanu, audyogika portalil Aadhaarum PANum kondu saujanyamaayi cheyyaam. Idea test cheyyaan proprietorshipum Udyamum mathi. Ningal edutho?')

duo('ivd202', 'build_first', 'B', 'office', '500 ലൈക്ക്.\nഓർഡർ:\nപൂജ്യം', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റഗ്രാമിൽ പോസ്റ്റിന് അഞ്ഞൂറ് ലൈക്ക്. ഡിമാൻഡ് ഉണ്ട്!'), ('V', 'V', 'നേഹേ, എത്ര പേർ ഓർഡർ ചെയ്തു?'), ('A', 'A', 'ആരും ഇല്ല.'), ('V', 'V', 'ലൈക്ക് ഇഷ്ടം കാണിക്കും, ആവശ്യം കാണിക്കില്ല. അടുത്ത പോസ്റ്റിൽ ഓർഡർ എടുക്കുന്നു എന്ന് എഴുതൂ.'), ('A', 'wide', 'പണം കൊടുത്ത് വാങ്ങുന്നവരെ എണ്ണാം.'), ('V', 'wide', 'ലൈക്കല്ല, ഓർഡർ.')],
 'ലൈക്കല്ല,\nഓർഡർ', CTA_VALIDATE,
 cap_ml='സോഷ്യൽ മീഡിയയിലെ ലൈക്ക് ഇഷ്ടം കാണിക്കും, ആവശ്യം കാണിക്കില്ല. ഐഡിയ ടെസ്റ്റ് ചെയ്യാൻ ഓർഡർ എടുക്കുന്ന പോസ്റ്റിട്ട് പണം കൊടുത്തവരെ എണ്ണുക. നിങ്ങളുടെ ആദ്യ ഓർഡർ വന്നോ?',
 cap_en='Likes show interest, not demand. To test an idea, post that you are taking orders and count the people who actually pay. Has your first order come in?',
 cap_mg='Social mediayile like ishtam kaanikkum, aavashyam kaanikkilla. Idea test cheyyaan order edukkunna postittu panam koduthavare ennuka. Ningalude aadya order vanno?')

duo('ivd203', 'marketplace_idea', 'A', 'home', 'ആപ്പ് ഇല്ല.\nവാട്സ്ആപ്പ് മാത്രം.\n15 ഓർഡർ', [('A', 'wide', 'അരുണേ, ട്യൂഷൻ ടീച്ചർമാരെയും രക്ഷിതാക്കളെയും ഞാൻ തന്നെ വാട്സ്ആപ്പിൽ കണക്ട് ചെയ്തു.'), ('V', 'V', 'സ്നേഹേ, ആപ്പ് ഇല്ലാതെ എത്ര കിട്ടി?'), ('A', 'A', 'പതിനഞ്ച്. ഓരോന്നിലും ആളുകൾ എന്ത് ചോദിക്കുന്നു എന്ന് എഴുതി വെച്ചു.'), ('V', 'V', 'അതാണ് ആപ്പിന്റെ ബ്ലൂപ്രിന്റ്. കൈകൊണ്ട് ചെയ്യുമ്പോൾ എന്ത് വേണം എന്ന് മനസ്സിലാകും.'), ('A', 'wide', 'ആവർത്തിക്കുന്ന പണി മാത്രം പിന്നീട് ആപ്പിൽ.'), ('V', 'wide', 'കൈ ആദ്യം, കോഡ് പിന്നെ.')],
 'കൈ ആദ്യം,\nകോഡ് പിന്നെ', CTA_IDEA,
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ഐഡിയയിൽ ആദ്യ ഓർഡറുകൾ സ്വയം വാങ്ങുന്നവരെയും വിൽക്കുന്നവരെയും കണക്ട് ചെയ്ത് നടത്തുക. ആളുകൾ എന്ത് ചോദിക്കുന്നു എന്നത് പിന്നീട് ഉണ്ടാക്കുന്ന ആപ്പിന്റെ പ്ലാനാകും. നിങ്ങൾ കൈകൊണ്ട് തുടങ്ങിയോ?',
 cap_en='With a marketplace idea, run the first orders yourself by connecting buyers and sellers by hand. What people ask for becomes the plan for any app you build later. Did you start by hand?',
 cap_mg='Marketplace ideayil aadya orderukal swayam vaangunnavareyum vilkkunnavareyum connect cheythu nadatthuka. Aalukal enthu chodikkunnu ennathu pinneedu undaakkunna appinte planaakum. Ningal kaikondu thudangiyo?')

duo('ivd204', 'career_switch', 'B', 'rooftop', 'ആറ് മാസം മുമ്പത്തെ\nവാല്യുവേഷൻ\nഇപ്പോൾ കാണിച്ചു', [('A', 'wide', 'ശ്യാമേ, ആറ് മാസം മുമ്പ് ചെയ്ത വാല്യുവേഷൻ ഇൻവെസ്റ്റർക്ക് അയച്ചു. അവർ പുതിയത് ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, വാല്യുവേഷൻ ഒരു ആവശ്യത്തിനും ഒരു തീയതിക്കും വേണ്ടിയാണ്.'), ('A', 'A', 'ബിസിനസ് അത്ര മാറിയില്ലല്ലോ.'), ('V', 'V', 'കസ്റ്റമർ, വരുമാനം, ടീം ഇവയിൽ ഏതു മാറിയാലും പുതുക്കേണ്ടി വരാം.'), ('A', 'wide', 'പഴയ റിപ്പോർട്ട് പഴയ ബിസിനസിന്റേത്.'), ('V', 'wide', 'വാല്യുവേഷന് കാലാവധിയുണ്ട്.')],
 'വാല്യുവേഷന്\nകാലാവധിയുണ്ട്', CTA_VALIDATE,
 cap_ml='വാല്യുവേഷൻ ഒരു ആവശ്യത്തിനും ഒരു തീയതിക്കും വേണ്ടിയുള്ളതാണ്. ബിസിനസ് മാറുമ്പോഴോ കുറച്ച് മാസം കഴിയുമ്പോഴോ പുതുക്കേണ്ടി വരും. നിങ്ങളുടെ വാല്യുവേഷൻ ഏത് തീയതിയിലേതാണ്?',
 cap_en='A valuation is for one purpose and one date. It usually needs updating after a few months or when the business changes. What date is yours from?',
 cap_mg='Valuation oru aavashyatthinum oru theeyathikkum vendiyullathaanu. Business maarumbozho kuracchu maasam kazhiyumbozho puthukkendi varum. Ningalude valuation ethu theeyathiyilethaanu?')

duo('ivd205', 'career_switch', 'A', 'hospital', 'CA വാല്യുവേഷൻ\nമതിയോ,\nവാല്യുവർ വേണോ?', [('A', 'wide', 'ജോസഫേ, ആദ്യ ഇൻവെസ്റ്റർ ചർച്ചയ്ക്ക് CA-യുടെ വാല്യുവേഷൻ മതിയോ?'), ('V', 'V', 'ലക്ഷ്മീ, CA എന്നാൽ ചാർട്ടേഡ് അക്കൗണ്ടന്റ്. ചർച്ചയുടെ തുടക്കത്തിന് അത് സഹായിക്കും.'), ('A', 'A', 'ഷെയർ കൊടുക്കുമ്പോഴോ?'), ('V', 'V', 'ഔപചാരികമായി ഷെയർ ഇറക്കുമ്പോൾ കേസ് അനുസരിച്ച് രജിസ്റ്റേർഡ് വാല്യുവറോ മർച്ചന്റ് ബാങ്കറോ വേണ്ടി വരാം.'), ('A', 'wide', 'ഏതാണ് വേണ്ടതെന്ന് ആദ്യം ചോദിക്കാം.'), ('V', 'wide', 'ആവശ്യം നോക്കി വാല്യുവർ.')],
 'ആവശ്യം നോക്കി\nവാല്യുവർ', CTA_IDEA,
 cap_ml='ആദ്യ ഇൻവെസ്റ്റർ ചർച്ചയ്ക്ക് CA (ചാർട്ടേഡ് അക്കൗണ്ടന്റ്) വാല്യുവേഷൻ സഹായിക്കും. ഔപചാരിക ഷെയർ ഇറക്കലിന് കേസ് അനുസരിച്ച് രജിസ്റ്റേർഡ് വാല്യുവറോ മർച്ചന്റ് ബാങ്കറോ വേണ്ടി വരാം. നിങ്ങൾക്ക് ഏതാണ് വേണ്ടത്?',
 cap_en='A chartered accountant’s valuation can support early investor talks. A formal share issue may need a registered valuer or merchant banker, depending on the case. Which one do you need?',
 cap_mg='Aadya investor charchaykku CA valuation sahaayikkum. Aupachaarika share irakkalinu case anusaricchu registered valuero merchant bankero vendi varaam. Ningalkku ethaanu vendathu?')

duo('ivd206', 'side_project', 'B', 'gym', 'ബിസിനസ് കടം.\nബാങ്ക് ചോദിച്ചത്\nഎന്റെ വീട്', [('A', 'wide', 'ജസ്റ്റിനേ, കേറ്ററിംഗിന് എടുത്ത കടം തീർന്നില്ല. ബാങ്ക് എന്റെ സ്വന്തം സ്വത്ത് ചോദിക്കുന്നു.'), ('V', 'V', 'റിയേ, പ്രൊപ്രൈറ്റർഷിപ്പിൽ നീയും ബിസിനസും നിയമപരമായി ഒന്നാണ്.'), ('A', 'A', 'അപ്പോൾ ബിസിനസ് കടം എന്റെ കടമാണോ?'), ('V', 'V', 'അതെ. ടെസ്റ്റിന് അത് മതി, പക്ഷേ വലിയ കടമോ റിസ്കോ വരുമ്പോൾ ഘടന വീണ്ടും നോക്കണം.'), ('A', 'wide', 'ചെറുതായി ടെസ്റ്റ്, വലുതാകുമ്പോൾ ഘടന.'), ('V', 'wide', 'റിസ്ക് വളർന്നാൽ ഘടനയും.')],
 'റിസ്ക് വളർന്നാൽ\nഘടനയും', CTA_VALIDATE,
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പിന് വേറിട്ട നിയമ വ്യക്തിത്വമില്ല; ബിസിനസ് ബാധ്യത ഉടമയുടെ സ്വന്തം ബാധ്യതയാണ്. ചെറിയ ടെസ്റ്റിന് അത് മതി, വലിയ കടമോ റിസ്കോ വരുമ്പോൾ ഘടന വീണ്ടും നോക്കുക. നിങ്ങളുടേത് ഏത് ഘടനയാണ്?',
 cap_en='A proprietorship has no separate legal identity, so business liabilities are the owner’s own. That is fine for a small test, but review the structure before taking on big loans or risk. What structure is yours?',
 cap_mg='Proprietorshipinu verittu niyama vyakthithwamilla; business baadhyatha udamayude swantham baadhyathayaanu. Cheriya testinu athu mathi, valiya kadamo risko varumbol ghadana veendum nokkuka. Ningaludethu ethu ghadanayaanu?')

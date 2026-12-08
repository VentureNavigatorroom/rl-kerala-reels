# cfa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('cfd034', 'friends_cofounders', 'B', 'office', 'കൂടെ നിന്ന സുഹൃത്ത്\nപോയി. ഷെയറും കൊണ്ടോ?', [('A', 'wide', 'രാഹുലേ, നമ്മൾ തുല്യമായി തുടങ്ങിയതാണ്. അവൻ പെട്ടെന്ന് മാറി നിൽക്കുന്നു.'), ('V', 'V', 'നേഹ, കമ്പനിയുടെ ഷെയർ പകുതി അവൻ ചോദിക്കുന്നുണ്ടോ?'), ('A', 'A', 'വെസ്റ്റിങ് ഇല്ലെങ്കിൽ കമ്പനിയിൽ ജോലി ചെയ്യാത്ത ആളും ഷെയർ കൊണ്ടുപോകും.'), ('V', 'wide', 'കൂടെയുള്ളവരുടെ വെസ്റ്റിങ് വ്യവസ്ഥകൾ ആദ്യം തന്നെ എഴുതി ഒപ്പിടണം.')],
 'ഷെയർ കൊടുക്കുമ്പോൾ\nവെസ്റ്റിങ് എഴുതി വയ്ക്കണം', topics.CTAS['cfa'][1], theme='crm',
 cap_ml='കൂടെ ജോലി ചെയ്യാതെ കമ്പനിയുടെ ഷെയർ ആരും കൊണ്ടുപോകരുത്. നാല് വർഷത്തെ വെസ്റ്റിങ് കരാർ ഉണ്ടെങ്കിൽ മാത്രമേ ഫൗണ്ടർമാർക്ക് സുരക്ഷിതമായി മുന്നോട്ട് പോകാൻ കഴിയൂ. നിങ്ങളുടെ ബിസിനസിൽ ഇത് എഴുതിയിട്ടുണ്ടോ?',
 cap_en='Protect your startup equity with proper vesting terms. Do not issue unvested shares without a clear agreement. Have you set up your co-founder agreement yet?',
 cap_mg='Koode joli cheyyaathe company equity aarum kondupokaruthu. Four year vesting contract undenkil maathrame founders safe aaku. Ningalude businessil ithu ezhuthiyitto?')

duo('cfd035', 'tech_nontech', 'B', 'rooftop', 'ആപ്പ് ഉണ്ടാക്കിയത് അവൻ.\nകോഡ് ആർക്ക് സ്വന്തം?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിക്ക് വേണ്ടി അവനാണ് ആപ്പ് കോഡ് ചെയ്തത്.'), ('V', 'V', 'ആര്യേ, കമ്പനിയുടെ പേരിൽ ഐപി അസൈൻ ചെയ്തിട്ടില്ലേ?'), ('A', 'A', 'ഇല്ലെങ്കിൽ ആപ്പ് ഉണ്ടാക്കിയ ആളുടെ സ്വന്തം പേരിൽ പേറ്റന്റും കോഡും നിൽക്കും.'), ('V', 'wide', 'എല്ലാ ഐപിയും കമ്പനിക്ക് കൈമാറുന്ന പേപ്പർ ഒപ്പിടണം.')],
 'കോഡും ഡിസൈനും\nകമ്പനിയുടെ പേരിൽ മാറ്റണം', topics.CTAS['cfa'][0], theme='faq',
 cap_ml='കമ്പനിക്ക് വേണ്ടി ഉണ്ടാക്കുന്ന എല്ലാ കോഡും ഡിസൈനും കമ്പനിയുടെ സ്വന്തം ആകണം. അല്ലെങ്കിൽ ഭാവിയിൽ ലീഗൽ പ്രശ്നങ്ങൾ വരും. ഇത് നിങ്ങളുടെ എഗ്രിമെന്റിൽ ഉണ്ടോ?',
 cap_en='Ensure all IP created for the startup is assigned to the company. Otherwise, individual team members may claim rights over the product. Is your IP safe?',
 cap_mg='Companykk vendi undaakkunna codeum designum companyude swantham aakanam. Allenkil pinnedu legal prashnam varum. Ith ezhuthiyitto?')

duo('cfd036', 'family_cofounders', 'B', 'home', 'ബന്ധുക്കൾ ചേർന്ന് ബിസിനസ്.\nവഴക്ക് വന്നാൽ എന്ത്?', [('A', 'wide', 'അരുണേ, സഹോദരങ്ങൾ ചേർന്ന് തുടങ്ങി. ഇപ്പോൾ കാര്യങ്ങൾ തീരുമാനം ആകുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, എഗ്രിമെന്റിൽ തീരുമാനമെടുക്കാൻ വ്യക്തമായ വഴിയില്ലേ?'), ('A', 'A', 'കോ-ഫൗണ്ടർ എഗ്രിമെന്റ് ഉണ്ടെങ്കിൽ വോട്ടിംഗും അധികാരവും വ്യക്തമാകും.'), ('V', 'wide', 'ബന്ധങ്ങൾ കേടാകാതിരിക്കാൻ എല്ലാ കാര്യവും മുൻകൂട്ടി എഴുതി വെക്കണം.')],
 'ബന്ധങ്ങൾ മാറാം\nഎഗ്രിമെന്റ് മാറില്ല', topics.CTAS['cfa'][0], theme='new',
 cap_ml='കുടുംബവും സുഹൃത്തുക്കളും ചേർന്ന് ബിസിനസ് ചെയ്യുമ്പോൾ എഴുതി തയ്യാറാക്കിയ കരാർ അത്യാവശ്യമാണ്. തീരുമാനങ്ങൾ എങ്ങനെ എടുക്കണം എന്നത് മുൻകൂട്ടി തീരുമാനിക്കണം. നിങ്ങൾ ഇത് ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Avoid family disputes in business by having a written co-founder agreement. Define voting rights and decision making clearly. Do you have one?',
 cap_mg='Kudumbavumayi business thudangumbol written contract athyaavashyam aanu. Decisions engane edukkanam enn ezhuthanam. Ningal ith cheithitto?')

duo('cfd037', 'late_joiner', 'B', 'library', 'പുതിയ പങ്കാളി വന്നു.\nപഴയ അധ്വാനം ആരുടേത്?', [('A', 'wide', 'അനൂപേ, ഒരു വർഷത്തിന് ശേഷം പുതിയൊരാൾ ഫൗണ്ടറായി വന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അയാൾക്ക് ഉടനെ തുല്യ ഷെയർ നൽകുകയാണോ?'), ('A', 'A', 'ആദ്യത്തെ വർഷത്തെ അധ്വാനത്തിന് അർഹമായ ഷെയർ വേർതിരിച്ച് വെക്കണം.'), ('V', 'wide', 'വൈകി വരുന്നവർക്ക് വെസ്റ്റിങ് ക്ലിഫ് വെച്ച് ഷെയർ നൽകാം.')],
 'വൈകി വരുന്നവർക്ക്\nക്ലിഫ് വെസ്റ്റിങ് നൽകൂ', topics.CTAS['cfa'][1], theme='crm',
 cap_ml='വൈകി ബിസിനസിലേക്ക് വരുന്ന പാർട്ണർമാർക്ക് ഒരു വർഷത്തെ ക്ലിഫ് വ്യവസ്ഥയിൽ വെസ്റ്റിങ് നൽകുന്നതാണ് നല്ലത്. ഇത് പഴയ ഫൗണ്ടർമാരുടെ അധ്വാനം സംരക്ഷിക്കും. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Protect early effort by implementing a one-year cliff for late joiners. Equity allocation must reflect contribution over time. Have you set equity terms?',
 cap_mg='Vaiki thudangunna partnersinu 1 year cliff vechu equity nalkunnathaanu nallath. Ithu aadyathe foundersnte adhwaanam samrakshikkum. Ningal ithu cheithittundo?')

duo('cfd038', 'remote_cofounder', 'A', 'metro', 'ദുബായിൽ ഒരു പാർട്ണർ.\nപണി നിർത്തിയാൽ എന്ത്?', [('A', 'wide', 'കിരണേ, നാട്ടിൽ ഞാൻ ഒറ്റയ്ക്കാണ് പണിയെടുക്കുന്നത്. അവൻ ഗൾഫിലാണ്.'), ('V', 'V', 'അഞ്ജലീ, അവൻ ജോലി അവസാനിപ്പിച്ചാൽ ഷെയർ തിരികെ വാങ്ങാൻ വകയുണ്ടോ?'), ('A', 'A', 'ലീവർ ക്ലോസ് ഇല്ലെങ്കിൽ പണി ചെയ്യാത്ത ആളും കമ്പനി ഉടമയായി തുടരും.'), ('V', 'wide', 'മാറിപ്പോകുന്നവരുടെ ഷെയർ തിരികെ വാങ്ങാനുള്ള വ്യവസ്ഥ എഴുതണം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഈ റീൽ അയച്ചുകൊടുക്കൂ', topics.CTAS['cfa'][0], theme='faq',
 cap_ml='ഗൾഫിലുള്ള സുഹൃത്തുക്കളുമായി ചേർന്ന് ബിസിനസ് ചെയ്യുമ്പോൾ വ്യക്തമായ ബൈ-ബാക്ക് അല്ലെങ്കിൽ ലീവർ ക്ലോസ് വേണം. പ്രവാസി സുഹൃത്ത് ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടെങ്കിൽ ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always include buy-back and leaver clauses when starting a business with overseas partners. Send this video to your friend in the Gulf who plans to start a business.',
 cap_mg='Gulfilulla friendsumayi business thudangumbol buy-back clause ezhuthanam. Pravasi friend business thudangunnundenkil ee video avarkku ayachu kodukkuka.')

duo('cfd039', 'friends_cofounders', 'A', 'beach', 'കോ-ഫൗണ്ടർ മാറിയാൽ\nക്ലയന്റുകളെ കൊണ്ടുപോകുമോ?', [('A', 'wide', 'നിഖിലേ, അവൻ കമ്പനി വിട്ടു. കൂടെ നമ്മുടെ പ്രധാന ക്ലയന്റുകളെയും കൊണ്ടുപോയി.'), ('V', 'V', 'ദിവ്യേ, നോൺ-സോളിസിറ്റ് കരാർ ഒപ്പിട്ടിരുന്നില്ലേ?'), ('A', 'A', 'നോൺ-കോംപീറ്റ് ഇന്ത്യയിൽ നടപ്പിലാക്കാൻ പാടാണ്, പക്ഷേ നോൺ-സോളിസിറ്റ് നിൽക്കും.'), ('V', 'wide', 'കസ്റ്റമർമാരെയും ജീവനക്കാരെയും കൊണ്ടുപോകാതിരിക്കാൻ കരാർ വേണം.')],
 'നോൺ-സോളിസിറ്റ് കരാർ\nനിങ്ങളുടെ ബിസിനസിന് വേണം', topics.CTAS['cfa'][0], theme='new',
 cap_ml='കമ്പനി വിട്ടുപോകുന്നവർ ക്ലയന്റുകളെയും സ്റ്റാഫിനെയും കൊണ്ടുപോകാതിരിക്കാൻ നോൺ-സോളിസിറ്റ് കരാർ സഹായിക്കും. ഇന്ത്യയിൽ ഇത് നിയമപരമായി നിലനിൽക്കും. നിങ്ങളുടെ കരാറിൽ ഇതുണ്ടോ?',
 cap_en='Protect your client list and team with a non-solicit clause. While non-compete is difficult to enforce in India, non-solicit stands. Have you protected your assets?',
 cap_mg='Company vittu pokunnavar clientsine kondupokaathirikkan non-solicit clause venam. India-yil ithu legally nilanirkkum. Ningalude contractil ithundo?')

duo('cft040', 'tech_nontech', 'A', 'gym', '3 കാര്യം:\nകോ-ഫൗണ്ടർ എഗ്രിമെന്റിൽ വേണം', [('A', 'wide', 'ജസ്റ്റിനേ, ആദ്യം തുല്യമായി ഷെയർ വിഭജിക്കരുത്. വെസ്റ്റിങ് നൽകുക.'), ('V', 'V', 'റിയാ, രണ്ടാമത് എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'എല്ലാ ഐപിയും പേറ്റന്റും കമ്പനിയുടെ പേരിൽ മാറ്റുക.'), ('V', 'wide', 'മൂന്നാമത് തർക്കങ്ങൾ പരിഹരിക്കാനുള്ള വഴി എഴുതിവെക്കുക.')],
 'എഗ്രിമെന്റ് വ്യക്തമാക്കൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['cfa'][1], theme='tip',
 cap_ml='ഒരു കോ-ഫൗണ്ടർ എഗ്രിമെന്റിൽ ഉണ്ടായിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇവയാണ്: വെസ്റ്റിങ്, ഐപി അസൈൻമെന്റ്, ഡിസ്പ്യൂട്ട് റെസല്യൂഷൻ. ബിസിനസ് സുരക്ഷിതമാക്കാൻ ഇവ ശ്രദ്ധിക്കൂ.',
 cap_en='Here are 3 essentials for any co-founder agreement: equity vesting, IP assignment, and dispute resolution. Is your agreement ready?',
 cap_mg='Co-founder agreementil undaakendath: vesting, IP assignment, dispute resolution. Ningalude agreement tayaraano?')

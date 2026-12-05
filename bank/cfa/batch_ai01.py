# cfa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('cfd015', 'friends_cofounders', 'B', 'rooftop', 'കോ-ഫൗണ്ടർ കരാർ\nഇല്ലാതെ ബിസിനസ്\nതുടങ്ങിയാൽ', [('A', 'wide', 'ശ്യാമേ, നമ്മൾ നല്ല സുഹൃത്തുക്കളല്ലേ, കോ-ഫൗണ്ടർ എഗ്രിമെന്റ് വേണോ?'), ('V', 'V', 'ആര്യേ, പിന്നീട് അസ്വാരസ്യം വന്നാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'ഓഹരി വീതം, വെസ്റ്റിംഗ്, തർക്ക പരിഹാരം എന്നിവ മുൻകൂട്ടി എഴുതണം.'), ('V', 'wide', 'ബിസിനസ് വ്യക്തതയോടെ തുടങ്ങൂ.')],
 'സുഹൃത്തുക്കളായാലും\nകരാർ വേണം', topics.CTAS['cfa'][0], theme='crm',
 cap_ml='സുഹൃത്തുക്കൾ തമ്മിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ കോ-ഫൗണ്ടർ എഗ്രിമെന്റ് അത്യാവശ്യമാണ്. ഓഹരി വിഭജനവും വെസ്റ്റിംഗ് വ്യവസ്ഥകളും കൃത്യമായി എഴുതിവെക്കുന്നത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കും. നിങ്ങളുടെ ബിസിനസിൽ കരാർ ഉണ്ടാക്കിയിട്ടുണ്ടോ?',
 cap_en='Having a co-founder agreement is essential when starting a business with friends. Defining equity split and vesting early prevents future disputes. Do you have a signed agreement in place?',
 cap_mg='Suhruthukkal thammil business thudangumbol co-founder agreement athyavashyamanu. Equity split, vesting vyavasthakal krithyamayi ezhuthivekkunnath tharkangal ozhivakkum. Ningalude businessil agreement undakkiyitto?')

duo('cfd016', 'family_cofounders', 'B', 'home', 'കുടുംബ ബിസിനസിൽ\nഐപി ആരുടേതാണ്?', [('A', 'wide', 'അരുണേ, കസിൻസ് ചേർന്ന് ഉണ്ടാക്കിയ പ്രോഡക്റ്റ് IP ആർക്ക് സ്വന്തം?'), ('V', 'V', 'സ്നേഹേ, എല്ലാ IP യും കമ്പനിക്ക് കൈമാറുന്ന ക്ലോസ് കരാറിൽ വേണം.'), ('A', 'A', 'കരാറില്ലെങ്കിൽ വ്യക്തിഗത അവകാശ തർക്കം വരാം.'), ('V', 'wide', 'തുടക്കത്തിലേ IP കമ്പനി പേരിൽ മാറ്റുക.')],
 'IP എപ്പോഴും\nകമ്പനിക്ക് നൽകൂ', topics.CTAS['cfa'][0], theme='new',
 cap_ml='കമ്പനിക്ക് വേണ്ടി നിർമ്മിക്കുന്ന സാങ്കേതികവിദ്യയും ബ്രാൻഡും കമ്പനിയുടെ പേരിൽ തന്നെയാണെന്ന് ഉറപ്പാക്കണം. എല്ലാ IP യും കമ്പനിക്ക് അസൈൻ ചെയ്യുന്ന ക്ലോസ് കരാറിൽ ഉൾപ്പെടുത്തണം. നിങ്ങളുടെ കമ്പനിയുടെ IP സുരക്ഷിതമാണോ?',
 cap_en="All IP created for the business should be legally assigned to the company. Adding an IP assignment clause in your agreement avoids personal ownership disputes. Is your company's IP secured?",
 cap_mg='Companykku vendi nirmikkunna IP companyude peril thanneyanenn urappakkanam. Ellam IPyum companykku assign cheyyunna clause agreementil ulppeduthanam. Ningalude companyude IP surakshithamano?')

duo('cfd017', 'late_joiner', 'B', 'metro', 'വൈകി വന്ന\nകോ-ഫൗണ്ടർക്ക്\nഎത്ര ഓഹരി?', [('A', 'wide', 'കിരണേ, രണ്ടു വർഷത്തിന് ശേഷം വന്ന കോ-ഫൗണ്ടർക്ക് മുഴുവൻ ഓഹരി ഇപ്പോഴേ കൊടുക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, വെസ്റ്റിംഗ് വ്യവസ്ഥ ഇല്ലാതെ നൽകരുത്.'), ('A', 'A', 'ഇറങ്ങിപ്പോയാൽ അൺവെസ്റ്റ് ചെയ്ത ഓഹരി വാങ്ങാനുള്ള ക്ലോസ് വേണം.'), ('V', 'wide', 'കമ്പനിയുടെ ഭാവി സുരക്ഷിതമാക്കൂ.')],
 'ഓഹരി നൽകാൻ\nവ്യവസ്ഥകൾ വേണം', topics.CTAS['cfa'][1], theme='crm',
 cap_ml='വൈകി ചേരുന്ന കോ-ഫൗണ്ടർമാർക്ക് ഓഹരി നൽകമ്പോൾ ലിവർ അല്ലെങ്കിൽ ബൈ-ബാക്ക് ക്ലോസ് ഉൾപ്പെടുത്തണം. ജോലി ഉപേക്ഷിച്ചു പോയാൽ അൺവെസ്റ്റ് ചെയ്ത ഓഹരി കമ്പനിക്ക് തിരികെ വാങ്ങാൻ സാധിക്കണം. ഈ കാര്യം ശ്രദ്ധിച്ചിട്ടുണ്ടോ?',
 cap_en='When onboarding late co-founders, include leaver and buy-back clauses for unvested shares. This protects the company if someone departs early. Have you structured share buy-backs properly?',
 cap_mg='Vaiki cherunna co-foundersnu ohari nalkumbozh leaver allengil buy-back clause ulppeduthanam. Joli upapekshichu poyal unvested shares companykku thirike vangansadhikkanam. Ee karyam shraddichitto?')

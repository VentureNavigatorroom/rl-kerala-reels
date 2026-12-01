# intern tips 01 (1 Dec, 08:17 slot): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_INTERN.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CN, CA = topics.CTA_INTERNSHIP, topics.CTA_APPRENTICE

# tip: seven lines in an internship letter
duo('ixt001', 'college_letter', 'A', 'hospital', 'ഇന്റേൺഷിപ്പ് ലെറ്റർ\nഒരു വരി:\nസ്വാഗതം', [
 ('V', 'V', 'ലക്ഷ്മീ, ഇന്റേണിന് ലെറ്ററിൽ സ്വാഗതം എന്ന് മാത്രം എഴുതി. പോരേ?'),
 ('A', 'A', 'ജോസഫേ, പോരാ. കാലാവധി, സമയം, സ്റ്റൈപെൻഡ് ഉണ്ടെങ്കിൽ അത്, ലേണിംഗ് പ്ലാൻ, മെന്റർ.'),
 ('V', 'V', 'ഇനിയും?'),
 ('A', 'A', 'രഹസ്യ വിവരം സൂക്ഷിക്കൽ, ചെയ്യുന്ന പണിയുടെ അവകാശം ആർക്ക്, അവസാനം സർട്ടിഫിക്കറ്റ്.'),
 ('V', 'wide', 'ഒരു പേജിൽ എല്ലാം വ്യക്തം.')],
 'ഒരു പേജ്,\nഎല്ലാം വ്യക്തം', CN, theme='tip',
 cap_ml='ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ: കാലാവധി, സമയം, സ്റ്റൈപെൻഡ് ഉണ്ടെങ്കിൽ അത്, ലേണിംഗ് പ്ലാൻ, മെന്റർ, രഹസ്യ വിവരം, ജോലിയുടെ അവകാശം, കമ്പ്ലീഷൻ സർട്ടിഫിക്കറ്റ്. നിങ്ങളുടെ ലെറ്ററിൽ ഇതിൽ എത്രയുണ്ട്?',
 cap_en="An internship letter should cover: duration, hours, stipend if any, learning plan, mentor, confidentiality, who owns the work, and a completion certificate. How many does yours have?",
 cap_mg='Internship letter-il: kaalaavadhi, samayam, stipend undenkil athu, learning plan, mentor, rahasya vivaram, joliyude avakaasham, completion certificate. Ningalude letter-il ithil ethrayundu?')

# tip: a useful completion certificate
duo('ixt002', 'college_letter', 'B', 'classroom', 'സർട്ടിഫിക്കറ്റിൽ\nപേരും തീയതിയും\nമാത്രം', [
 ('A', 'wide', 'ആദർശേ, ഇന്റേൺ പോകുന്നു. സർട്ടിഫിക്കറ്റിൽ പേരും തീയതിയും എഴുതിയാൽ മതിയോ?'),
 ('V', 'V', 'നിമ്മീ, അവർ ചെയ്ത പ്രധാന പണികൾ, പഠിച്ച ടൂളുകൾ, എത്ര കാലം എന്നും എഴുത്.'),
 ('A', 'A', 'അത് എന്തിന്?'),
 ('V', 'V', 'അടുത്ത ജോലി തേടുമ്പോൾ അതാണ് അവരുടെ തെളിവ്. എഴുതിയ കാര്യങ്ങൾ സത്യമായിരിക്കണം.'),
 ('A', 'wide', 'നല്ല സർട്ടിഫിക്കറ്റ്, നല്ല ഓർമ്മ.')],
 'പണി എഴുതിയ\nസർട്ടിഫിക്കറ്റ്', CN, theme='tip',
 cap_ml='കമ്പ്ലീഷൻ സർട്ടിഫിക്കറ്റിൽ പേരും തീയതിയും മാത്രം പോരാ: ചെയ്ത പ്രധാന പണികൾ, പഠിച്ച ടൂളുകൾ, കാലാവധി. സത്യമായത് മാത്രം. നിങ്ങളുടെ സർട്ടിഫിക്കറ്റിൽ എന്തൊക്കെയുണ്ട്?',
 cap_en="A completion certificate needs more than a name and dates: the main work done, tools learned and the period. Only what is true. What does yours say?",
 cap_mg='Completion certificate-il perum theeyathiyum maathram poraa: cheytha pradhaana panikal, padicha tools, kaalaavadhi. Sathyamaayathu maathram. Ningalude certificate-il enthokkeyundu?')

# tip: who owns the intern's work
duo('ixt003', 'intern_ip', 'A', 'cafe', 'ഇന്റേൺ ഉണ്ടാക്കിയ\nലോഗോ\nഅവന്റെ പോർട്ട്ഫോളിയോയിൽ', [
 ('V', 'V', 'ആൽവിനേ, ഇന്റേൺ ഉണ്ടാക്കിയ ലോഗോ അവൻ സ്വന്തം എന്ന് പറഞ്ഞ് വേറെ കമ്പനിക്ക് കാണിക്കുന്നു.'),
 ('A', 'A', 'റോഷനേ, ലെറ്ററിൽ ജോലിയുടെ അവകാശം ആർക്ക് എന്ന് എഴുതിയിരുന്നോ?'),
 ('V', 'V', 'ഇല്ല.'),
 ('A', 'A', 'അടുത്ത തവണ തുടക്കത്തിൽ എഴുത്. പോർട്ട്ഫോളിയോയിൽ കാണിക്കാമോ എന്നും വ്യക്തമാക്ക്.'),
 ('V', 'wide', 'തുടക്കത്തിൽ എഴുതിയാൽ പിന്നെ തർക്കമില്ല.')],
 'അവകാശം\nആദ്യമേ എഴുതൂ', CN, theme='tip',
 cap_ml='ഇന്റേൺ ചെയ്യുന്ന ഡിസൈൻ, കോഡ്, കണ്ടന്റ് എന്നിവയുടെ അവകാശം ആർക്ക് എന്ന് ലെറ്ററിൽ തുടക്കത്തിൽ തന്നെ എഴുതൂ. പോർട്ട്ഫോളിയോയിൽ കാണിക്കാമോ എന്നും. നിങ്ങളുടെ ലെറ്ററിൽ ഇതുണ്ടോ?',
 cap_en="Write in the internship letter, at the start, who owns the designs, code and content the intern makes, and whether they may show it in a portfolio. Does yours say this?",
 cap_mg='Intern cheyyunna design, code, content ennivayude avakaasham aarkku ennu letter-il thudakkathil thanne ezhuthu. Portfolio-yil kaanikkaamo ennum. Ningalude letter-il ithundo?')

# tip: apprentice contract on the portal
duo('ixt004', 'apprentice_trade', 'B', 'garage', 'അപ്രന്റിസിനെ\nഎടുത്തു.\nകരാർ വാക്കാൽ', [
 ('A', 'wide', 'ജിതിനേ, ഗാരേജിൽ ഒരു അപ്രന്റിസ് വന്നു. സർക്കാർ സഹായം കിട്ടുമെന്ന് കേട്ടു.'),
 ('V', 'V', 'ഐശ്വര്യേ, ആദ്യം അപ്രന്റിസ്ഷിപ്പ് പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്ത് അവിടെ കരാർ ഉണ്ടാക്കണം.'),
 ('A', 'A', 'സ്റ്റൈപെൻഡോ?'),
 ('V', 'V', 'നിശ്ചയിച്ച കുറഞ്ഞ നിരക്കെങ്കിലും നമ്മൾ കൊടുക്കണം. സർക്കാർ പങ്ക് നിബന്ധനകൾ അനുസരിച്ച് മാത്രം, ഉറപ്പില്ല.'),
 ('A', 'wide', 'ആദ്യം പോർട്ടൽ, പിന്നെ പരിശീലനം.')],
 'ആദ്യം പോർട്ടൽ,\nപിന്നെ പരിശീലനം', CA, theme='tip',
 cap_ml='അപ്രന്റിസിനെ എടുക്കുമ്പോൾ കരാർ അപ്രന്റിസ്ഷിപ്പ് പോർട്ടലിൽ ഉണ്ടാക്കണം. നിശ്ചയിച്ച കുറഞ്ഞ സ്റ്റൈപെൻഡ് എങ്കിലും തൊഴിലുടമ കൊടുക്കണം. നാപ്സ് (സർക്കാർ സ്റ്റൈപെൻഡ് പങ്കിടുന്ന പദ്ധതി) സഹായം നിബന്ധനകൾ അനുസരിച്ച് മാത്രം. നിങ്ങൾ പോർട്ടൽ നോക്കിയിട്ടുണ്ടോ?',
 cap_en="When you take an apprentice, the contract is made on the apprenticeship portal and the employer pays at least the prescribed stipend. NAPS support (the scheme where the government shares the stipend) depends on its conditions. Have you checked the portal?",
 cap_mg='Apprentice-ine edukkumpol karaar apprenticeship portal-il undaakkanam. Nishchayicha kuranja stipend enkilum thozhiludama kodukkanam. NAPS (sarkkaar stipend pankidunna padhathi) sahaayam nibandhanakal anusarichu maathram. Ningal portal nokkiyittundo?')

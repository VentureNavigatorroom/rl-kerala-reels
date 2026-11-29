# inc batch 01 (28 Nov night): seed 3D reels. Facts only from topics.FACTS_INC. No prices, no promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_INCUBATION, CTA_SCHEME = topics.CTA_INCUBATION, topics.CTA_SCHEME

duo('ibd001', 'incubator_offer', 'A', 'office', 'ഇൻകുബേറ്ററിൽ\nസെലക്ഷൻ കിട്ടി.\nപണം എവിടെ?', [('A', 'wide', 'രാഹുലേ, ഇൻകുബേറ്ററിൽ സെലക്ഷൻ കിട്ടി! ഇനി ഫണ്ട് വരുമല്ലോ?'), ('V', 'V', 'നേഹ, ഇൻകുബേഷൻ എന്നാൽ ഫണ്ടിംഗ് അല്ല. പല ഇൻകുബേറ്ററുകളും പണം തരില്ല.'), ('A', 'A', 'പിന്നെ എന്താ കിട്ടുന്നത്?'), ('V', 'V', 'സ്ഥലം, മെന്റർമാർ, ലാബ്, ഇൻവെസ്റ്റർ ബന്ധങ്ങൾ, ക്ലൗഡ് ക്രെഡിറ്റ്, സർട്ടിഫിക്കേഷൻ സഹായം.'), ('A', 'wide', 'ഗ്രാന്റ് വേണമെങ്കിൽ അതിന് പ്രത്യേക സ്കീമും സെലക്ഷനും ഉണ്ട്.'), ('V', 'wide', 'ഇൻകുബേറ്റഡ് എന്നാൽ ഫണ്ടഡ് അല്ല.')],
 'ഇൻകുബേറ്റഡ് എന്നാൽ\nഫണ്ടഡ് അല്ല', CTA_INCUBATION, theme='faq',
 cap_ml='ഇൻകുബേറ്ററിൽ സെലക്ഷൻ കിട്ടിയാൽ പണം കിട്ടണമെന്നില്ല. സ്ഥലം, മെന്റർമാർ, ലാബ്, ഇൻവെസ്റ്റർ ബന്ധങ്ങൾ പോലുള്ള ഗുണങ്ങളാണ് പലതും തരുന്നത്. ഗ്രാന്റിന് പ്രത്യേക സ്കീം. നിങ്ങളുടെ ഇൻകുബേറ്റർ എന്താണ് തരുന്നത്?',
 cap_en="Selected by an incubator doesn't mean funded. Many give space, mentors, labs, investor connects and certification help but no cash; grants come through separate schemes with their own selection. What does your incubator give?",
 cap_mg='Incubator-il selection kittiyaal panam kittanamennilla. Space, mentors, lab, investor connects pole gunangal aanu palathum tharunnathu. Grant-inu prathyeka scheme. Ningalude incubator enthaanu tharunnathu?')

duo('ibd002', 'incubator_offer', 'B', 'library', 'ഒരു ഡെസ്കിന്\nഇക്വിറ്റി ചോദിച്ചു.\nഒപ്പിടണോ?', [('A', 'wide', 'അനൂപേ, ഇൻകുബേറ്റർ ഇക്വിറ്റി ചോദിക്കുന്നു. ഒരു ഡെസ്കും മെന്ററിംഗും മാത്രമാണ് തരുന്നത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ചില ഇൻകുബേറ്ററുകൾ ഇക്വിറ്റി എടുക്കും. പക്ഷേ എഗ്രിമെന്റ് വായിച്ച് നോക്കണം.'), ('A', 'A', 'എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ഇക്വിറ്റി എത്ര, എന്തിന്. IP നിങ്ങളുടേതായി നിൽക്കുമോ. അടുത്ത റൗണ്ടിൽ ആദ്യ അവകാശം ഉണ്ടോ.'), ('A', 'wide', 'ലോക്ക്-ഇൻ, എക്സിറ്റ്, ഗ്രാന്റ് തിരിച്ചുപിടിക്കൽ ക്ലോസും.'), ('V', 'wide', 'കിട്ടുന്നത് നോക്കി കൊടുക്കുക.')],
 'കിട്ടുന്നത് നോക്കി\nകൊടുക്കുക', CTA_INCUBATION, theme='crm',
 cap_ml='ഇൻകുബേഷൻ എഗ്രിമെന്റിൽ നോക്കേണ്ടവ: ഇക്വിറ്റി എത്ര, എന്തിന്; IP സ്റ്റാർട്ടപ്പിന്റേതാണോ; അടുത്ത റൗണ്ടിൽ ആദ്യ അവകാശം; ലോക്ക്-ഇൻ, എക്സിറ്റ് നിബന്ധനകൾ. നിങ്ങളുടെ ഇൻകുബേറ്റർ ഇക്വിറ്റി ചോദിച്ചോ?',
 cap_en="The incubator wants equity for a desk and mentoring. Before signing, check the equity and what it's for, that the IP stays with you, any first right on your next round, lock-in, exit and grant clawback. Has yours asked for equity?",
 cap_mg='Incubation agreement-il nokkendavaa: equity ethra, enthinu; IP startup-intethaano; adutha round-il aadya avakaasham; lock-in, exit. Ningalude incubator equity chodicho?')

duo('ibd003', 'grant_received', 'A', 'rooftop', 'ഗ്രാന്റ് വന്നു.\nപക്ഷേ പകുതി\nമാത്രം!', [('A', 'wide', 'ശ്യാമേ, ഗ്രാന്റ് അനുവദിച്ചു. പക്ഷേ അക്കൗണ്ടിൽ വന്നത് പകുതി മാത്രം!'), ('V', 'V', 'ആര്യേ, ഗ്രാന്റുകൾ സാധാരണ ഘട്ടം ഘട്ടമായാണ് വരുന്നത്.'), ('A', 'A', 'ബാക്കി എപ്പോൾ?'), ('V', 'V', 'പുരോഗതി റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും കൊടുത്താൽ അടുത്ത ഘട്ടം.'), ('A', 'wide', 'സ്വന്തം വിഹിതവും ഇടണം. ശമ്പളത്തിനും വാടകയ്ക്കും പലപ്പോഴും ഉപയോഗിക്കാൻ പറ്റില്ല.'), ('V', 'wide', 'ഗ്രാന്റ് സമ്മാനമല്ല, ഉത്തരവാദിത്തം.')],
 'ഗ്രാന്റ് സമ്മാനമല്ല,\nഉത്തരവാദിത്തം', CTA_SCHEME, theme='new',
 cap_ml='ഗ്രാന്റ് സാധാരണ ഘട്ടം ഘട്ടമായി വരും: പുരോഗതി റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും കഴിഞ്ഞ് അടുത്ത ഗഡു. സ്വന്തം വിഹിതവും വേണം. നിങ്ങൾ ഗ്രാന്റിന്റെ നിബന്ധനകൾ വായിച്ചോ?',
 cap_en="The grant was approved but only half arrived. Grants usually come in tranches, with the next one after a progress report and utilisation certificate; you put in your own share, and salaries and rent usually aren't allowed. Have you read your grant's conditions?",
 cap_mg='Grant saadhaarana ghattam ghattamaayi varum: progress report-um utilisation certificate-um kazhinju adutha gadu. Swantham vihithavum venam. Ningal grant-inte nibandhanakal vaayicho?')


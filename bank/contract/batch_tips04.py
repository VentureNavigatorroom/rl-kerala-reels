# contract tips 03 (3 Dec), theme="tip". Facts only from topics.FACTS_CONTRACT. General information, not legal advice; no prices, no stamp duty amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_CONTRACT, CTA_VENDOR = topics.CTA_CONTRACT, topics.CTA_VENDOR

# tip: the client's long draft - read it all, but check payment, ownership of the work and liability first
# tip: first employee joins Monday - five things the employment agreement covers
duo('kct008', 'staff_contract', 'A', 'classroom', 'തിങ്കളാഴ്ച ആദ്യ\nജോലിക്കാരൻ.\nകരാറിൽ 5 കാര്യം', [('A', 'wide', 'ആദർശേ, തിങ്കളാഴ്ച ആദ്യത്തെ ജോലിക്കാരൻ വരുന്നു. എല്ലാം വാക്കാൽ പറഞ്ഞിട്ടുണ്ട്. കരാർ വേണോ?'), ('V', 'V', 'നിമ്മീ, വേണം. ഒന്ന്: ചെയ്യേണ്ട ജോലി എന്ത്. രണ്ട്: ശമ്പളം എത്ര, എന്ന് കൊടുക്കും.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'മൂന്ന്: ജോലിക്കിടെ ഉണ്ടാക്കുന്ന ഡിസൈനും കോഡും ആരുടേത്. നാല്: രഹസ്യം സൂക്ഷിക്കൽ. അഞ്ച്: ജോലി നിർത്താനുള്ള നിബന്ധനകൾ.'), ('A', 'wide', 'രണ്ടാളും ഒപ്പിട്ട്, ഒരു കോപ്പി അവനും.'), ('V', 'wide', 'ആദ്യ ദിവസം കരാർ, അവസാന ദിവസം സമാധാനം.')],
 'ആദ്യ ദിവസം കരാർ,\nഅവസാന ദിവസം സമാധാനം', CTA_CONTRACT, theme='tip',
 cap_ml='ആദ്യ ജോലിക്കാരനോ കൺസൾട്ടന്റോ വരുന്നോ? കരാറിൽ 5 കാര്യം: ചെയ്യേണ്ട ജോലി, ശമ്പളവും കൊടുക്കുന്ന തീയതിയും, ജോലിക്കിടെ ഉണ്ടാക്കുന്നത് ആരുടേത് (IP), രഹസ്യം സൂക്ഷിക്കൽ, ജോലി നിർത്താനുള്ള നിബന്ധനകൾ. രണ്ടാളും ഒപ്പിട്ട് ഓരോ കോപ്പി. പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ടീമിന് കരാറുണ്ടോ?',
 cap_en='Your first employee or consultant joins soon? Five things for the agreement: the work, the salary and pay date, who owns what they create at work (IP), confidentiality, and how either side can end it. Both sign, each keeps a copy. General information, not legal advice. Does your team have written agreements?',
 cap_mg='Aadya jolikkaarano consultanto varunno? Karaaril 5 kaaryam: cheyyenda joli, shambalavum kodukkunna theeyathiyum, jolikkide undaakkunnathu aarudethu (IP), rahasyam sookshikkal, joli nirtthaanulla nibandhanakal. Randaalum oppittu oro copy. Pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude teaminu karaarundo?')

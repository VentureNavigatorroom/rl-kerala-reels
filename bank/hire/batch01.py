# hire batch 01 (1 Dec): 2 3D reels. Facts only from topics.FACTS_HIRE.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('hxd001', 'tech_hire', 'A', 'office', 'അഞ്ച് വർഷം\nഎക്സ്പീരിയൻസ്\nഎന്ന് റെസ്യൂമെ', [('A', 'wide', 'രാഹുലേ, ഡെവലപ്പറുടെ റെസ്യൂമെ ഗംഭീരം. നാളെ തന്നെ ഓഫർ കൊടുക്കാം.'), ('V', 'V', 'നേഹ, മുമ്പ് ജോലി ചെയ്ത ഇടത്ത് ആരോടെങ്കിലും ചോദിച്ചോ?'), ('A', 'A', 'ഇല്ല.'), ('V', 'V', 'റഫറൻസ് ചോദിക്ക്. ബാക്ക്ഗ്രൗണ്ട് ചെക്ക് ചെയ്യുന്നെങ്കിൽ അവരുടെ എഴുതിയ സമ്മതത്തോടെ മാത്രം.'), ('A', 'wide', 'റെസ്യൂമെ ഒരു തുടക്കം മാത്രം.'), ('V', 'wide', 'ചോദിച്ച് ഉറപ്പിക്കൂ.')],
 'റെസ്യൂമെ\nഒരു തുടക്കം മാത്രം', topics.CTA_HIRING, theme='faq',
 cap_ml='റെസ്യൂമെ മാത്രം നോക്കി ഓഫർ കൊടുക്കരുത്. മുമ്പ് ജോലി ചെയ്ത ഇടത്ത് റഫറൻസ് ചോദിക്കൂ. ബാക്ക്ഗ്രൗണ്ട് ചെക്ക് ചെയ്യുന്നെങ്കിൽ ഉദ്യോഗാർത്ഥിയുടെ എഴുതിയ സമ്മതത്തോടെ മാത്രം. നിങ്ങൾ റഫറൻസ് ചോദിക്കാറുണ്ടോ?',
 cap_en="Don't make an offer on a resume alone. Ask for references from past workplaces, and run background checks only with the candidate's written consent. Do you check references?",
 cap_mg='Resume maathram nokki offer kodukkaruthu. Mumbu joli cheytha idathu reference chodikku. Background check cheyyunnenkil udyogaarthiyude ezhuthiya sammathathode maathram. Ningal reference chodikkaarundo?')

duo('hxd002', 'first_employee', 'B', 'metro', 'ഭാര്യയുള്ളയാളെ\nവേണ്ട എന്ന്\nപറഞ്ഞു', [('A', 'wide', 'കിരണേ, റിസപ്ഷനിൽ കല്യാണം കഴിയാത്ത ആളെ മതി എന്ന് പരസ്യത്തിൽ എഴുതാനാ പ്ലാൻ.'), ('V', 'V', 'അഞ്ജലീ, അത് ജോലിക്ക് എന്ത് ബന്ധം?'), ('A', 'A', 'ലീവ് കുറവായിരിക്കും എന്ന് വിചാരിച്ചു.'), ('V', 'V', 'ലിംഗം, മതം, വിവാഹം ഇതൊന്നും നോക്കി തിരഞ്ഞെടുക്കരുത്. ഒരേ ജോലിക്ക് ഒരേ ശമ്പളം. കഴിവ് നോക്കി എടുക്കൂ.'), ('A', 'wide', 'ജോലിക്ക് വേണ്ടത് മാത്രം ചോദിക്കാം.'), ('V', 'wide', 'അതെ.')],
 'കഴിവ് നോക്കി\nമാത്രം', topics.CTA_INTERVIEW, theme='faq',
 cap_ml='ജോലിക്ക് ആളെ എടുക്കുമ്പോൾ ലിംഗം, മതം, വിവാഹം എന്നിവ നോക്കി തീരുമാനിക്കരുത്. ഒരേ ജോലിക്ക് ഒരേ ശമ്പളം. ജോലിക്ക് വേണ്ട കഴിവ് മാത്രം ചോദിക്കൂ. നിങ്ങളുടെ ജോബ് പോസ്റ്റിൽ ഇങ്ങനെ എന്തെങ്കിലും ഉണ്ടോ?',
 cap_en="When hiring, don't decide on gender, religion or marital status, and pay the same for the same work. Ask only about what the job needs. Does your job post say anything like this?",
 cap_mg='Jolikku aale edukkumpol lingam, matham, vivaaham ennivaye nokki theerumaanikkaruthu. Ore jolikku ore shambalam. Jolikku venda kazhivu maathram chodikku. Ningalude job post-il ingane enthenkilum undo?')

# pod: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('syd007', 'first_time_founder', 'B', 'office', 'നിങ്ങളുടെ ബിസിനസ്സ് കഥ പറയാൻ\nആഗ്രഹമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, സംരംഭകരുടെ കഥകൾ ഞങ്ങൾ കേൾക്കുന്നു.'), ('V', 'V', 'നേഹ, ഇത് കേൾക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'MYSTORY എന്ന് കമന്റ് ചെയ്താൽ മതി.'), ('V', 'wide', 'മികച്ച കഥകൾ പോഡ്\u200cകാസ്റ്റിൽ വരും.')],
 'നിങ്ങളുടെ സംരംഭം\nലോകം അറിയട്ടെ', topics.CTAS['pod'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സംരംഭക കഥ ഞങ്ങളോട് പങ്കിടൂ. മികച്ച കഥകൾ പോഡ്\u200cകാസ്റ്റിൽ ഉൾപ്പെടുത്തും.',
 cap_en='Share your founder story with us. Selected stories will be featured on our podcast.',
 cap_mg='Ningalude vyavasaya katha njangalodu പങ്കിടൂ. Ithu podcast-il featured aakum.')

duo('syd009', 'small_town_founder', 'B', 'home', 'കഥ അയക്കാൻ എന്തൊക്കെ വിവരങ്ങൾ വേണം?', [('A', 'wide', 'അരുണേ, കഥ അയക്കുമ്പോൾ ചില കാര്യങ്ങൾ വേണം.'), ('V', 'V', 'സ്നേഹേ, പേരും കമ്പനിയുടെ പേരും തരണം.'), ('A', 'A', 'ഫോൺ നമ്പറും ഇമെയിലും ഒപ്പം വെക്കണം.'), ('V', 'wide', 'കഷ്ടപ്പെട്ട നിമിഷങ്ങളും എഴുതൂ.')],
 'നിങ്ങളുടെ അനുഭവം\nവളരെ വലുതാണ്', topics.CTAS['pod'][0], theme='new',
 cap_ml='കഥ അയക്കുമ്പോൾ നിങ്ങളുടെ പേര്, കമ്പനി വിവരങ്ങൾ, ഫോൺ നമ്പർ എന്നിവ ഒപ്പം ചേർക്കുക.',
 cap_en='Include your name, company details, and contact info when submitting your story.',
 cap_mg='Katha ayakkumbol name, company details, phone number enniva nalkuka.')

duo('syd010', 'student_founder', 'A', 'library', 'അയച്ച കഥകൾ ആര് പരിശോധിക്കും?', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ ടീം എല്ലാ കഥകളും വായിക്കും.'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്ങനെയാണ് ആളുകളെ തിരഞ്ഞെടുക്കുന്നത്?'), ('A', 'A', 'ഏറ്റവും കൗതുകമുള്ള കഥകൾ തിരഞ്ഞെടുക്കും.'), ('V', 'wide', 'ഞങ്ങൾ നേരിട്ട് ബന്ധപ്പെടും.')],
 'ഓരോ കഥയും\nഞങ്ങൾ വായിക്കുന്നു', topics.CTAS['pod'][0], theme='crm',
 cap_ml='ഞങ്ങളുടെ ടീം ഓരോ കഥയും ശ്രദ്ധയോടെ വായിച്ച് ഏറ്റവും മികച്ചവ തിരഞ്ഞെടുക്കും.',
 cap_en='Our team reads every single story and selects the most interesting ones.',
 cap_mg='Njangalude team ovru kathaum vayichu ettavum nalla story select cheyyum.')

duo('syd011', 'first_time_founder', 'A', 'metro', 'കഥ അയച്ചാൽ ഉടൻ അവസരം കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, എല്ലാവർക്കും പെട്ടെന്ന് അവസരം കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, കഥ അയച്ചാൽ ഉറപ്പ് നൽകാൻ പറ്റില്ല.'), ('A', 'A', 'തിരഞ്ഞെടുക്കപ്പെടുന്നവരെ ഞങ്ങൾ വിളിക്കും.'), ('V', 'wide', 'സമയം മുൻകൂട്ടി പറയാൻ ആകില്ല.')],
 'ക്ഷമയോടെ കാത്തിരിക്കൂ\nഅവസരം വരും', topics.CTAS['pod'][0], theme='faq',
 cap_ml='കഥ അയച്ചാൽ ഉടൻ അവസരം ലഭിക്കുമെന്ന് ഉറപ്പ് പറയാൻ സാധിക്കില്ല. തിരഞ്ഞെടുത്താൽ വിളിക്കും.',
 cap_en='Submitting a story does not guarantee a feature. We will contact selected founders.',
 cap_mg='Katha ayachal ursaapam guarantee alla. Selected aayal njangal vilikkum.')

duo('syt012', 'student_founder', 'B', 'classroom', '3 കാര്യം: നിങ്ങളുടെ കഥ എങ്ങനെ\nഅയക്കാം', [('A', 'wide', 'ആദർശേ, ആദ്യം MYSTORY എന്ന് കമന്റ് ചെയ്യൂ.'), ('V', 'V', 'നിമ്മീ, പിന്നീട് നിങ്ങളുടെ വിശദാംശങ്ങൾ അയക്കൂ.'), ('A', 'A', 'നിങ്ങൾ എന്താണ് നിർമ്മിക്കുന്നത് എന്ന് എഴുതുക.'), ('V', 'wide', 'ഏറ്റവും കഠിനമായ നിമിഷവും പങ്കിടൂ.')],
 'കഥ അയക്കൂ\nപോഡ്\u200cകാസ്റ്റിൽ വക്കൂ', topics.CTAS['pod'][0], theme='tip',
 cap_ml='MYSTORY എന്ന് കമന്റ് ചെയ്ത് നിങ്ങളുടെ സംരംഭക കഥ ഞങ്ങൾക്ക് അയച്ചു തരൂ.',
 cap_en='Comment MYSTORY and send us your entrepreneurial story today.',
 cap_mg='MYSTORY ennu comment cheythu ningalude vyavasaya katha ayachu tharu.')

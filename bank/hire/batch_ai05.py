# hire: written by a free AI (openrouter / google/gemma-4-26b-a4b-it:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hxd052', 'first_employee', 'B', 'office', 'ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ റോൾ കൃത്യമായി എഴുതിയിട്ടുണ്ടോ?'), ('V', 'V', 'നേഹ, എന്താണ് റോൾ എന്ന് ചോദിച്ചാൽ?'), ('A', 'A', 'ചെയ്യേണ്ട ജോലികൾ, സമയം, ശമ്പളം, ആർക്ക് റിപ്പോർട്ട് ചെയ്യണം എന്നത് കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'ജോലി കൃത്യമായി പ്ലാൻ ചെയ്യുക.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nനല്ല സ്റ്റാഫിനെ നൽകും', topics.CTAS['hire'][0], theme='new',
 cap_ml='ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുന്നത് വലിയൊരു ഉത്തരവാദിത്തമാണ്. ജോലികളും ഉത്തരവാദിത്തങ്ങളും മുൻകൂട്ടി തീരുമാനിക്കുക. നിങ്ങൾ എങ്ങനെയാണ് സ്റ്റാഫിനെ തിരഞ്ഞെടുക്കുന്നത്?',
 cap_en='Hiring your first employee is a big responsibility. Define roles and responsibilities clearly beforehand. How do you choose your staff?',
 cap_mg='Aadyathe staffine edukkumbol role krithyamayi ezhuthi undo? Ningal enganeya staffine thiranjedukkunnu?')

duo('hxd053', 'hiring_mistake', 'A', 'metro', 'ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട\nആ ഒരു ചോദ്യം', [('A', 'wide', 'കിരണേ, ഇന്റർവ്യൂവിൽ അവർ എന്ത് ചെയ്യും എന്ന് മാത്രം ചോദിച്ചാൽ പോരല്ലോ?'), ('V', 'V', 'അഞ്ജലീ, അതെന്താ മാറ്റം?'), ('A', 'A', 'അവർ മുൻപ് എന്ത് ചെയ്തു എന്ന് ചോദിക്കുകയും ഒരു ചെറിയ ടാസ്ക് നൽകുകയും വേണം.'), ('V', 'wide', 'ചെയ്തു എന്ന് പറയുന്നതാണ് പ്രധാനം.')],
 'അറിവിനേക്കാൾ പ്രധാനം\nചെയ്തു എന്ന് തെളിയിക്കൽ', topics.CTAS['hire'][1], theme='faq',
 cap_ml='കണ്ടെത്തുന്ന ഉദ്യോഗാർത്ഥിക്ക് ജോലി അറിയാമെന്ന് എങ്ങനെ ഉറപ്പിക്കാം? അവർ ചെയ്ത കാര്യങ്ങളെക്കുറിച്ച് ചോദിക്കുക. നിങ്ങൾ ഇന്റർവ്യൂവിൽ എന്താണ് ചോദിക്കാറുള്ളത്?',
 cap_en='How to ensure a candidate actually knows the job? Ask about what they have done. What do you ask in interviews?',
 cap_mg='Interviewil avar enthu cheyyum ennu mathram chodichal pore. Avar munpu enthu cheythu ennu chodikkuka.')

duo('hxd054', 'fixed_term', 'B', 'classroom', 'കോൺട്രാക്ട് സ്റ്റാഫിന്\nശമ്പളം കുറയ്ക്കാം?', [('A', 'wide', 'ആദർശേ, ഫിക്സഡ് ടേം സ്റ്റാഫിന് ശമ്പളത്തിൽ വ്യത്യാസം വരുത്താമോ?'), ('V', 'V', 'നിമ്മീ, അത് നിയമപരമാണോ?'), ('A', 'A', 'അല്ല, ശമ്പളത്തിലും മറ്റ് ആനുകൂല്യങ്ങളിലും തുല്യത ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'നിയമം എല്ലാവർക്കും തുല്യമാണ്.')],
 'തസ്തികയിലുള്ളവർക്ക്\nതുല്യമായ ആനുകൂല്യങ്ങൾ', topics.CTAS['hire'][1], theme='faq',
 cap_ml='ഫിക്സഡ് ടേം എംപ്ലോയർമാരുടെ കാര്യത്തിൽ നിയമം പറയുന്നത് തുല്യതയെക്കുറിച്ചാണ്. ശമ്പളത്തിൽ വിവേചനം പാടില്ല. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='The law mandates parity for fixed-term employees. There should be no discrimination in wages. Do you follow this in your organization?',
 cap_mg='Fixed-term staffinu salaryil vyathyasam varuthunnathu nallathalla. Equality nirbandhamanu.')

duo('hxd055', 'shop_staff', 'B', 'gym', 'സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nഈ തെറ്റ് ചെയ്യരുത്', [('A', 'wide', 'ജസ്റ്റിനേ, പരസ്യം നൽകുമ്പോൾ ലിംഗവിവേചനം കാണിക്കാറുണ്ടോ?'), ('V', 'V', 'റിയാ, അത് പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'ആണോ പെണ്ണാണോ എന്ന് നോക്കി നിയമനം നടത്തുന്നത് നിയമവിരുദ്ധമാണ്.'), ('V', 'wide', 'നിയമം എല്ലാവർക്കും തുല്യമാണ്.')],
 'നിയമങ്ങൾ പാലിക്കുക\nവിവേചനം ഒഴിവാക്കുക', topics.CTAS['hire'][1], theme='faq',
 cap_ml='നിയമപ്രകാരം ജോലിക്ക് ആളുകളെ എടുക്കുമ്പോൾ ലിംഗഭേദമില്ലാതെ എല്ലാവർക്കും തുല്യ അവസരം നൽകണം. വിവേചനം ഒഴിവാക്കുക. നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Legally, recruitment must be free from gender discrimination. Provide equal opportunities to all. Do you keep this in mind?',
 cap_mg='Recruitmentil gender discrimination varutharuthu. Ellavarkkum samana avasaram nalkuka.')

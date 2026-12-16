# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd125', 'employee_nda', 'A', 'office', 'ജീവനക്കാരൻ NDA ലംഘിച്ചാൽ\nഎന്ത് നടപടി എടുക്കാം?', [('A', 'wide', 'രാഹുലേ, കോൺട്രാക്ടിൽ പറഞ്ഞ കാര്യങ്ങൾ ലംഘിച്ചാൽ നിയമപരമായ നടപടി എടുക്കാം.'), ('V', 'V', 'നേഹ, കോടതിയിൽ നിന്ന് തടസ്സവാദ ഉത്തരവ് വാങ്ങാൻ സാധിക്കുമോ?'), ('A', 'A', 'തീർച്ചയായും, ഇൻജങ്ഷൻ വഴി ബിസിനസ് രഹസ്യങ്ങൾ പുറത്തുവിടുന്നത് തടയാം.'), ('V', 'wide', 'ശരിയായ രീതിയിൽ തയ്യാറാക്കിയ ഒപ്പുകൾ മാത്രമേ കോടതിയിൽ നിലനിൽക്കൂ.')],
 'നിയമപരമായ സുരക്ഷ,\nബിസിനസിന് വളരെ അത്യാവശ്യം.', topics.CTAS['nda'][1], theme='faq',
 cap_ml='ജീവനക്കാരുമായി ഒപ്പിടുന്ന കോൺട്രാക്ടുകൾ വളരെ ശ്രദ്ധയോടെ തയ്യാറാക്കണം. നിയമപരമായ വശങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? SECRET എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Are employment non-disclosure agreements properly structured for legal protection? Comment SECRET to know more.',
 cap_mg='Employee contracts pole legal safety-kku enthu cheyyanam? Comment cheyyu SECRET.')

duo('ndd126', 'freelancer_nda', 'A', 'library', 'പരസ്യമായ വിവരങ്ങൾക്ക് NDA\nബാധകമാണോ?', [('A', 'wide', 'അനൂപേ, എല്ലാവർക്കും അറിയാവുന്ന കാര്യങ്ങൾ എൻഡിഎ വഴി സംരക്ഷിക്കാൻ പറ്റില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, അപ്പോൾ രഹസ്യ സ്വഭാവമുള്ള ഡാറ്റ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ഇൻഡിപെൻഡന്റായി ഡെവലപ്പ് ചെയ്തതോ പബ്ലിക്കിന് മുന്നിൽ ഇല്ലാത്തതോ ആയ വിവരങ്ങൾ.'), ('V', 'wide', 'ആദ്യം തന്നെ രഹസ്യ വിവരങ്ങളുടെ പരിധി കൃത്യമായി വ്യക്തമാക്കണം.')],
 'പബ്ലിക്കായ വിവരങ്ങൾ,\nഎൻഡിഎയിൽ ഉൾപ്പെടില്ല.', topics.CTAS['nda'][0], theme='new',
 cap_ml='എല്ലാവർക്കും അറിയാവുന്ന വിവരങ്ങൾ എൻഡിഎയിൽ സംരക്ഷിക്കാൻ പറ്റില്ലെന്നത് പലർക്കും അറിയാത്ത കാര്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് NDA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Publicly available information cannot be protected under an agreement. Comment NDA for details.',
 cap_mg='Public information-nu agreement vekkan pattumo? Comment cheyyu NDA.')

duo('ndd127', 'vendor_supplier', 'A', 'rooftop', 'സപ്ലയറുമായി ഒപ്പിടുന്ന കരാർ\nഎത്ര കാലം ബാധകമാണ്?', [('A', 'wide', 'ശ്യാമേ, കരാറിൽ പറയുന്ന കാലാവധി അനുസരിച്ചായിരിക്കും ഇതിന്റെ നിയമ സാധുത.'), ('V', 'V', 'ആര്യേ, കാലാവധി കഴിഞ്ഞാൽ പിന്നെ രഹസ്യങ്ങൾ സൂക്ഷിക്കേണ്ടതില്ലേ?'), ('A', 'A', 'ഇല്ല, ചില വിവരങ്ങൾക്ക് കാലാവധി കഴിഞ്ഞാലും ബാധ്യത തുടരാം.'), ('V', 'wide', 'വ്യക്തമായ നിബന്ധനകൾ കരാറിൽ ചേർക്കുന്നത് വഴി തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'കൃത്യമായ കാലാവധി,\nകരാറിൽ ഉണ്ടായിരിക്കണം.', topics.CTAS['nda'][0], theme='crm',
 cap_ml='സപ്ലയർമാരുമായി ഒപ്പിടുന്ന രഹസ്യ കരാറുകളുടെ കാലാവധിയെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. കൂടുതൽ അറിയാൻ NDA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understanding duration clauses in supplier agreements is crucial. Comment NDA to learn more.',
 cap_mg='Supplier agreements-nte duration eprakaram aanu? Comment cheyyu NDA.')

duo('ndt128', 'employee_nda', 'B', 'gym', '3 കാര്യം:\nമികച്ച NDA തയ്യാറാക്കാൻ', [('A', 'wide', 'ജസ്റ്റിനേ, ഒന്നാമതായി, ഏതെല്ലാം വിവരങ്ങളാണ് രഹസ്യങ്ങൾ എന്ന് വ്യക്തമായി എഴുതുക.'), ('V', 'V', 'റിയാ, രണ്ടാമതായി, കരാറിന്റെ കാലാവധിയും നിയമപരമായ പരിധികളും നിശ്ചയിക്കുക.'), ('A', 'A', 'മൂന്നാമതായി, ലംഘനം ഉണ്ടായാൽ സ്വീകരിക്കേണ്ട നിയമ നടപടികൾ വ്യക്തമാക്കുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കൃത്യമായാൽ ബിസിനസ് വിവരങ്ങൾ സുരക്ഷിതമാക്കാം.')],
 'കൃത്യമായ നിബന്ധനകൾ,\nബിസിനസിനെ സുരക്ഷിതമാക്കുന്നു.', topics.CTAS['nda'][1], theme='tip',
 cap_ml='ബിസിനസ് രഹസ്യങ്ങൾ സംരക്ഷിക്കാൻ മികച്ച രീതിയിൽ തയ്യാറാക്കിയ കരാറുകൾ എങ്ങനെ സഹായിക്കുന്നു? അറിയാൻ SECRET എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Three key elements to include in a proper confidentiality agreement. Comment SECRET for more tips.',
 cap_mg='Agreement-il vendathea 3 karyangal. Comment cheyyu SECRET.')


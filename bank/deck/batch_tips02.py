# deck tips 02 (30 Nov), theme="tip". Facts only from topics.FACTS_DECK. "What is X?" explainers. No prices, no promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PITCHDECK, CTA_DECK = topics.CTA_PITCHDECK, topics.CTA_DECK

duo('dkt002', 'first_raise_deck', 'A', 'classroom', 'ട്രാക്ഷൻ\nഎന്നാൽ എന്ത്?\n3 തെളിവ്', [('A', 'wide', 'ആദർശേ, ട്രാക്ഷൻ എന്ന് എല്ലാവരും പറയുന്നു. അതെന്താ?'), ('V', 'V', 'നിമ്മീ, ബിസിനസ് ശരിക്കും നടക്കുന്നു എന്നതിന്റെ തെളിവ്. ഒന്ന്: പണം തരുന്ന ഉപയോക്താക്കൾ.'), ('A', 'A', 'രണ്ടും മൂന്നും?'), ('V', 'V', 'രണ്ട്: വരുമാനം. മൂന്ന്: വീണ്ടും വരുന്ന ഉപഭോക്താക്കൾ.'), ('A', 'wide', 'ഇവ സത്യമായി, പ്രൊജക്ഷനുമായി ഒത്ത്.'), ('V', 'wide', 'ട്രാക്ഷൻ എന്നാൽ\nതെളിവ്.')],
 'ട്രാക്ഷൻ എന്നാൽ\nതെളിവ്', CTA_PITCHDECK, theme='tip',
 cap_ml='ട്രാക്ഷൻ എന്നാൽ ബിസിനസ് നടക്കുന്നു എന്നതിന്റെ തെളിവ്: പണം തരുന്ന ഉപയോക്താക്കൾ, വരുമാനം, വീണ്ടും വരുന്നവർ. സത്യമായും പ്രൊജക്ഷനുമായി ഒത്തും. നിങ്ങളുടെ ശക്തമായ തെളിവ് ഏത്?',
 cap_en='What is traction? Proof the business is really working: paying users, revenue and customers who come back. Keep it honest and matching your projections. Which proof is your strongest?',
 cap_mg='Traction ennaal business nadakkunnu ennathinte thelivu: panam tharunna users, varumaanam, veendum varunnavar. Sathyamaayum projection-umaayi otthum. Ningalude shakthamaaya thelivu ethu?')

duo('dkt003', 'first_raise_deck', 'B', 'gym', 'ആസ്ക് സ്ലൈഡ്:\n3 വരി', [('A', 'wide', 'ജസ്റ്റിനേ, ആസ്ക് സ്ലൈഡ് എന്നാൽ എന്താ?'), ('V', 'V', 'റിയേ, ഇൻവെസ്റ്ററോട് നമ്മൾ ചോദിക്കുന്ന തുക പറയുന്ന സ്ലൈഡ്. ഒന്ന്: എത്ര വേണം.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'രണ്ട്: ആ പണം എന്തിനൊക്കെ, അതായത് യൂസ് ഓഫ് ഫണ്ട്സ്. മൂന്ന്: അത് കൊണ്ട് ഏത് ഘട്ടത്തിൽ എത്തും.'), ('A', 'wide', 'തുക പ്രൊജക്ഷനിലേത് തന്നെ.'), ('V', 'wide', 'എത്ര, എന്തിന്,\nഎവിടെ വരെ.')],
 'എത്ര, എന്തിന്,\nഎവിടെ വരെ', CTA_PITCHDECK, theme='tip',
 cap_ml='ആസ്ക് സ്ലൈഡ് 3 വരിയിൽ: എത്ര വേണം, പണം എന്തിനൊക്കെ (യൂസ് ഓഫ് ഫണ്ട്സ്), ആ പണം കൊണ്ട് ഏത് ഘട്ടത്തിൽ എത്തും. തുക പ്രൊജക്ഷനിലേത് തന്നെ. നിങ്ങളുടെ ആസ്ക് റെഡിയാണോ?',
 cap_en='What is the ask slide? Three lines: how much you need, the use of funds, and the milestone it gets you to. The amount must match your projections. Is your ask ready?',
 cap_mg='Ask slide 3 variyil: ethra venam, panam enthinokke (use of funds), aa panam kondu ethu ghattatthil etthum. Thuka projection-ilethu thanne. Ningalude ask ready-aano?')

duo('dkt004', 'demo_day', 'A', 'hospital', 'ഡെമോ ഡേ\nഡെക്ക്:\n3 നിയമം', [('A', 'wide', 'ജോസഫേ, ഡെമോ ഡേ എന്ന് കേട്ടു. അതെന്താ?'), ('V', 'V', 'ലക്ഷ്മീ, സ്റ്റാർട്ടപ്പുകൾ നിശ്ചിത സമയത്തിനുള്ളിൽ ഒരുമിച്ച് പിച്ച് ചെയ്യുന്ന പരിപാടി. ഒന്ന്: കുറച്ച് സ്ലൈഡ് മാത്രം.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'രണ്ട്: ഒരു സ്ലൈഡിൽ ഒരു ആശയം. മൂന്ന്: സമയം നോക്കി പല തവണ പരിശീലിക്കുക.'), ('A', 'wide', 'വലിയ ഡെക്ക് പിന്നീട് ചോദിക്കുന്നവർക്ക്.'), ('V', 'wide', 'സമയം ചെറുത്,\nഡെക്കും ചെറുത്.')],
 'സമയം ചെറുത്,\nഡെക്കും ചെറുത്', CTA_DECK, theme='tip',
 cap_ml='ഡെമോ ഡേ എന്നാൽ സ്റ്റാർട്ടപ്പുകൾ നിശ്ചിത സമയത്ത് പിച്ച് ചെയ്യുന്ന പരിപാടി. ഡെക്ക് നിയമം: കുറച്ച് സ്ലൈഡ്, ഒരു സ്ലൈഡിൽ ഒരു ആശയം, സമയം നോക്കി പരിശീലനം. നിങ്ങൾക്ക് എത്ര മിനിറ്റ് കിട്ടി?',
 cap_en='What is a demo day? An event where startups pitch in a fixed, short time. Deck rules: a few slides, one idea per slide, and practise against the clock. The full deck goes to those who ask later. How many minutes did you get?',
 cap_mg='Demo day ennaal startup-ukal nishchitha samayatthu pitch cheyyunna paripaadi. Deck niyamam: kuracchu slide, oru slide-il oru aashayam, samayam nokki parisheelanam. Ningalkku ethra minute kitti?')

duo('dkt005', 'first_raise_deck', 'B', 'office', 'പിച്ച് ഡെക്ക്\nഎന്നാൽ എന്ത്?\n6 തരം', [('A', 'wide', 'രാഹുലേ, പിച്ച് ഡെക്ക് എന്നാൽ കൃത്യമായി എന്താ?'), ('V', 'V', 'നേഹേ, ബിസിനസിനെ കുറിച്ചുള്ള ചെറിയ സ്ലൈഡ് അവതരണം. ആവശ്യം അനുസരിച്ച് തരം മാറും.'), ('A', 'A', 'ഏതൊക്കെ തരം?'), ('V', 'V', 'ഇൻവെസ്റ്റർ, ഡെമോ ഡേ, ഗ്രാന്റ് അല്ലെങ്കിൽ ഇൻകുബേറ്റർ, ബാങ്ക്, ക്ലയന്റിനുള്ള സെയിൽസ്, പിന്നെ ഒരു പേജ് ചുരുക്കം.'), ('A', 'wide', 'ആദ്യം ആർക്കാണ് എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'ആറ് ആവശ്യം,\nആറ് ഡെക്ക്.')],
 'ആറ് ആവശ്യം,\nആറ് ഡെക്ക്', CTA_DECK, theme='tip',
 cap_ml='പിച്ച് ഡെക്ക് എന്നാൽ ബിസിനസിന്റെ ചെറിയ സ്ലൈഡ് അവതരണം. 6 തരം: ഇൻവെസ്റ്റർ, ഡെമോ ഡേ, ഗ്രാന്റ് / ഇൻകുബേറ്റർ, ബാങ്ക്, ക്ലയന്റ് സെയിൽസ്, ഒരു പേജ് ചുരുക്കം. നിങ്ങൾക്ക് ഇപ്പോൾ ഏത് വേണം?',
 cap_en='What is a pitch deck? A short slide presentation of your business, and the type depends on who reads it: investor, demo day, grant or incubator, bank, client sales deck, or a one-page summary. Which one do you need now?',
 cap_mg='Pitch deck ennaal business-inte cheriya slide avatharanam. 6 tharam: investor, demo day, grant / incubator, bank, client sales, oru page churukkam. Ningalkku ippol ethu venam?')

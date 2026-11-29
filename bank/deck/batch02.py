# deck batch02.py (29 Nov): one-line pitch. Learnings from anonymised calls; no names, places or figures from them.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PITCHDECK, CTA_DECK = topics.CTA_PITCHDECK, topics.CTA_DECK

duo('dkd101', 'first_raise_deck', 'B', 'classroom', 'ഡെക്ക് റെഡി.\nപക്ഷേ ഒരു വരി\nഅവ്യക്തം', [('A', 'wide', 'ആദർശേ, എന്റെ ഡെക്ക് റെഡിയാണ്. ഇൻവെസ്റ്റർക്ക് അയയ്ക്കട്ടെ?'), ('V', 'V', 'നിമ്മീ, ഒരു ചോദ്യം. ഇത് എന്ത് പ്രശ്നം പരിഹരിക്കുന്നു എന്ന് ഒരു വരിയിൽ പറയാമോ?'), ('A', 'A', 'അത്... ഒരുപാട് കാര്യങ്ങൾ ചെയ്യുന്നുണ്ട്...'), ('V', 'V', 'ഒരു വരിയിൽ വ്യക്തമല്ലെങ്കിൽ ഇൻവെസ്റ്റർക്കും വ്യക്തമാകില്ല.'), ('A', 'wide', 'ആർക്ക്, എന്ത് പ്രശ്നം, നിങ്ങളുടെ പരിഹാരം. ആദ്യ സ്ലൈഡിൽ.'), ('V', 'wide', 'ഒരു വരി, വ്യക്തമായ കഥ.')],
 'ഒരു വരി,\nവ്യക്തമായ കഥ', CTA_DECK, theme='faq',
 cap_ml='പിച്ച് ഡെക്ക് അയയ്ക്കും മുമ്പ്: ആർക്ക്, എന്ത് പ്രശ്നം, നിങ്ങളുടെ പരിഹാരം എന്ന് ഒരു വരിയിൽ പറയാൻ പറ്റണം. നീണ്ട വിശദീകരണം വേണ്ടിവന്നാൽ ഡെക്ക് ഇനിയും വ്യക്തമാക്കണം. നിങ്ങളുടെ ഒരു വരി എന്താണ്?',
 cap_en="Before you send your deck, say who it's for, what problem it solves and your solution in one line. If it takes a long explanation, the deck needs to be clearer. What's your one line?",
 cap_mg='Pitch deck ayaykkum mumpu: aarkku, enthu prashnam, ningalude parihaaram ennu oru variyil parayaan pattanam. Ningalude oru vari enthaanu?')


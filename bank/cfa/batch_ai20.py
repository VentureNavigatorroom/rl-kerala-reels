# cfa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cfd107', 'tech_nontech', 'B', 'library', 'കോ-ഫൗണ്ടർ പെട്ടെന്ന്\nപോയാൽ ഓഹരി പോകുമോ?', [('A', 'wide', 'അനൂപേ, കോ-ഫൗണ്ടറുടെ വെസ്റ്റിംഗ് കാലാവധി സാധാരണ എത്ര വർഷമാണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യ ദിവസമേ എല്ലാം സ്വന്തമാകില്ലേ?'), ('A', 'A', 'സാധാരണ നാല് വർഷവും ഒരു വർഷത്തെ ക്ലിഫ് കാലാവധിയുമാണ് വെസ്റ്റിംഗിൽ.'), ('V', 'wide', 'കമ്പനിയിൽ തുടരുന്നവർക്ക് ഓഹരി ഉറപ്പാക്കാം.')],
 'വെസ്റ്റിംഗ് നിബന്ധന\nകമ്പനിയെ കാക്കും', topics.CTAS['cfa'][1], theme='crm',
 cap_ml='കോ-ഫൗണ്ടർ വെസ്റ്റിംഗ് സാധാരണയായി നാല് വർഷത്തെ കാലാവധിയിലാണ് നൽകുന്നത്. ആദ്യത്തെ ഒരു വർഷം ക്ലിഫ് പീരീഡ് ആയിരിക്കും. നിങ്ങളുടെ കമ്പനിയിൽ വെസ്റ്റിംഗ് നിബന്ധനകൾ വച്ചിട്ടുണ്ടോ?',
 cap_en='Co-founder vesting is typically structured over 4 years with a 1-year cliff. This ensures long-term commitment from the team. Have you implemented vesting in your startup?',
 cap_mg='Co-founder vesting sadharanayayi nalu varshathe kalavadhiyilannu nalkunnathu. Aadhyathe oru varsham cliff period aayirikkum. Ningalude company-yil vesting nibandhanakal vachittundo?')

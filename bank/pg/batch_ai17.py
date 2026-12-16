# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd082', 'online_seller_pg', 'A', 'metro', 'ഓൺലൈൻ വിൽപ്പനയ്ക്ക് ഗേറ്റ്\u200cവേ KYC', [('A', 'wide', 'കിരണേ, എല്ലാവർക്കും ഈ കെവൈസി പരിശോധന നിർബന്ധമാണോ?'), ('V', 'V', 'അഞ്ജലീ, ആഗോള നിയമങ്ങളുടെ ഭാഗമായി എല്ലാവരും ഇത് ചെയ്യണം.'), ('A', 'A', 'ബിസിനസ് തരം അനുസരിച്ച് രേഖകളിൽ മാറ്റം വരാം.'), ('V', 'wide', 'വ്യക്തിഗതമോ കമ്പനിയോ എന്ന് നോക്കിയാണ് രേഖകൾ.')],
 'നിയമങ്ങൾ അറിഞ്ഞ് ചെയ്താൽ\nതടസ്സങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['pg'][1], theme='faq',
 cap_ml='ഓൺലൈൻ ബിസിനസുകൾക്ക് കെവൈസി പരിശോധന നിർബന്ധമാണ്. പെയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='KYC verification is mandatory for online businesses based on rules. Comment PAYMENT for details.',
 cap_mg='ഓൺലൈൻ വിൽപ്പനയ്ക്ക് കെവൈസി നിർബന്ധമാണ്. പെയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.')
